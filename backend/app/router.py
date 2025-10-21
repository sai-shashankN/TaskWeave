from fastapi import APIRouter
from .models import RunRequest, RunResponse, RunEvent
from .chains import build_agent

router = APIRouter()

@router.post("/run", response_model=RunResponse)
async def run(req: RunRequest):
    agent = build_agent()
    events: list[RunEvent] = []
    try:
        result = agent.invoke({"input": req.prompt})
        final_text = result["output"] if isinstance(result, dict) and "output" in result else str(result)
        events.append(RunEvent(step=1, message="Agent finished"))
        return RunResponse(final_answer=final_text, events=events)
    except Exception as e:
        events.append(RunEvent(step=1, message=f"ERROR: {e}"))
        return RunResponse(final_answer="Execution failed", events=events)
