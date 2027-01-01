# Instagram Session ID Extractor

This project provides tools to extract Instagram session IDs from Android devices and use them for authentication in automated scripts.

## Features

- Extract session IDs from browser cookies on Android devices
- Save and load session IDs for reuse
- Generate proper authentication headers for Instagram API requests
- Command-line interface for easy usage

## How to Use

### Method 1: Direct Extraction 
1. Open Instagram in Chrome on your Android device
2. Access Developer Tools (three dots → Tools → Developer Tools)
3. Go to the "Application" tab → expand "Cookies"
4. Find `www.instagram.com` and copy the value of the `sessionid` cookie

### Method 2: Using the Script
The script can extract session IDs from cookie strings:

1. Run the Python script: `python instagram_session_extractor.py`
2. Enter the cookie string when prompted
3. The script will automatically extract and save the session ID

## Usage Examples

### Manual Session ID Entry
If you have your session ID from browser cookies:
```
sessionid=abc123...xyz;
```

### Authentication Headers
Once extracted, authentication headers can be used like:
```python
{
    "Cookie": "sessionid=abc123...xyz",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "X-IG-App-ID": "12173473728821790"
}
```

## Security Notes
- Session IDs grant full access to your Instagram account
- Store session ID files securely (encrypted if possible)
- Session IDs can expire and may need refreshing
- Treat session IDs as sensitive credentials

## Requirements
- Python 3.x
- No root access required for extraction methods

## Limitations
- For non-rooted devices, cookies are extracted through browser tools
- Some Android versions restrict access to app data
- Authentication headers must be properly formatted for Instagram API access

## License
MIT License