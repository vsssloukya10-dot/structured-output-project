
import json
from jsonschema import validate, ValidationError

# Define JSON Schema
schema = {
    "type": "object",
    "properties": {
        "topic": {"type": "string"},
        "description": {"type": "string"},
        "difficulty": {
            "type": "string",
            "enum": ["Beginner", "Intermediate", "Advanced"]
        }
    },
    "required": ["topic", "description", "difficulty"]
}

# Generate sample JSON output
data = {
    "topic": "Python",
    "description": "A beginner-friendly programming language",
    "difficulty": "Beginner"
}

# Validate JSON output
try:
    validate(instance=data, schema=schema)

    print("JSON validation successful!")
    print("\nStructured Output:")
    print(json.dumps(data, indent=4))

except ValidationError as error:
    print("Invalid JSON:", error.message)