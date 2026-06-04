def validate_schema(schema):

    errors = []

    required_keys = [
        "ui",
        "api",
        "database",
        "auth"
    ]

    for key in required_keys:
        if key not in schema:
            errors.append(f"Missing key: {key}")

    return errors