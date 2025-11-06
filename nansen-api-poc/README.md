# Nansen API POC - API Key Validation

This is a simple proof of concept (POC) to test the Nansen API key validation.

## Overview

The POC provides a simple Python script that validates your Nansen API key by making a test request to the Nansen API.

## Prerequisites

- Python 3.7 or higher
- pip (Python package installer)
- A valid Nansen API key (get one from [Nansen.ai](https://nansen.ai))

## Setup

1. Install the required dependencies:

```bash
pip install -r requirements.txt
```

2. Set your Nansen API key as an environment variable (recommended):

```bash
export NANSEN_API_KEY="your-api-key-here"
```

Alternatively, you can enter the API key when prompted by the script.

## Usage

Run the API key validation script:

```bash
python test_api_key.py
```

Or make it executable and run directly:

```bash
chmod +x test_api_key.py
./test_api_key.py
```

## What It Does

The script:
1. Retrieves your API key from the `NANSEN_API_KEY` environment variable or prompts you to enter it
2. Makes a test request to the Nansen API
3. Validates the response and provides feedback on whether the API key is valid

## Expected Responses

- **200 OK**: ✓ API key is valid and working
- **401 Unauthorized**: ✗ API key is invalid
- **403 Forbidden**: ✗ API key lacks required permissions
- **429 Too Many Requests**: ✗ Rate limit exceeded

## Example Output

```
============================================================
Nansen API Key Validation POC
============================================================

Testing API key: 12345678...
Making request to: https://api.nansen.ai/v1/entities
Response status code: 200

============================================================
RESULT:
✓ API key is valid! Successfully authenticated with Nansen API.
============================================================
```

## Next Steps

Once the API key is validated, you can:
- Explore other Nansen API endpoints
- Build more complex data retrieval functionality
- Integrate with data analysis workflows

## Notes

- Keep your API key secure and never commit it to version control
- Use environment variables or secure secret management solutions
- Check the [Nansen API Documentation](https://docs.nansen.ai) for available endpoints and rate limits
