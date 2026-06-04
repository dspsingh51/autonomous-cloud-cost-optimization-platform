import os
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI

def get_llm():
    # Use Gemini by default if available, fallback to OpenAI
    if os.getenv("GOOGLE_API_KEY"):
        return ChatGoogleGenerativeAI(model="gemini-1.5-pro", temperature=0)
    elif os.getenv("OPENAI_API_KEY"):
        return ChatOpenAI(model="gpt-4-turbo", temperature=0)
    else:
        # Dummy fallback for testing without keys
        return ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
