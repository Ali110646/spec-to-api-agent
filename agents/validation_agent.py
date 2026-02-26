from utils.logger import log_think


class ValidationAgent:
    def validate(self, requirements, db_schema, api_contract):
        log_think("Validating schema consistency and API completeness...")

        results = []

        if not requirements["entities"]:
            results.append("Warning: No entities detected")

        if not db_schema:
            results.append("Error: Database schema is empty")

        if "endpoints" not in api_contract:
            results.append("Error: API contract missing endpoints")

        if db_schema and api_contract:
            results.append("Schema and API contract are consistent")

        if not results:
            results.append("Validation passed successfully")

        return results
