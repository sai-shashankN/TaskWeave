import os
import time
from typing import List, Dict, Any, ClassVar, Type
from pydantic import BaseModel, Field
from langchain.tools import BaseTool
from langchain_core.callbacks import CallbackManagerForToolRun

# --- Simple in-memory notes db ---
NOTES_DB: List[str] = []

class SearchArgs(BaseModel):
    query: str = Field(..., description="Search query")

class ReadFileArgs(BaseModel):
    path: str = Field(..., description="Path to a UTF-8 text file")

class SaveNoteArgs(BaseModel):
    text: str

class GetNotesArgs(BaseModel):
    pass

class SleepArgs(BaseModel):
    seconds: int = Field(..., ge=0, le=5)

class ToolOutput(dict):
    pass

class LocalSearchTool(BaseTool):
    name: ClassVar[str] = "web_search"
    description: ClassVar[str] = "Search the web (mocked: returns canned results for demo)."
    args_schema: ClassVar[Type[SearchArgs]] = SearchArgs

    def _run(self, query: str, run_manager: CallbackManagerForToolRun | None = None) -> str:
        # In a real app, call a safe search API like SerpAPI/Brave/DDG here.
        results = [
            {"title": "Whatfix AI overview", "url": "https://whatfix.com/"},
            {"title": "LLM agent patterns", "url": "https://langchain.dev/"},
        ]
        return str(results)

    async def _arun(self, *args: Any, **kwargs: Any):
        raise NotImplementedError

class ReadFileTool(BaseTool):
    name: ClassVar[str] = "read_file"
    description: ClassVar[str] = "Read a local UTF-8 text file by absolute or relative path."
    args_schema: ClassVar[Type[ReadFileArgs]] = ReadFileArgs

    def _run(self, path: str, run_manager: CallbackManagerForToolRun | None = None) -> str:
        if not os.path.exists(path):
            return f"ERROR: file not found: {path}"
        with open(path, "r", encoding="utf-8") as f:
            return f.read()[:20000]

    async def _arun(self, *args: Any, **kwargs: Any):
        raise NotImplementedError

class SaveNoteTool(BaseTool):
    name: ClassVar[str] = "save_note"
    description: ClassVar[str] = "Append a note string to the in-memory notes DB."
    args_schema: ClassVar[Type[SaveNoteArgs]] = SaveNoteArgs

    def _run(self, text: str, run_manager: CallbackManagerForToolRun | None = None) -> str:
        NOTES_DB.append(text)
        return f"Saved note #{len(NOTES_DB)}"

    async def _arun(self, *args: Any, **kwargs: Any):
        raise NotImplementedError

class GetNotesTool(BaseTool):
    name: ClassVar[str] = "get_notes"
    description: ClassVar[str] = "Return all notes from the in-memory notes DB."
    args_schema: ClassVar[Type[GetNotesArgs]] = GetNotesArgs

    def _run(self, run_manager: CallbackManagerForToolRun | None = None) -> str:
        if not NOTES_DB:
            return "[]"
        return str(NOTES_DB[-10:])

    async def _arun(self, *args: Any, **kwargs: Any):
        raise NotImplementedError

class SleepTool(BaseTool):
    name: ClassVar[str] = "sleep"
    description: ClassVar[str] = "Wait a few seconds (0-5) to simulate long-running tasks."
    args_schema: ClassVar[Type[SleepArgs]] = SleepArgs

    def _run(self, seconds: int, run_manager: CallbackManagerForToolRun | None = None) -> str:
        time.sleep(seconds)
        return f"Slept {seconds}s"

    async def _arun(self, *args: Any, **kwargs: Any):
        raise NotImplementedError

def get_tools() -> List[BaseTool]:
    return [
        LocalSearchTool(),
        ReadFileTool(),
        SaveNoteTool(),
        GetNotesTool(),
        SleepTool(),
    ]
