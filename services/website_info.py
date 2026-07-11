import socket
import ssl
from urllib.parse import urlparse
from datetime import datetime, timezone
import whois


def get_website_info(url):
    try:
        parsed = urlparse(url)

        domain = parsed.netloc

        if domain == "":
            domain = url.split("/")[0]

        domain = domain.split(":")[0]

        # ------------------------
        # IP Address
        # ------------------------
        try:
            ip_address = socket.gethostbyname(domain)
        except:
            ip_address = "Not Available"

        # ------------------------
        # SSL Status
        # ------------------------
        try:
            context = ssl.create_default_context()

            with socket.create_connection((domain, 443), timeout=5) as sock:
                with context.wrap_socket(sock, server_hostname=domain):
                    ssl_status = "Valid"

        except:
            ssl_status = "Invalid"

        # ------------------------
        # WHOIS
        # ------------------------
        registrar = "Not Available"
        domain_age = "Not Available"

        try:
            w = whois.whois(domain)

            registrar = w.registrar

            creation = w.creation_date

            if isinstance(creation, list):
                creation = creation[0]

            if creation:
                now = datetime.now(timezone.utc)

                years = (now - creation).days // 365

                domain_age = f"{years} Years"

        except:
            pass

        return {
            "domain": domain,
            "ip_address": ip_address,
            "ssl_status": ssl_status,
            "registrar": registrar,
            "domain_age": domain_age
        }

    except:

        return {
            "domain": "Unknown",
            "ip_address": "Unknown",
            "ssl_status": "Unknown",
            "registrar": "Unknown",
            "domain_age": "Unknown"
        }