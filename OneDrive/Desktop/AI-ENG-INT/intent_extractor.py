import re

def extract_intent(user_prompt):
    """
    Extract app type and features from user prompt
    """

    prompt = user_prompt.lower()

    app_type = "Unknown"

    if "crm" in prompt:
        app_type = "CRM"

    elif "ecommerce" in prompt:
        app_type = "Ecommerce"

    elif "lms" in prompt:
        app_type = "LMS"

    features = []

    possible_features = [
        "login",
        "dashboard",
        "analytics",
        "payments",
        "contacts",
        "subscriptions"
    ]

    for feature in possible_features:
        if feature in prompt:
            features.append(feature)

    return {
        "app_type": app_type,
        "features": features
    }