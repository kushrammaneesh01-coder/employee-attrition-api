from sqlalchemy import Column, Integer, String, Float

from database import Base


class EmployeeDB(Base):

    __tablename__ = "employees"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(String)

    age = Column(Integer)

    salary = Column(Float)

    years_at_company = Column(Float)

    job_satisfaction = Column(Integer)

    overtime = Column(Integer)


class PredictionDB(Base):

    __tablename__ = "predictions"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    age = Column(Integer)

    salary = Column(Float)

    years_at_company = Column(Float)

    job_satisfaction = Column(Integer)

    overtime = Column(Integer)

    prediction = Column(String)

    probability = Column(Float)


# =========================
# User Authentication Model
# =========================

class UserDB(Base):

    __tablename__ = "users"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    username = Column(
        String,
        unique=True,
        nullable=False,
        index=True
    )

    hashed_password = Column(
        String,
        nullable=False
    )