# 🚀 Employee Attrition Prediction API

A production-ready **Employee Attrition Prediction REST API** built with **FastAPI**, **SQLAlchemy**, **JWT Authentication**, and **Machine Learning**.

The API allows authenticated users to manage employee records, predict employee attrition using a trained ML model, and maintain prediction history.

## 🌐 Live Demo

**Live API:**  
https://employee-attrition-api-kni9.onrender.com

**Swagger API Documentation:**  
https://employee-attrition-api-kni9.onrender.com/docs

**OpenAPI Specification:**  
https://employee-attrition-api-kni9.onrender.com/openapi.json

---

## 📌 Project Description

Employee Attrition Prediction API is a backend application designed to demonstrate how **Machine Learning can be integrated into a modern REST API**.

The application provides:

- User registration and authentication
- JWT-based authorization
- Employee CRUD operations
- Machine learning-based employee attrition prediction
- Prediction probability
- Prediction history
- SQLAlchemy database integration
- Automatic API documentation with Swagger/OpenAPI
- Docker support
- Cloud deployment using Render

Authenticated users can add employee information and use the trained machine learning model to estimate whether an employee is likely to leave the organization.

---

## ✨ Features

### 🔐 Authentication

- User registration
- User login
- Password hashing
- JWT access-token authentication
- Protected API endpoints
- Bearer token authorization

### 👨‍💼 Employee Management

Authenticated users can:

- Create employees
- View all employees
- View an employee by ID

Example employee:

```json
{
  "name": "Rahul Sharma",
  "age": 29,
  "salary": 55000,
  "years_at_company": 4,
  "job_satisfaction": 4,
  "overtime": 0
}
