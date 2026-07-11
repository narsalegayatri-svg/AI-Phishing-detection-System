from urllib.parse import urlparse
import re


def get_url_features(url):
    """
    Extract URL-based features for AI model.
    Returns a dictionary.
    """

    # ---------------------------------------------
    # Normalize URL
    # ---------------------------------------------

    if not isinstance(url, str):
        url = str(url)

    url = url.strip()

    if not url.startswith(("http://", "https://")):
        url = "http://" + url

    # ---------------------------------------------
    # Parse URL
    # ---------------------------------------------

    try:
        parsed = urlparse(url)

    except ValueError:

        return {
            "url_length": 0,
            "domain_length": 0,
            "path_length": 0,
            "query_length": 0,
            "https": 0,
            "has_ip": 0,
            "dot_count": 0,
            "hyphen_count": 0,
            "slash_count": 0,
            "underscore_count": 0,
            "equal_count": 0,
            "ampersand_count": 0,
            "question_count": 0,
            "percent_count": 0,
            "at_count": 0,
            "digit_count": 0,
            "letter_count": 0,
            "special_count": 0,
            "subdomain_count": 0,
        }

    domain = parsed.netloc.lower()
    path = parsed.path
    query = parsed.query

    features = {}

    # ---------------------------------------------
    # Basic Length Features
    # ---------------------------------------------

    features["url_length"] = len(url)
    features["domain_length"] = len(domain)
    features["path_length"] = len(path)
    features["query_length"] = len(query)

    # ---------------------------------------------
    # HTTPS
    # ---------------------------------------------

    features["https"] = 1 if parsed.scheme == "https" else 0

    # ---------------------------------------------
    # IP Address Detection
    # ---------------------------------------------

    ip_pattern = r"^(\d{1,3}\.){3}\d{1,3}$"

    features["has_ip"] = 1 if re.match(ip_pattern, domain) else 0

    # ---------------------------------------------
    # Character Counts
    # ---------------------------------------------

    features["dot_count"] = url.count(".")
    features["hyphen_count"] = url.count("-")
    features["slash_count"] = url.count("/")
    features["underscore_count"] = url.count("_")
    features["equal_count"] = url.count("=")
    features["ampersand_count"] = url.count("&")
    features["question_count"] = url.count("?")
    features["percent_count"] = url.count("%")
    features["at_count"] = url.count("@")

    # ---------------------------------------------
    # Digit Count
    # ---------------------------------------------

    features["digit_count"] = sum(c.isdigit() for c in url)

    # ---------------------------------------------
    # Letter Count
    # ---------------------------------------------

    features["letter_count"] = sum(c.isalpha() for c in url)

    # ---------------------------------------------
    # Special Character Count
    # ---------------------------------------------

    features["special_count"] = sum(
        1 for c in url if not c.isalnum()
    )

    # ---------------------------------------------
    # Subdomain Count
    # ---------------------------------------------

    if domain:

        parts = domain.split(".")

        if len(parts) > 2:
            features["subdomain_count"] = len(parts) - 2
        else:
            features["subdomain_count"] = 0

    else:
        features["subdomain_count"] = 0

    return features