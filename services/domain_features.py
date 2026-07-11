import math
from pyexpat import features
from urllib.parse import urlparse


def calculate_entropy(text):
    """
    Calculate Shannon Entropy.
    High entropy often indicates random-looking domains.
    """

    if not text:
        return 0

    entropy = 0

    for char in set(text):

        p = text.count(char) / len(text)

        entropy -= p * math.log2(p)

    return round(entropy, 3)


def get_domain_features(url):

    if not url.startswith(("http://", "https://")):
        url = "http://" + url

    parsed = urlparse(url)

    domain = parsed.netloc.lower()

    if domain.startswith("www."):
        domain = domain[4:]

    features = {}

    # -----------------------------
    # Shortened URL Detection
    # -----------------------------

    shorteners = [
        "bit.ly",
        "tinyurl.com",
        "goo.gl",
        "t.co",
        "ow.ly",
        "is.gd",
        "buff.ly",
        "cutt.ly",
        "rebrand.ly",
        "shorturl.at"
    ]

    features["shortened_url"] = 1 if domain in shorteners else 0

    # -----------------------------
    # Risky TLD Detection
    # -----------------------------

    risky_tlds = [
        ".xyz",
        ".top",
        ".tk",
        ".gq",
        ".ml",
        ".cf",
        ".ga",
        ".work",
        ".click",
        ".zip"
    ]

    features["risky_tld"] = 0

    for tld in risky_tlds:

        if domain.endswith(tld):

            features["risky_tld"] = 1
            break

    # -----------------------------
    # Domain Entropy
    # -----------------------------

    features["domain_entropy"] = calculate_entropy(domain)

    # -----------------------------
    # Repeated Characters
    # -----------------------------

    repeated = 0

    for i in range(len(domain) - 2):

        if domain[i] == domain[i + 1] == domain[i + 2]:
            repeated = 1
            break

    features["repeated_chars"] = repeated

    # -----------------------------
    # Random Looking Domain
    # -----------------------------

    vowels = "aeiou"

    vowel_count = sum(c in vowels for c in domain if c.isalpha())

    consonant_count = sum(
        c.isalpha() and c not in vowels
        for c in domain
    )

    if consonant_count > vowel_count * 3:
        features["random_domain"] = 1
    else:
        features["random_domain"] = 0

    features["benign_score"] = benign_structure_score(url)
    features["phishing_score"] = phishing_structure_score(url)
    
    return features

def benign_structure_score(url):

    from urllib.parse import urlparse

    parsed = urlparse(url)

    domain = parsed.netloc.lower()

    score = 0

    if parsed.scheme == "https":
        score += 1

    if domain.count(".") <= 2:
        score += 1

    if "-" not in domain:
        score += 1

    if "@" not in url:
        score += 1

    if len(domain) < 30:
        score += 1

    return score


def phishing_structure_score(url):

    score = 0

    suspicious = [
        "login",
        "verify",
        "update",
        "secure",
        "account",
        "bank",
        "paypal",
        "password"
    ]

    url = url.lower()

    for word in suspicious:

        if word in url:
            score += 1

    if url.count("-") >= 2:
        score += 1

    if "@" in url:
        score += 2

    if len(url) > 75:
        score += 1

    return score