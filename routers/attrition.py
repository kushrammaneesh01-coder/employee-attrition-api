from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from dependencies import get_current_user
from models import UserDB

from database import get_db
from models import PredictionDB
from schemas import AttritionInput, PredictionResponse

from ml_model import model


router = APIRouter(
    prefix="/predict",
    tags=["ML Prediction"]
)


# --------------------------------
# Predict Attrition
# --------------------------------

@router.post(
    "/attrition",
    response_model=PredictionResponse,
    status_code=201
)
def predict_attrition(
    data: AttritionInput,
    db: Session = Depends(get_db),
    current_user: UserDB = Depends(get_current_user)
):

    try:

        # Prepare input
        input_data = [[
            data.age,
            data.salary,
            data.years_at_company,
            data.job_satisfaction,
            data.overtime
        ]]

        # ML prediction
        prediction = model.predict(
            input_data
        )[0]

        # Probability
        probability = model.predict_proba(
            input_data
        )[0][1]

        # Convert prediction
        if prediction == 1:
            result = "Likely to Leave"
        else:
            result = "Likely to Stay"

        # Save prediction
        new_prediction = PredictionDB(
            age=data.age,
            salary=data.salary,
            years_at_company=data.years_at_company,
            job_satisfaction=data.job_satisfaction,
            overtime=data.overtime,
            prediction=result,
            probability=float(probability)
        )

        db.add(new_prediction)

        db.commit()

        db.refresh(new_prediction)

        return new_prediction

    except Exception as e:

        db.rollback()

        print(
            f"Prediction error: {e}"
        )

        raise HTTPException(
            status_code=500,
            detail="Prediction failed"
        )


# --------------------------------
# Prediction History
# --------------------------------

@router.get(
    "/history",
    response_model=list[PredictionResponse]
)
def get_prediction_history(
    db: Session = Depends(get_db),
    current_user: UserDB = Depends(get_current_user)
):

    predictions = (
        db.query(PredictionDB)
        .all()
    )

    if not predictions:

        raise HTTPException(
            status_code=404,
            detail="No prediction history found"
        )

    return predictions


# --------------------------------
# Get Prediction By ID
# --------------------------------

@router.get(
    "/history/{id}",
    response_model=PredictionResponse
)
def get_prediction(
    id: int,
    db: Session = Depends(get_db),
    current_user: UserDB = Depends(get_current_user)
):

    prediction = (
        db.query(PredictionDB)
        .filter(
            PredictionDB.id == id
        )
        .first()
    )

    if not prediction:

        raise HTTPException(
            status_code=404,
            detail="Prediction not found"
        )

    return prediction