#!/usr/bin/env python3
"""
Simple POC to test Nansen API key validation
"""

import os
import requests
from typing import Dict, Tuple


def test_nansen_api_key(api_key: str) -> Tuple[bool, str]:
    """
    Test if the Nansen API key is valid by making a simple API call.
    
    Args:
        api_key: The Nansen API key to test
        
    Returns:
        Tuple of (is_valid, message)
    """
    # Nansen API base URL
    base_url = "https://api.nansen.ai"
    
    # Using a simple endpoint to verify the API key
    # The /v1/entities endpoint is commonly used for validation
    endpoint = f"{base_url}/v1/entities"
    
    headers = {
        "X-API-KEY": api_key,
        "Accept": "application/json"
    }
    
    try:
        print(f"Testing API key: {api_key[:8]}..." if len(api_key) > 8 else "Testing API key...")
        print(f"Making request to: {endpoint}")
        
        response = requests.get(endpoint, headers=headers, timeout=10)
        
        print(f"Response status code: {response.status_code}")
        
        if response.status_code == 200:
            return True, "✓ API key is valid! Successfully authenticated with Nansen API."
        elif response.status_code == 401:
            return False, "✗ API key is invalid or unauthorized."
        elif response.status_code == 403:
            return False, "✗ API key does not have permission to access this endpoint."
        elif response.status_code == 429:
            return False, "✗ Rate limit exceeded. API key may be valid but too many requests."
        else:
            return False, f"✗ Unexpected response: {response.status_code} - {response.text}"
            
    except requests.exceptions.Timeout:
        return False, "✗ Request timed out. Please check your internet connection."
    except requests.exceptions.ConnectionError:
        return False, "✗ Connection error. Please check your internet connection."
    except Exception as e:
        return False, f"✗ Error occurred: {str(e)}"


def main():
    """Main function to run the API key test"""
    print("=" * 60)
    print("Nansen API Key Validation POC")
    print("=" * 60)
    print()
    
    # Try to get API key from environment variable first
    api_key = os.getenv("NANSEN_API_KEY")
    
    if not api_key:
        print("No API key found in NANSEN_API_KEY environment variable.")
        api_key = input("Please enter your Nansen API key: ").strip()
    
    if not api_key:
        print("✗ No API key provided. Exiting.")
        return
    
    print()
    is_valid, message = test_nansen_api_key(api_key)
    
    print()
    print("=" * 60)
    print("RESULT:")
    print(message)
    print("=" * 60)
    
    return 0 if is_valid else 1


if __name__ == "__main__":
    exit(main())
