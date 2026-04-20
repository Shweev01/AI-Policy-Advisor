from langchain_groq import ChatGroq
import os 
from pathlib import Path
from dotenv import load_dotenv,find_dotenv


env_path = find_dotenv()
print("FOUND ENV PATH:", env_path)

load_dotenv(env_path, override=True)

print("ENV CHECK:",
      repr(os.getenv("GROQ_API_KEY")))

def get_llm():
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError("GROQ_API_KEY still not loading")
    
    return ChatGroq(
        groq_api_key=api_key,
        model="llama-3.1-8b-instant",
        temperature=0.3
    )
      


# # Load .env from project root (parent of backend directory)
# env_path = Path(__file__).parent.parent / ".env"
# load_dotenv(env_path)

# def get_llm():
#     api_key = os.getenv("GROQ_API_KEY")
#     print(f"DEBUG: Loaded API key: {api_key[:10] if api_key else None}...")
#     return ChatGroq(
#         groq_api_key = api_key,
#         model_name = "llama3-70b-1892",
#         temperature= 0.3
#     )

# load_dotenv()
# print("ENV CHECK:",
#       os.getenv("GrOQ_API_KEY"))