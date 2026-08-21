#!/usr/bin/env python3
"""Basic error-based SQLi tester for authorized targets only."""

import argparse
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

import requests
from colorama import Fore, init

init(autoreset=True)

PAYLOADS = ["'", '"', "' OR '1'='1", '" OR "1"="1']
ERRORS = ["sql", "syntax", "mysql", "database error", "warning", "odbc", "postgresql", "sqlite"]


def build_test_urls(url):
    parts = urlsplit(url)
    params = parse_qsl(parts.query, keep_blank_values=True)

    if not params:
        # Give parameter-less URLs a harmless probe parameter.
        params = [("q", "")]

    for index, (name, original_value) in enumerate(params):
        for payload in PAYLOADS:
            modified = list(params)
            modified[index] = (name, original_value + payload)
            query = urlencode(modified)
            yield urlunsplit((parts.scheme, parts.netloc, parts.path, query, parts.fragment)), payload


def test_sqli(url):
    print(f"{Fore.CYAN}[*] Testing: {url}{Fore.RESET}\n")

    for test_url, payload in build_test_urls(url):
        try:
            response = requests.get(
                test_url,
                timeout=5,
                headers={"User-Agent": "basic-sqli-tester/1.0"},
            )
            content = response.text.lower()

            matches = [error for error in ERRORS if error in content]
            if matches:
                print(f"{Fore.RED}[!] POSSIBLE SQLi: {test_url}{Fore.RESET}")
                print(f"    Triggered with: {payload}")
                print(f"    Error signatures: {', '.join(matches)}")
                return True
        except requests.RequestException:
            continue

    print(f"{Fore.GREEN}[-] No obvious SQL errors found{Fore.RESET}")
    return False


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Basic SQLi tester for authorized targets")
    parser.add_argument("-u", "--url", required=True, help="URL with a query parameter to test")
    args = parser.parse_args()
    test_sqli(args.url)
