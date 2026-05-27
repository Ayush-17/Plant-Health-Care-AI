from pydantic import BaseModel

class DiseaseConsultRequest(BaseModel):
    disease_name: str
    language: str = "English"
