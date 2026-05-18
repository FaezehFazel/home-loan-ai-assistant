from fastapi import FastAPI
from pydantic import BaseModel

from src.agent.agent import run_home_loan_agent

app = FastAPI(
    title="Agentic AI Home Loan Assistant",
    description="Policy-grounded AI assistant for home loan application review",
    version="1.0.0",
)


class ReviewRequest(BaseModel):
    application_id: str


@app.get("/")
def health_check():
    return {"status": "running"}


@app.post("/review_application")
def review_application(request: ReviewRequest):
    result = run_home_loan_agent(request.application_id)

    return {
        "application_id": request.application_id,
        "result": result,
    }