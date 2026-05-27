from fastapi import APIRouter, HTTPException, status
import requests
import json
from app.schemas.request import DiseaseConsultRequest
from app.schemas.response import DiseaseConsultResponse
from app.services.groq_service import consult_expert

router = APIRouter()

@router.post("/consult", response_model=DiseaseConsultResponse, status_code=status.HTTP_200_OK)
async def consult_disease(request: DiseaseConsultRequest):
    """
    Takes a disease name and a language, then queries the Groq Llama 3 API 
    to retrieve a localized, structured treatment plan.
    """
    try:
        info = consult_expert(request.disease_name, request.language)
        return DiseaseConsultResponse(**info)
    except ValueError as ve:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY, 
            detail=str(ve)
        )
    except requests.exceptions.HTTPError as he:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY, 
            detail=str(he)
        )
    except json.JSONDecodeError:
         raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY, 
            detail="AI did not return valid JSON"
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail=f"Connection Error: {str(e)}"
        )
