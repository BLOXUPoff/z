#!/usr/bin/env python3
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import urllib.request
from urllib.error import URLError

class IPHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/get-ip':
            try:
                response = urllib.request.urlopen('https://ipinfo.io/json/', timeout=5)
                data = json.loads(response.read().decode())
                
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(json.dumps(data).encode())
            except Exception as e:
                self.send_response(500)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                error_payload = {
                    'error': 'Unable to retrieve information',
                    'details': str(e)
                }
                self.wfile.write(json.dumps(error_payload).encode())
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        pass

if __name__ == '__main__':
    server = HTTPServer(('localhost', 8001), IPHandler)
    print('API server running on http://localhost:8001')
    server.serve_forever()
