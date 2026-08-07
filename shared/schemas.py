from typing import List, Dict, Optional
from pydantic import BaseModel, Field


class Case(BaseModel):
    case_id: str
    case_type: str

    transactions: List[Dict] = Field(default_factory=list)
    documents: List[str] = Field(default_factory=list)

    complaint: Optional[str] = None
    merchant_id: Optional[str] = None

    metadata: Dict = Field(default_factory=dict)


class AgentResponse(BaseModel):
    action: str
    confidence: float

    reasoning: str

    evidence: List[str] = Field(default_factory=list)

    requires_human: bool