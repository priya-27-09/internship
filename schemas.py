from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    session_id: str
    message: str = Field(min_length=1, max_length=500)


class ChatResponse(BaseModel):
    reply: str
    history: list


class StudentIn(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    department: str
    marks: int = Field(ge=0, le=100)
class StudentOut(BaseModel):
    id: int
    name: str
    department: str
    marks: int