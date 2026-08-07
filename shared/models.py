from pydantic import BaseModel


class ReconciliationIssue(BaseModel):

    transaction_id: str

    issue_type: str

    merchant: str

    bank_amount: float
    gateway_amount: float

    bank_date: str
    gateway_date: str

class InvestigationResult(BaseModel):
    summary: str
    root_cause: str
    possible_causes: list[str]
    recommendation: str
    confidence: float

from typing import Optional


from typing import Optional

class CaseFile(BaseModel):
    issue: ReconciliationIssue

    investigation: Optional[InvestigationResult] = None

    status: str = "OPEN"

    assigned_to: str = "AI"

    decision: str = "PENDING"

    requires_human: bool = False

    priority: str = "MEDIUM"

    timeline: list[dict] = []


class WorkflowContext(BaseModel):

    case: CaseFile

    current_step: str = "START"

    completed_steps: list[str] = []

    errors: list[str] = []

    metadata: dict = {}