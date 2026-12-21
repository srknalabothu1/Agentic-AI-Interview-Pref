import asyncio
from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel,Field

app=FastAPI()

class AgentRequest(BaseModel):

    question:str=Field(
        min_length=3,
        max_length=2000
    )

class AgentResponse(BaseModel):
    answer:str
    score:float
    retries:int

@app.post("api/v1/agent",
          response_model=AgentResponse)

async def invoke_agent(request: AgentRequest, http_request: Request):
    agent = getattr(http_request.app.state, "agent", None)
    if agent is None:
        raise HTTPException(status_code=503, detail="Agent is not configured")

    try:
        result = await asyncio.wait_for(
            agent.ainvoke({
                "question": request.question,
                "search_query": request.question,
                "documents": [],
                "score": 0.0,
                "retries": 0,
                "answer": ""
            }),
            timeout=30
        )
        return AgentResponse(
            answer=result["answer"],
            score=result["score"],
            retries=result["retries"]
        )
    except TimeoutError:
        raise HTTPException(
            status_code=504,
            detail="Agent execution timed out"
        )

#     What the interviewer may evaluate
# - API design.
# - Input validation.
# - Asynchronous execution.
# - Error handling.
# - Timeout strategy.
# - Structured responses.
# - Separation of responsibilities.
# - Production readiness.
# For production, I would additionally implement authentication, model and tool timeouts, rate limits, observability and cancellation handling.