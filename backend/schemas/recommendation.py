from datetime import date

from pydantic import BaseModel, Field, model_validator


class RecommendationRequest(BaseModel):
    query: str = Field(min_length=1, max_length=2000)
    start_date: date
    end_date: date
    required_skill_ids: list[int] = Field(min_length=1)

    @model_validator(mode="after")
    def validate_request(self):
        self.query = self.query.strip()

        if not self.query:
            raise ValueError("Query must not be empty")

        if self.end_date < self.start_date:
            raise ValueError("End date must be on or after start date")

        if any(skill_id <= 0 for skill_id in self.required_skill_ids):
            raise ValueError("Skill IDs must be positive")

        if len(self.required_skill_ids) != len(set(self.required_skill_ids)):
            raise ValueError("Skill IDs must be unique")

        return self


class RecommendationCandidate(BaseModel):
    employee_id: int
    name: str
    source: str
    matched_skills: list[str]
    missing_skills: list[str]
    match_type: str
    peak_workload_percentage: float
    available_capacity_percentage: float
    availability_status: str
    start_date: date
    end_date: date


class RecommendationResponse(BaseModel):
    answer: str
    sources: list[str]
    candidates: list[RecommendationCandidate]