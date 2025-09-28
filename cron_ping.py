#!/usr/bin/env python3
"""
External cron ping script to keep Render app alive
Run this script every 10 minutes from an external server or service
"""

import requests
import sys
import time
from datetime import datetime

def ping_app(url):
    """Ping the Render app to keep it alive"""
    try:
        response = requests.get(f"{url}/health", timeout=30)
        if response.status_code == 200:
            print(f"[{datetime.now()}] SUCCESS: App is alive - {response.status_code}")
            return True
        else:
            print(f"[{datetime.now()}] WARNING: App responded with {response.status_code}")
            return False
    except Exception as e:
        print(f"[{datetime.now()}] ERROR: Failed to ping app - {e}")
        return False

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python cron_ping.py <your-render-app-url>")
        print("Example: python cron_ping.py https://your-app.onrender.com")
        sys.exit(1)
    
    app_url = sys.argv[1].rstrip('/')
    ping_app(app_url)

