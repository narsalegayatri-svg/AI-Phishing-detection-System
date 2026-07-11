def get_keyword_features(url):
    """
    Extract suspicious keyword features from URL.
    Returns a dictionary.
    """

    url = url.lower()

    keywords = [
        "login",
        "signin",
        "verify",
        "update",
        "secure",
        "account",
        "bank",
        "paypal",
        "password",
        "confirm",
        "wallet",
        "payment",
        "invoice",
        "admin",
        "reset",
        "otp",
        "token",
        "authenticate"
    ]

    features = {}

    keyword_count = 0

    for word in keywords:
        if word in url:
            keyword_count += 1

    features["keyword_count"] = keyword_count

    # Individual keyword flags

    features["has_login"] = 1 if "login" in url else 0

    features["has_verify"] = 1 if "verify" in url else 0

    features["has_update"] = 1 if "update" in url else 0

    features["has_secure"] = 1 if "secure" in url else 0

    features["has_account"] = 1 if "account" in url else 0

    features["has_bank"] = 1 if "bank" in url else 0

    features["has_password"] = 1 if "password" in url else 0

    features["has_paypal"] = 1 if "paypal" in url else 0

    features["has_admin"] = 1 if "admin" in url else 0

    return features