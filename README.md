# Python Email Validator — No API Key

Validate email addresses offline: format check, MX record lookup, and disposable email detection. Zero external dependencies.

## Quick Start

```bash
git clone https://github.com/spinov001-art/python-email-validator.git
cd python-email-validator

# Validate specific emails
python email_validator.py user@gmail.com test@mailinator.com bad-email

# Or use as a library
python -c "from email_validator import validate_email; print(validate_email('user@gmail.com'))"
```

Output:
```
📧 Email Validation Results

  ✅ user@gmail.com
  ❌ test@mailinator.com (disposable)
  ❌ bad-email (bad format)
```

## Features

- **Format validation**: RFC-compliant regex check
- **MX record lookup**: Verify the domain accepts email
- **Disposable detection**: 20+ known throwaway providers
- **Bulk validation**: Pass a list, get results for all
- **Zero dependencies**: Python stdlib only (optional `dnspython` for better MX)

## Use as Library

```python
from email_validator import validate_email, validate_bulk

# Single email
result = validate_email("user@gmail.com")
print(result["overall"])  # True
print(result["has_mx"])   # True

# Bulk
results = validate_bulk(["a@gmail.com", "b@fake.com", "bad"])
valid = [r for r in results if r["overall"]]
```

## Related

- [Email Extractor on Apify](https://apify.com/knotless_cadence/email-extractor-pro)
- [Email Validator on Apify](https://apify.com/knotless_cadence/email-validator)
- [awesome-no-auth-apis](https://github.com/spinov001-art/awesome-no-auth-apis)

## License

MIT
