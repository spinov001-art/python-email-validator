"""
Email Validator — Check format, MX records, and disposable providers.
No API key needed. Uses DNS lookups only.
"""

import re
import socket
import sys


# Common disposable email domains
DISPOSABLE_DOMAINS = {
    "mailinator.com", "guerrillamail.com", "tempmail.com", "throwaway.email",
    "yopmail.com", "sharklasers.com", "guerrillamailblock.com", "grr.la",
    "dispostable.com", "mailnesia.com", "maildrop.cc", "10minutemail.com",
    "trashmail.com", "fakeinbox.com", "tempail.com", "emailondeck.com",
    "getnada.com", "mailcatch.com", "temp-mail.org", "mohmal.com",
    "mintemail.com", "spamgourmet.com", "mytemp.email", "burnermail.io",
}


def validate_format(email):
    """Check if email format is valid."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def get_mx_records(domain):
    """Look up MX records for a domain."""
    try:
        import dns.resolver
        answers = dns.resolver.resolve(domain, 'MX')
        return [(r.preference, str(r.exchange).rstrip('.')) for r in answers]
    except ImportError:
        # Fallback: use socket to check if domain resolves
        try:
            socket.getaddrinfo(domain, 25)
            return [(10, domain)]
        except socket.gaierror:
            return []
    except Exception:
        return []


def is_disposable(domain):
    """Check if domain is a known disposable email provider."""
    return domain.lower() in DISPOSABLE_DOMAINS


def validate_email(email):
    """Full email validation: format + MX + disposable check."""
    result = {
        "email": email,
        "valid_format": False,
        "has_mx": False,
        "is_disposable": False,
        "mx_records": [],
        "overall": False,
    }
    
    # Format check
    if not validate_format(email):
        return result
    result["valid_format"] = True
    
    # Extract domain
    domain = email.split("@")[1]
    
    # Disposable check
    result["is_disposable"] = is_disposable(domain)
    
    # MX record check
    mx = get_mx_records(domain)
    result["mx_records"] = mx
    result["has_mx"] = len(mx) > 0
    
    # Overall
    result["overall"] = result["valid_format"] and result["has_mx"] and not result["is_disposable"]
    
    return result


def validate_bulk(emails):
    """Validate a list of emails."""
    return [validate_email(e.strip()) for e in emails if e.strip()]


if __name__ == "__main__":
    test_emails = [
        "user@gmail.com",
        "test@mailinator.com",
        "invalid-email",
        "user@nonexistent-domain-xyz123.com",
        "hello@github.com",
    ]
    
    if len(sys.argv) > 1:
        test_emails = sys.argv[1:]
    
    print("📧 Email Validation Results\n")
    for email in test_emails:
        result = validate_email(email)
        status = "✅" if result["overall"] else "❌"
        reasons = []
        if not result["valid_format"]:
            reasons.append("bad format")
        if result["valid_format"] and not result["has_mx"]:
            reasons.append("no MX records")
        if result["is_disposable"]:
            reasons.append("disposable")
        
        reason_str = f" ({', '.join(reasons)})" if reasons else ""
        print(f"  {status} {email}{reason_str}")
