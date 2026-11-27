
# Day 2 - Python for JavaScript Developers

## Learning Objectives

- Python types and type annotations
- Python functions and return types
- Async / Await and coroutines
- Pydantic models and validation
- FastAPI fundamentals

## What I Built

A basic asynchronous chat API using FastAPI.

### Endpoint

POST /chat

### Request

{
  "message": "Hello AI Engineering",
  "user_id": "osama"
}

### Features

- Pydantic request validation
- Typed Python request and response models
- Asynchronous endpoint
- Simulated asynchronous response generation
- Automatic Swagger documentation

## Technologies

- Python 3.13
- FastAPI
- Pydantic
- Uvicorn
- uv

## Run Locally

uv run uvicorn main:app --app-dir day-02/src --reload

## API Documentation

http://127.0.0.1:8000/docs

## Key Takeaway

Python provides async/await, type annotations and
Pydantic validation to build structured backend
services. These concepts complement my existing
Node.js and TypeScript experience.
