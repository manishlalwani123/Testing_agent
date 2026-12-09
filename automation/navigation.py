
import requests
from urllib.parse import urlparse


def check_link(url):
    """Check whether a website link is accessible."""

    if not url:
        return {
            "url": url,
            "status": "INVALID",
            "status_code": None
        }

    parsed = urlparse(url)

    if parsed.scheme not in ("http", "https"):
        return {
            "url": url,
            "status": "SKIPPED",
            "status_code": None
        }

    try:
        response = requests.get(
            url,
            timeout=10,
            allow_redirects=True,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        status_code = response.status_code

        return {
            "url": url,
            "status_code": status_code,
            "status": "WORKING" if status_code < 400 else "BROKEN"
        }

    except requests.RequestException as error:
        return {
            "url": url,
            "status": "ERROR",
            "status_code": None,
            "error": str(error)
        }


def check_all_links(links):
    """Check multiple links and return their results."""

    results = []

    for link in links:
        result = check_link(link.get("url"))
        results.append(result)

    return results
