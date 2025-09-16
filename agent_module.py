# agent_module.py
from langchain.agents import initialize_agent, AgentType, Tool
from llm_client import llm
from chatbot import chatbot

# Tạo tool cho chatbot
chatbot_tool = Tool(
    name="chatbot",
    func=chatbot,
    description="Phân tích câu hỏi thời tiết, gọi weather API nếu đủ dữ kiện"
)

# Khởi tạo agent
agent = initialize_agent(
    tools=[chatbot_tool],
    llm=llm,
    agent=AgentType.CONVERSATIONAL_REACT_DESCRIPTION,
    verbose=True
)

def run_agent(data):
    return agent.invoke(data)
