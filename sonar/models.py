from typing import List, Optional
from pydantic import BaseModel, Field

class ApplicationIdentity(BaseModel):
    name: str = Field(..., description="Display name of the application")
    website: str = Field(..., description="Official homepage URL")
    category: str = Field(..., description="Category of the application (e.g., CRM, Customer Support)")
    description: str = Field(..., description="Brief description of the product, max 25 words")

class DeveloperExperience(BaseModel):
    authentication: List[str] = Field(default_factory=list, description="Authentication methods (e.g., OAuth2, API Key)")
    developer_access: str = Field(..., description="Access model (e.g., Self Serve, Contact Sales)")
    pricing_gate: str = Field(..., description="Pricing model (e.g., Free, Paid, Enterprise)")
    trial_available: Optional[bool] = Field(None, description="Is a trial available?")
    approval_required: Optional[bool] = Field(None, description="Is manual approval required for API access?")

class APICapabilities(BaseModel):
    public_api: Optional[bool] = Field(None, description="Does the application expose a public API?")
    api_types: List[str] = Field(default_factory=list, description="Types of APIs (e.g., REST, GraphQL)")
    sdk_available: Optional[bool] = Field(None, description="Are official SDKs available?")
    webhooks: Optional[bool] = Field(None, description="Are webhooks supported?")
    rate_limits_documented: Optional[bool] = Field(None, description="Are rate limits explicitly documented?")
    existing_mcp: Optional[bool] = Field(None, description="Is there an existing MCP server available?")
    api_surface: str = Field(default="Unknown", description="Size of API surface (e.g., Small, Medium, Large)")

class Buildability(BaseModel):
    verdict: str = Field(..., description="Verdict (e.g., Excellent, Good, Moderate, Difficult, Not Feasible)")
    score: int = Field(0, description="Readiness score from 0-100")
    blockers: List[str] = Field(default_factory=list, description="List of integration blockers")
    reasoning: str = Field(..., description="Rationale for the verdict, max 80 words")

class Evidence(BaseModel):
    field: str = Field(..., description="The field this evidence supports")
    url: str = Field(..., description="Source URL")
    title: str = Field(..., description="Title of the source page")
    source_type: str = Field(..., description="Type of source (e.g., Official Docs, Developer Portal)")
    excerpt: str = Field(..., description="Relevant text excerpt")
    retrieved_at: str = Field(..., description="ISO 8601 timestamp")

class VerificationResult(BaseModel):
    status: str = Field(..., description="PASS, FAIL, or UNCERTAIN")
    checks: dict = Field(default_factory=dict, description="Results of individual verification checks")
    verified_at: str = Field(..., description="ISO 8601 timestamp")

class Confidence(BaseModel):
    score: int = Field(0, description="Confidence score from 0-100")
    band: str = Field(..., description="Confidence band (e.g., High, Medium, Low)")
    rationale: str = Field(..., description="Explanation of how the score was calculated")

class HumanAudit(BaseModel):
    human_reviewed: bool = Field(False, description="Has this record been human reviewed?")
    review_notes: str = Field("", description="Notes from the human reviewer")

class ResearchMetadata(BaseModel):
    retrieved_at: str = Field(..., description="ISO 8601 timestamp")
    processing_time_ms: int = Field(0, description="Time taken to process in milliseconds")
    schema_version: str = Field("1.0", description="Data Contract schema version")

class ApplicationRecord(BaseModel):
    id: str = Field(..., description="Lowercase slug of the application name")
    identity: ApplicationIdentity
    developer_experience: DeveloperExperience
    api: APICapabilities
    buildability: Buildability
    evidence: List[Evidence] = Field(default_factory=list)
    verification: VerificationResult
    confidence: Confidence
    audit: HumanAudit
    metadata: ResearchMetadata
