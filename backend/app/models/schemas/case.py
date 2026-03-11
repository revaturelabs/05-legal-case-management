from pydantic import BaseModel, Field
from typing import Optional


class CaseCreateSchema(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    client_name: str = Field(..., min_length=1, max_length=200)
    case_type: str = Field(..., pattern="^(civil|criminal|corporate|family|property|other)$")
    description: str = Field(..., min_length=1, max_length=5000)
    assigned_attorney: Optional[str] = None
    filing_date: Optional[str] = None


class CaseUpdateSchema(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    client_name: Optional[str] = Field(None, min_length=1, max_length=200)
    case_type: Optional[str] = Field(None, pattern="^(civil|criminal|corporate|family|property|other)$")
    description: Optional[str] = Field(None, min_length=1, max_length=5000)
    assigned_attorney: Optional[str] = None
    status: Optional[str] = Field(None, pattern="^(open|active|pending|closed|archived)$")
    version: int


class CaseListParams(BaseModel):
    page: int = Field(1, ge=1)
    limit: int = Field(10, ge=1, le=100)
    status: Optional[str] = None
    case_type: Optional[str] = None
    assigned_attorney: Optional[str] = None
    search: Optional[str] = None
