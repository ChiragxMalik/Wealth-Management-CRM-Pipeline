from pydantic import BaseModel
from typing import Literal, Any

class CRMFieldUpdate(BaseModel):
    field_name: str
    current_value: Any
    new_value: Any
    confidence: Literal["high", "medium", "low"]
    rationale: str

class ActionItem(BaseModel):
    description: str
    assignee: Literal["advisor", "operations"]
    priority: Literal["high", "medium", "low"]

class FlaggedItem(BaseModel):
    item: str
    reason: str
    source_quote: str

class FollowUpEmail(BaseModel):
    subject: str
    body: str

class TranscriptResult(BaseModel):
    transcript_id: str
    client_name: str
    crm_updates: list[CRMFieldUpdate]
    action_items: list[ActionItem]
    flagged_for_review: list[FlaggedItem]
    follow_up_email: FollowUpEmail
