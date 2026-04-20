from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import re

from backend.langchain_agent.tools import eligibility_tool

app = FastAPI()

# ✅ CORS (already added but keeping clean)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Request Model
class QueryRequest(BaseModel):
    query: str


# 🔥 SMART PARSER FUNCTION
def extract_user_details(query: str):
    query = query.lower()

    age = None
    gender = None
    category = None

    # ✅ Extract Age
    age_match = re.search(r"\b(\d{2})\b", query)
    if age_match:
        age = age_match.group(1)

    # ✅ Extract Gender
    if "female" in query or "woman" in query or "girl" in query:
        gender = "female"
    elif "male" in query or "man" in query or "boy" in query:
        gender = "male"

    # ✅ Extract Category
    if "student" in query:
        category = "student"
    elif "farmer" in query:
        category = "farmer"
    elif "bpl" in query or "low income" in query or "poor" in query:
        category = "bpl"
    elif "senior" in query or "old" in query or "retired" in query:
        category = "senior citizen"
    elif "business" in query or "startup" in query:
        category = "entrepreneur"

    return age, gender, category


# 🚀 MAIN API
@app.post("/ai-recommend")
async def ai_recommend(request: QueryRequest):
    query = request.query

    age, gender, category = extract_user_details(query)

    # ✅ CASE 1: FULL INFO → CALL TOOL
    if age and gender and category:
        tool_input = f"{age}, {gender}, {category}"
        result = eligibility_tool.invoke(tool_input)
        return {
            "response": f"✅ Based on your profile:\n\n{result}"
        }

    # ✅ CASE 2: PARTIAL UNDERSTANDING
    if category == "farmer":
        return {
            "response": (
                "🌾 You may be eligible for:\n"
                "- PM-KISAN\n"
                "- Pradhan Mantri Fasal Bima Yojana\n"
                "- Rural Housing Schemes\n\n"
                "👉 Please provide your age and gender for more accurate results."
            )
        }

    if category == "student":
        return {
            "response": (
                "🎓 You may be eligible for:\n"
                "- Scholarship schemes\n"
                "- Skill development programs\n\n"
                "👉 Please provide age and gender."
            )
        }

    if category == "bpl":
        return {
            "response": (
                "🏠 You may be eligible for:\n"
                "- PM Awas Yojana\n"
                "- Free ration schemes\n"
                "- Health insurance schemes\n\n"
                "👉 Please provide age and gender."
            )
        }

    if category == "senior citizen":
        return {
            "response": (
                "👴 You may be eligible for:\n"
                "- Pension schemes\n"
                "- Health benefits\n\n"
                "👉 Please provide gender."
            )
        }

    # ✅ CASE 3: NOTHING UNDERSTOOD
    return {
        "response": (
            "🤖 Please provide details like:\n"
            "Age, Gender, and Category (student/farmer/bpl/etc.)\n\n"
            "Example: '22 male student'"
        )
    }