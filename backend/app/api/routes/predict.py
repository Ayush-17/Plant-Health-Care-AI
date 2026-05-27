from fastapi import APIRouter, UploadFile, File, HTTPException, status
from app.schemas.response import PredictionResponse
from app.services.predictor import predict_image

router = APIRouter()

@router.post("/", response_model=PredictionResponse, status_code=status.HTTP_200_OK)
async def predict_disease(file: UploadFile = File(...)):
    """
    Receives an image file, passes it through the ML model,
    and returns the predicted plant disease.
    """
    try:
        contents = await file.read()
        predicted_disease = await predict_image(contents)
        return PredictionResponse(predicted_disease=predicted_disease)
    except ValueError as ve:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE, 
            detail=str(ve)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail=f"Error processing image: {str(e)}"
        )
