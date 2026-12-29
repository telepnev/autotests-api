from jsonschema import validate

json_schema = {
    "type": "object",
    "properties": {
        "name": {"type": "string"},
        "age": {"type": "number"}
    },
    "required": ["name"],
    "required": ["age"]
}

data = {
    "name": "1",
    "age": "30.2"
}

validate(instance=data, schema=json_schema)
