from pydantic import BaseModel
from typing import Optional


class AIModel(BaseModel):
    model_id: int
    name: str
    provider: str
    task: str
    parameters_b: float
    supports_local: bool
    context_window: int


class AIModelUpdate(BaseModel):
    name: Optional[str] = None
    provider: Optional[str] = None
    task: Optional[str] = None
    parameters_b: Optional[float] = None
    supports_local: Optional[bool] = None
    context_window: Optional[int] = None