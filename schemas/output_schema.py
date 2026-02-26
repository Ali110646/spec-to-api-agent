from pydantic import BaseModel
from typing import List, Dict, Any


class RequirementOutput(BaseModel):
    entities: List[str]
    operations: List[str]
    constraints: List[str]
    edge_cases: List[str]


class FinalOutput(BaseModel):
    requirements: Dict[str, Any]
    database_schema: Dict[str, Any]
    api_contract: Dict[str, Any]
    generated_code_status: str
    validation_results: List[str]
    documentation: Dict[str, Any]
