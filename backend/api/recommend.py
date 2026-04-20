from fastapi import FastAPI
from fastapi import APIRouter
from backend.schemas.user_profile import UserProfile
from backend.services.data_loader import load_schemes
from backend.eligibilty_engine.engine import recommend_schemes

router = APIRouter()

@router.post("/recommend")
def recommend(user:UserProfile):
    df = load_schemes()
    recommendations = recommend_schemes(user,df)
    return recommendations
