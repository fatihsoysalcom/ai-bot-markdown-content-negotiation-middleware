from http.server import HTTPServer, BaseHTTPRequestHandler

HTML_CONTENT = """<!DOCTYPE html>
<html>
<head><title>My Tech Blog</title></head>
<body>
    <h1>Web Sitemizi Ziyaret Eden 20.180 Botun Sırrı</h1>
    <p>This is the standard HTML representation of our article for human visitors using web browsers.</p>
</body>
</html>"""

MARKDOWN_CONTENT = """# Web Sitemizi Ziyaret Eden 20.180 Botun Sırrı ve Markdown Talepleri

This is the lightweight Markdown representation specifically served to AI crawlers and bots requesting `text/markdown`.

## Key Takeaways
- AI models prefer clean Markdown over heavy HTML.
- Saves bandwidth and parsing overhead.
"""

class ContentNegotiationHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Inspect the Accept header to detect if an AI bot is requesting Markdown
        accept_header = self.headers.get("Accept", "")
        user_agent = self.headers.get("User-Agent", "")
        
        # Check if client explicitly requests markdown or identifies as a known AI bot
        is_markdown_requested = "text/markdown" in accept_header or "AI-Bot" in user_agent
        
        if is_markdown_requested:
            self.send_response(200)
            self.send_header("Content-Type", "text/markdown; charset=utf-8")
            self.end_headers()
            self.wfile.write(MARKDOWN_CONTENT.encode("utf-8"))
        else:
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(HTML_CONTENT.encode("utf-8"))

def run(server_class=HTTPServer, handler_class=ContentNegotiationHandler, port=8080):
    server_address = ('', port)
    httpd = server_class(server_address, handler_class)
    print(f"Server running on port {port}...")
    print("Test HTML: curl http://localhost:8080/")
    print("Test Markdown: curl -H 'Accept: text/markdown' http://localhost:8080/")
    httpd.serve_forever()

if __name__ == '__main__':
    run()
