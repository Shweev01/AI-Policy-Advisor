from fastapi import APIRouter
from backend.services.data_loader import load_schemes

router = APIRouter()

@router.get("/schemes")
def get_schemes():
    df = load_schemes()
    return df.to_dict(orient="records")
    