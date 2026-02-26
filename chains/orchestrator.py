import json
from agents.requirement_agent import RequirementAgent
from agents.schema_agent import SchemaAgent
from agents.contract_agent import ContractAgent
from agents.code_agent import CodeAgent
from agents.validation_agent import ValidationAgent
from agents.doc_agent import DocumentationAgent
from utils.logger import log_think, log_act, log_observe


class SpecToAPIOrchestrator:
    def __init__(self):
        self.requirement_agent = RequirementAgent()
        self.schema_agent = SchemaAgent()
        self.contract_agent = ContractAgent()
        self.code_agent = CodeAgent()
        self.validation_agent = ValidationAgent()
        self.doc_agent = DocumentationAgent()

    def run(self, specification: str):
        log_think("Starting Specification-to-API Builder Agent")

        # Step 1: Requirement Extraction
        log_act("Extracting structured requirements...")
        requirements = self.requirement_agent.extract(specification)

        # Step 2: Schema Design
        log_act("Designing database schema...")
        db_schema = self.schema_agent.design(requirements)

        # Step 3: API Contract Generation
        log_act("Generating API contract...")
        api_contract = self.contract_agent.generate(requirements)

        # Step 4: Code Generation
        log_act("Generating FastAPI backend code...")
        code_status = self.code_agent.generate(api_contract, db_schema)

        # Step 5: Validation
        log_act("Validating internal consistency...")
        validation_results = self.validation_agent.validate(
            requirements, db_schema, api_contract
        )

        # Step 6: Documentation
        log_act("Generating OpenAPI-style documentation...")
        documentation = self.doc_agent.generate(api_contract)

        log_observe("Agent execution completed")

        return {
            "requirements": requirements,
            "database_schema": db_schema,
            "api_contract": api_contract,
            "generated_code_status": code_status,
            "validation_results": validation_results,
            "documentation": documentation
        }
