from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()  # puts GOOGLE_API_KEY from .env into the environment

# The one model that every file uses
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    max_retries=1,  # try again only 1 time if Google is busy
    timeout=30,     # stop waiting after 30 seconds
)
