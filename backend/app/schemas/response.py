from pydantic import BaseModel
from typing import List

class DiseaseConsultResponse(BaseModel):
    cure: List[str]
    prevention: List[str]
    medicine: List[str]

class PredictionResponse(BaseModel):
    predicted_disease: str
