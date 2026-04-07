from typing import Annotated
from typing_extensions import TypedDict
import datetime
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage
from tools import search_flights, search_hotels, calculate_budget, get_weather, search_famous_places, search_specialties
from dotenv import load_dotenv

load_dotenv()

# 1. Đọc System Prompt
with open("system_prompt.txt", "r", encoding="utf-8") as f:
    SYSTEM_PROMPT = f.read()

# 2. Khai báo State
class AgentState(TypedDict):
    messages: Annotated[list, add_messages]

# 3. Khởi tạo LLM và Tools
tools_list = [search_flights, search_hotels, calculate_budget, get_weather, search_famous_places, search_specialties]
llm = ChatOpenAI(model="gpt-4o-mini")
llm_with_tools = llm.bind_tools(tools_list)

# 4. Agent Node
def agent_node(state: AgentState):
    messages = state["messages"]
    # Kiểm tra xem đã có SystemMessage chưa, nếu chưa thì chèn vào đầu
    if not messages or not isinstance(messages[0], SystemMessage):
        messages = [SystemMessage(content=SYSTEM_PROMPT)] + messages
    
    response = llm_with_tools.invoke(messages)
    return {"messages": [response]}

# 5. Khởi tạo Graph
workflow = StateGraph(AgentState)

# Thêm các Node
workflow.add_node("agent", agent_node)
workflow.add_node("tools", ToolNode(tools_list))

# Thiết lập luồng (Edges)
workflow.add_edge(START, "agent")
workflow.add_conditional_edges(
    "agent",
    tools_condition,
)
workflow.add_edge("tools", "agent")

# Compile ứng dụng
app = workflow.compile()

# 6. Ghi log lịch sử
def log_history(query: str, last_response: str):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_content = f"[{timestamp}]\nUSER: {query}\nAGENT: {last_response}\n{'-'*50}\n"
    with open("agent_history.log", "a", encoding="utf-8") as f:
        f.write(log_content)

# 7. Thử nghiệm Agent (nếu chạy trực tiếp file này)
if __name__ == "__main__":
    test_queries = [
        "Xin chào! Tôi đang muốn đi du lịch nhưng chưa biết đi đâu.",
        "Tìm giúp tôi chuyến bay từ Hà Nội đi Đà Nẵng",
        "Tôi ở Hà Nội, muốn đi Phú Quốc 2 đêm, budget 5 triệu. Tư vấn giúp!",
        "Tôi muốn đặt khách sạn",
        "Giải giúp tôi bài tập lập trình Python về linked list"
    ]
    
    for query in test_queries:
        print(f"\n{'='*20} RUNNING TEST CASE: {query} {'='*20}")
        inputs = {"messages": [("user", query)]}
        
        final_response = ""
        # Reset state if needed? State is fresh each loop here because inputs is fresh
        for chunk in app.stream(inputs, stream_mode="values"):
            last_message = chunk["messages"][-1]
            last_message.pretty_print()
            if hasattr(last_message, "content") and last_message.content:
                final_response = last_message.content
                
        if final_response:
            log_history(query, final_response)
            print(f"\n--- Đã lưu phản hồi vào agent_history.log ---")
