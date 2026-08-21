# Basic SQLi Tester

A small, error-based SQL injection tester for learning and authorized security testing.

> **For educational use on authorized targets only**

## Features

- Tests common quote and boolean SQLi payloads
- Injects payloads into existing URL query parameters
- Reports likely database error signatures
- Includes request timeout handling

## Usage

Install dependencies:

```bash
pip install requests colorama
```

Run against a target you own or have explicit permission to test:

```bash
python sqli_tester.py -u "https://testsite.com/page?id=1"
```

This is a basic heuristic scanner. A positive result is not proof of SQL injection, and a negative result does not prove a target is safe.
