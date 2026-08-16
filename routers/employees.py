from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import EmployeeDB, UserDB
from schemas import (
    EmployeeInput,
    EmployeeResponse
)
from dependencies import get_current_user

router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)


@router.post(
    "/",
    status_code=201,
    response_model=EmployeeResponse
)
def create_employee(
    data: EmployeeInput,
    db: Session = Depends(get_db),
    current_user: UserDB = Depends(get_current_user)
):

    new_employee = EmployeeDB(
        name=data.name,
        age=data.age,
        salary=data.salary,
        years_at_company=data.years_at_company,
        job_satisfaction=data.job_satisfaction,
        overtime=data.overtime
    )

    db.add(new_employee)

    db.commit()

    db.refresh(new_employee)

    return new_employee


@router.get(
    "/",
    response_model=list[EmployeeResponse]
)
def get_employees(
    db: Session = Depends(get_db),
    current_user: UserDB = Depends(get_current_user)
):

    employees = (
        db.query(EmployeeDB)
        .all()
    )

    return employees


@router.get(
    "/{employee_id}",
    response_model=EmployeeResponse
)
def get_employee(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user: UserDB = Depends(get_current_user)
):

    employee = (
        db.query(EmployeeDB)
        .filter(
            EmployeeDB.id == employee_id
        )
        .first()
    )

    if employee is None:

        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return employee