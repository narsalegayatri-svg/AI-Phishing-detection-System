from urllib.parse import urlparse


def is_valid_url(url):
    parsed_url = urlparse(url)
    return all([parsed_url.scheme, parsed_url.netloc])


def get_url_length(url):
    return len(url)


def url_length_status(length):

    if length < 50:
        return "Normal"

    elif length < 100:
        return "Long"

    else:
        return "Suspicious"

def check_https(url):
    """
    Check if the URL uses HTTPS.
    """

    if url.startswith("https://"):
        return "Secure"

    return "Not Secure"



import re

def has_ip_address(url):
    """
    Check whether the URL contains an IP address.
    """

    ip_pattern = r"(\d{1,3}\.){3}\d{1,3}"

    if re.search(ip_pattern, url):
        return True

    return False

def special_character_status(count):
    """
    Classify special character count.
    """

    if count <= 5:
        return "Normal"

    elif count <= 10:
        return "Moderate"

    else:
        return "Suspicious"

def count_special_characters(url):
    """
    Count special characters in the URL.
    """

    special_chars = "@?=&%-_#."

    count = 0

    for char in url:

        if char in special_chars:
            count += 1

    return count