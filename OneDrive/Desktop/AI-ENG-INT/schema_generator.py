def generate_schema(intent):

    app_type = intent["app_type"]
    features = intent["features"]

    schema = {
        "ui": {
            "pages": []
        },
        "api": {
            "endpoints": []
        },
        "database": {
            "tables": []
        },
        "auth": {
            "roles": ["Admin", "User"]
        }
    }

    if "login" in features:
        schema["ui"]["pages"].append("Login Page")
        schema["api"]["endpoints"].append("/login")
        schema["database"]["tables"].append("users")

    if "dashboard" in features:
        schema["ui"]["pages"].append("Dashboard")

    if "contacts" in features:
        schema["ui"]["pages"].append("Contacts Page")
        schema["api"]["endpoints"].append("/contacts")
        schema["database"]["tables"].append("contacts")

    if "payments" in features:
        schema["ui"]["pages"].append("Payment Page")
        schema["api"]["endpoints"].append("/payments")
        schema["database"]["tables"].append("payments")

    return schema