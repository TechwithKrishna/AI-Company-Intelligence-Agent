
from pydantic import BaseModel, Field, HttpUrl
from typing import Optional



class TeamMember(BaseModel):
    name: str
    role: Optional[str] = None
    linkedin_url: Optional[str] = None
    evidence_quote: Optional[str] = None
    source_url: Optional[str] = None



class CompanyIntelligence(BaseModel):
    domain: str

    company_overview: str = Field(
        description="A concise two-sentence company overview"
    )

    target_audience: list[str] = Field(
        description="Ideal customer profile and target users"
    )

    contact_points: list[str] = Field(
        description="Public company email addresses"
    )

    leadership: list[TeamMember] = Field(
        description="Company leaders and team members"
    )

    confidence_score: float = Field(
        ge=0.0,
        le=1.0,
        description="Estimated extraction confidence"
    )

    sources: list[str] = Field(
        description="URLs supporting the extracted information"
    )

    status: str = "success"

