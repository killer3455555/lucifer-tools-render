import requests
import time
import threading
import os
from datetime import datetime

class KeepAlive:
    def __init__(self, url=None, interval=300):  # 5 minutes interval
        self.url = url or os.environ.get('RENDER_EXTERNAL_URL', 'http://localhost:8000')
        self.interval = interval
        self.running = False
        self.thread = None
        
    def ping_self(self):
        """Ping the application to keep it alive"""
        try:
            response = requests.get(f"{self.url}/health", timeout=30)
            print(f"[{datetime.now()}] Keep-alive ping: {response.status_code}")
            return True
        except Exception as e:
            print(f"[{datetime.now()}] Keep-alive ping failed: {e}")
            return False
    
    def start(self):
        """Start the keep-alive service"""
        if self.running:
            return
            
        self.running = True
        self.thread = threading.Thread(target=self._run, daemon=True)
        self.thread.start()
        print(f"[{datetime.now()}] Keep-alive service started")
    
    def stop(self):
        """Stop the keep-alive service"""
        self.running = False
        if self.thread:
            self.thread.join()
        print(f"[{datetime.now()}] Keep-alive service stopped")
    
    def _run(self):
        """Main keep-alive loop"""
        while self.running:
            self.ping_self()
            time.sleep(self.interval)

# Global keep-alive instance
keep_alive = KeepAlive()

