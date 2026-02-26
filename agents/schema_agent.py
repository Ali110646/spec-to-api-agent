from utils.logger import log_think


class SchemaAgent:
    def design(self, requirements: dict):
        log_think("Designing database schema based on requirements...")

        entities = requirements.get("entities", [])

        schema = {}

        if "Event" in entities:
            schema["events"] = {
                "id": "Integer (Primary Key)",
                "title": "String",
                "date": "DateTime",
                "location": "String",
                "description": "Text",
                "capacity": "Integer"
            }

        if "User" in entities:
            schema["users"] = {
                "id": "Integer (Primary Key)",
                "name": "String",
                "email": "String (Unique)"
            }

        if "RSVP" in entities:
            schema["rsvps"] = {
                "id": "Integer (Primary Key)",
                "user_id": "ForeignKey(users.id)",
                "event_id": "ForeignKey(events.id)",
                "status": "String"
            }

        return schema
