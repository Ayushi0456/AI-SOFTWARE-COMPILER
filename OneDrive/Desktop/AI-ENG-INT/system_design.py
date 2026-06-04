def generate_system_design(intent):

    app_type = intent["app_type"]
    features = intent["features"]

    design = {
        "application_type": app_type,
        "entities": [],
        "roles": ["Admin", "User"],
        "flows": []
    }

    # Default entity
    design["entities"].append("User")

    if "contacts" in features:
        design["entities"].append("Contact")
        design["flows"].append("Manage Contacts")

    if "payments" in features:
        design["entities"].append("Payment")
        design["flows"].append("Process Payments")

    if "dashboard" in features:
        design["flows"].append("View Dashboard")

    if "login" in features:
        design["flows"].append("User Login")

    return design