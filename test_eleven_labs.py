# filename: test_elevenlabs_api.py

import os
import sys
import json
import requests

def test_elevenlabs_api(api_key: str) -> bool:
    """
    Tests whether the ElevenLabs API key works by calling the voices endpoint.
    Returns True if the key is valid and the request succeeds, False otherwise.
    """
    url = "https://api.elevenlabs.io/v1/voices"
    headers = {
        "Accept": "application/json",
        "xi-api-key": api_key.strip(),
    }

    try:
        resp = requests.get(url, headers=headers, timeout=10)
    except requests.RequestException as e:
        print(f"Network or request error: {e}")
        return False

    # 200 OK means the key is valid and the endpoint is reachable
    if resp.status_code == 200:
        try:
            data = resp.json()
            voice_count = len(data.get("voices", [])) if isinstance(data, dict) else "unknown"
            print("Success: ElevenLabs API reachable and key is valid.")
            print(f"HTTP {resp.status_code}. Voices returned: {voice_count}")
        except json.JSONDecodeError:
            print("Success: got 200, but response was not JSON. Still indicates the key works.")
        return True

    # Common failure statuses
    if resp.status_code == 401:
        print("Unauthorized: API key is invalid or missing.")
        print(resp.text)
    elif resp.status_code == 403:
        print("Forbidden: API key may lack permissions or is restricted.")
    elif resp.status_code == 429:
        print("Rate limit exceeded: Try again later.")
    else:
        print(f"Request failed. HTTP {resp.status_code}: {resp.text[:200]}")

    return False

def main():
    # Prefer environment variable to avoid hardcoding secrets
    api_key = os.environ.get("ELEVEN_API_KEY")

    if not api_key:
        if len(sys.argv) >= 2:
            api_key = sys.argv[1]
        else:
            print("Usage:")
            print("  Set env var ELEVEN_API_KEY and run:")
            print("    ELEVEN_API_KEY=your_key python test_elevenlabs_api.py")
            print("  Or pass the key as an argument:")
            print("    python test_elevenlabs_api.py your_key")
            sys.exit(1)

    ok = test_elevenlabs_api(api_key)
    sys.exit(0 if ok else 2)

if __name__ == "__main__":
    main()
