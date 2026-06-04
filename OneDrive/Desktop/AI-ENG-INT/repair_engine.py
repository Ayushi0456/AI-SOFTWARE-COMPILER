def repair_schema(schema):

    if "ui" not in schema:
        schema["ui"] = {
            "pages": []
        }

    if "api" not in schema:
        schema["api"] = {
            "endpoints": []
        }

    if "database" not in schema:
        schema["database"] = {
            "tables": []
        }

    if "auth" not in schema:
        schema["auth"] = {
            "roles": ["Admin", "User"]
        }

    return schema