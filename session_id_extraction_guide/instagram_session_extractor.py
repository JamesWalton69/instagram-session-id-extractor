#!/usr/bin/env python3
"""
Instagram Session ID Extractor Tool

This script helps extract, save, and use Instagram session IDs from browser cookies,
particularly for non-rooted Android devices and remote browsers.
"""

import argparse
import json
import os
import sys
from urllib.parse import urlparse

def extract_session_id_from_cookie_string(cookie_string):
    """Extract session ID from a cookie string."""
    # Look for sessionid= in the cookie string
    if 'sessionid=' in cookie_string:
        parts = cookie_string.split('sessionid=')
        if len(parts) > 1:
            session_id = parts[1].split(';')[0].strip()
            return session_id
    return None

def extract_session_id_from_file(file_path):
    """Extract session ID from a saved file."""
    try:
        with open(file_path, 'r') as f:
            content = f.read().strip()
            return extract_session_id_from_cookie_string(content)
    except Exception as e:
        print(f"Error reading file {file_path}: {e}")
        return None

def save_session_id(session_id, output_file):
    """Save session ID to a file."""
    try:
        with open(output_file, 'w') as f:
            f.write(f"sessionid={session_id}\n")
        print(f"Session ID saved to {output_file}")
        return True
    except Exception as e:
        print(f"Error saving session ID to {output_file}: {e}")
        return False

def create_auth_headers(session_id):
    """Create authentication headers using the session ID."""
    headers = {
        "Cookie": f"sessionid={session_id}",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    return headers

def main():
    parser = argparse.ArgumentParser(description='Extract and manage Instagram session IDs')
    parser.add_argument('--extract', action='store_true', help='Extract session ID from cookie string')
    parser.add_argument('--file', type=str, help='File path to save/load session ID')
    parser.add_argument('--cookie-string', type=str, help='Cookie string containing session ID')
    parser.add_argument('--use', type=str, help='Use existing session ID for authentication')
    parser.add_argument('--validate-only', action='store_true', help='Only validate the session ID')
    
    args = parser.parse_args()
    
    if args.extract and args.cookie_string:
        print("Extracting session ID...")
        session_id = extract_session_id_from_cookie_string(args.cookie_string)
        if session_id:
            print(f"Found session ID: {session_id}")
            if args.file:
                save_session_id(session_id, args.file)
                print("Session ID saved successfully")
            else:
                print("To save this session ID, provide a --file argument")
        else:
            print("Could not extract session ID from cookie string")
            sys.exit(1)
            
    elif args.use and args.file:
        # Load the session ID from file and create auth headers
        session_id = extract_session_id_from_file(args.file)
        if session_id:
            print(f"Using session ID: {session_id}")
            headers = create_auth_headers(session_id)
            print("Authentication headers created:")
            for key, value in headers.items():
                print(f"  {key}: {value}")
        else:
            print("Could not load session ID from file")
            sys.exit(1)
    elif args.file:
        # Just validate the session ID in file
        session_id = extract_session_id_from_file(args.file)
        if session_id:
            print(f"Valid session ID found: {session_id}")
            print("Session ID appears to be valid")
        else:
            print("Failed to validate session ID")
    elif args.validate_only and args.file:
        # Just validate the session ID in file
        session_id = extract_session_id_from_file(args.file)
        if session_id:
            print(f"Valid session ID found: {session_id}")
            print("Session ID appears to be valid")
        else:
            print("Failed to validate session ID")
    else:
        parser.print_help()

if __name__ == "__main__":
    main()