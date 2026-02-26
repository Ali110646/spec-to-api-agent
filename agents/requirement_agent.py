from utils.logger import log_think


class RequirementAgent:
    def extract(self, specification: str):
        log_think("Analyzing specification and extracting structured requirements...")

        spec_lower = specification.lower()

        entities = []
        operations = []
        constraints = []
        edge_cases = []

        # Basic rule-based reasoning (structural, not random text)
        if "event" in spec_lower:
            entities.append("Event")

        if "user" in spec_lower or "rsvp" in spec_lower:
            entities.append("User")
            entities.append("RSVP")

        # Operations detection
        if "create" in spec_lower:
            operations.append("Create entity")
        if "view" in spec_lower or "get" in spec_lower:
            operations.append("View entities")
        if "update" in spec_lower:
            operations.append("Update entity")
        if "delete" in spec_lower:
            operations.append("Delete entity")
        if "rsvp" in spec_lower:
            operations.append("RSVP to event")

        # Constraints reasoning
        if "capacity" in spec_lower:
            constraints.append("Event capacity must not be exceeded")

        if "date" in spec_lower:
            constraints.append("Event must have valid date format")

        # Edge cases reasoning
        edge_cases.extend([
            "Invalid input data",
            "Empty request payload",
            "Entity not found",
            "Duplicate entries"
        ])

        return {
            "entities": list(set(entities)),
            "operations": operations,
            "constraints": constraints,
            "edge_cases": edge_cases
        }
