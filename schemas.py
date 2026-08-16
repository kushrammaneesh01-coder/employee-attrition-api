from pydantic import BaseModel, Field


# =========================
# Employee Schemas
# =========================

class EmployeeInput(BaseModel):

    name: str

    age: int = Field(
        gt=18,
        lt=70
    )

    salary: float = Field(
        gt=0
    )

    years_at_company: float = Field(
        ge=0
    )

    job_satisfaction: int = Field(
        ge=1,
        le=5
    )

    overtime: int = Field(
        ge=0,
        le=1
    )


class EmployeeResponse(BaseModel):

    id: int
    name: str
    age: int
    salary: float
    years_at_company: float
    job_satisfaction: int
    overtime: int

    class Config:
        from_attributes = True


# =========================
# Attrition Schemas
# =========================

class AttritionInput(BaseModel):

    age: int = Field(
        gt=18,
        lt=70
    )

    salary: float = Field(
        gt=0
    )

    years_at_company: float = Field(
        ge=0
    )

    job_satisfaction: int = Field(
        ge=1,
        le=5
    )

    overtime: int = Field(
        ge=0,
        le=1
    )


class PredictionResponse(BaseModel):

    id: int
    age: int
    salary: float
    years_at_company: float
    job_satisfaction: int
    overtime: int
    prediction: str
    probability: float

    class Config:
        from_attributes = True


from pydantic import BaseModel


class UserCreate(BaseModel):

    username: str
    password: str


class UserResponse(BaseModel):

    id: int
    username: str

    class Config:
        from_attributes = True   




from pydantic import BaseModel, Field, ConfigDict


# =========================
# Employee Schemas
# =========================

class EmployeeInput(BaseModel):
    name: str
    age: int = Field(gt=18)
    salary: float = Field(gt=0)
    years_at_company: float = Field(ge=0)
    job_satisfaction: int = Field(ge=1, le=5)
    overtime: int = Field(ge=0, le=1)


class EmployeeResponse(BaseModel):
    id: int
    name: str
    age: int
    salary: float
    years_at_company: float
    job_satisfaction: int
    overtime: int

    model_config = ConfigDict(from_attributes=True)


# =========================
# Attrition Schemas
# =========================

class AttritionInput(BaseModel):
    age: int = Field(gt=18)
    salary: float = Field(gt=0)
    years_at_company: float = Field(ge=0)
    job_satisfaction: int = Field(ge=1, le=5)
    overtime: int = Field(ge=0, le=1)


class PredictionResponse(BaseModel):
    id: int
    age: int
    salary: float
    years_at_company: float
    job_satisfaction: int
    overtime: int
    prediction: str
    probability: float

    model_config = ConfigDict(from_attributes=True)


# =========================
# Authentication Schemas
# =========================

class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    password: str = Field(min_length=6, max_length=100)


class UserResponse(BaseModel):
    id: int
    username: str

    model_config = ConfigDict(from_attributes=True)