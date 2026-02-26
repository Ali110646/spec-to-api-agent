from utils.logger import log_think


class ContractAgent:
    def generate(self, requirements: dict):
        log_think("Generating API contract (endpoints + schemas)...")

        api_contract = {
            "endpoints": [
                {
                    "path": "/events",
                    "method": "POST",
                    "request": {
                        "title": "string",
                        "date": "datetime",
                        "location": "string",
                        "description": "string",
                        "capacity": "integer"
                    },
                    "response": {
                        "id": "integer",
                        "message": "Event created successfully"
                    }
                },
                {
                    "path": "/events",
                    "method": "GET",
                    "request": None,
                    "response": "List of events"
                },
                {
                    "path": "/events/{event_id}/rsvp",
                    "method": "POST",
                    "request": {
                        "user_id": "integer",
                        "status": "string"
                    },
                    "response": {
                        "message": "RSVP successful"
                    }
                }
            ],
            "error_responses": [
                "400 Bad Request",
                "404 Not Found",
                "500 Internal Server Error"
            ]
        }

        return api_contract
