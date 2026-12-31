"""
API Request and Response Models
Pydantic for input validation and response structure
"""
from pydantic import BaseModel,Field
from datetime import datetime,timezone

class ChatRequest(BaseModel):
    """Incomming chat request"""

    message:str=Field(
        min_length=1,
        max_length=1000,
        description="user's message to agent"
    )

    thread_id:str=Field(default="default",description="Conversation Thread ID")

class ChatResponse(BaseModel):
    """Chat response returned to the client"""
    response:str
    thread_id:str
    model_used:str
    cached:bool=False
    processing_time_ms:float
    security_notes:list[str]=Field(default_factory=list)
    timestamp:str=Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())

class HealthResponse(BaseModel):
    status:str="healthy"
    environment:str
    version:str="1.2.0"
    checks:dict={}

class MetricsResponse(BaseModel):
    """Metrics check response"""

    total_requests:int
    total_errors:int
    error_rate:str
    avg_latency_ms:float
    cache_hit_rate:str
    total_input_tokens:int
    total_output_tokens:int

class ErrorResponse(BaseModel):
    """Standard Error Response"""

    error:str
    details:str|None=None
    request_id:str|None=None








