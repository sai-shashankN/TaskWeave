from pydantic import BaseModel, Field
from typing import List, Optional, Any, Dict

class RunRequest(BaseModel):
    prompt: str = Field(..., description="User goal or instruction")
    files: Optional[List[str]] = Field(default=None, description="Optional list of local file paths to consider")
    notes: Optional[str] = Field(default=None, description="Optional user notes to seed context")
    max_steps: int = Field(default=6, ge=1, le=20)

class ToolCall(BaseModel):
    name: str
    args: Dict[str, Any]
    output: Any

class RunEvent(BaseModel):
    step: int
    message: str
    tool_call: Optional[ToolCall] = None

class RunResponse(BaseModel):
    final_answer: str
    events: List[RunEvent]