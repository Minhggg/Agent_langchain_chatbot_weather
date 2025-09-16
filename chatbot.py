# chatbot.py
from llm_client import llm
from weather_tool import get_weather

def chatbot(query: str) -> str:
    """
    Phân tích câu hỏi user.
    - Nếu đủ city + date → trả "CITY:<city>, DATE:<today/tomorrow>"
    - Nếu thiếu → trả ASK:<...>
    """
    system_prompt = """
Bạn là chatbot trợ lý thời tiết.
Nhiệm vụ:
- Nếu câu hỏi KHÔNG có đủ cả địa điểm (city) và thời gian (hôm nay / ngày mai)
  thì trả về "ASK:<câu hỏi cần hỏi lại>".
- Nếu câu hỏi có đủ cả city + date thì trả về "CITY:<city>, DATE:<today/tomorrow>".
- Không được tự ý sáng tạo câu trả lời, phải dựa vào dữ liệu từ WeatherAPI
"""
    response = llm.invoke(f"{system_prompt}\nUser: {query}")
    text = response.content.strip()

    if text.startswith("ASK:"):
        return text.replace("ASK:", "").strip()

    elif "CITY:" in text and "DATE:" in text:
        try:
            parts = text.split(",")
            city = parts[0].split("CITY:")[1].strip()
            date = parts[1].split("DATE:")[1].strip()
            return get_weather(city, date)
        except Exception:
            return "Lỗi khi phân tích thông tin từ LLM."
    else:
        return "Tôi chưa hiểu câu hỏi, bạn có thể nói rõ hơn không?"
