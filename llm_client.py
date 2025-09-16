# llm_client.py
from langchain_google_genai import ChatGoogleGenerativeAI
from config import GOOGLE_API_KEY
import os

# đảm bảo key có trong env
os.environ["GOOGLE_API_KEY"] = GOOGLE_API_KEY

# LLM client
llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    temperature=0.3,
    max_output_tokens=None,
    convert_system_message_to_human=True
)
