from http.server import HTTPServer, BaseHTTPRequestHandler

# Step 1: Define a request handler
class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Send response status code (200 = OK)
        self.send_response(200)

        # Send headers
        self.send_header("Content-type", "text/html")
        self.end_headers()

        # Send the response body (must be in bytes!)
        self.wfile.write(b"<h1>Hello, World!</h1>")

# Step 2: Set up the server
server_address = ("", 8080)  # "" = all IPs, 8080 = port
httpd = HTTPServer(server_address, SimpleHandler)

print("✅ Server running at http://localhost:8080")
httpd.serve_forever()
