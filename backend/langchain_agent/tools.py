from langchain.tools import tool
import pandas as pd
from backend.eligibilty_engine.engine import recommend_schemes


@tool
def eligibility_tool(user_input: str) -> str:
    """
    Use this tool to calculate eligible government schemes.
    Input format must be: age, gender, category
    Example: "22, female, student"
    """

    try:
        age, gender, category = [x.strip() for x in user_input.split(",")]

        user_profile = type("User", (), {
            "age": int(age),
            "gender": gender,
            "category": category
        })

        df = pd.read_csv("data\central_gov_schemes_india.csv")

        results = recommend_schemes(user_profile, df)

        return str(results)

    except Exception as e:
        return f"Error processing input: {str(e)}"