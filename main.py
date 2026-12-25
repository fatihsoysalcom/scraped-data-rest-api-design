from http.server import HTTPServer, BaseHTTPRequestHandler
import json

# Simulated scraped raw data store
SCRAPED_DATABASE = [
    {"id": 1, "title": "Python Web Scraping Guide", "price": "$29.99", "source": "example.com"},
    {"id": 2, "title": "Advanced REST API Design", "price": "$49.99", "source": "example.com"}
]

class ScrapedDataAPIHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Endpoint: /api/products
        if self.path == "/api/products":
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()
            
            # Transform raw scraped data into structured, clean JSON response
            structured_data = []
            for item in SCRAPED_DATABASE:
                structured_data.append({
                    "id": item["id"],
                    "name": item["title"],
                    "price_usd": float(item["price"].replace("$", "")),
                    "origin": item["source"]
                })
                
            response = {
                "status": "success",
                "count": len(structured_data),
                "data": structured_data
            }
            self.wfile.write(json.dumps(response, indent=2).encode("utf-8"))
        else:
            self.send_response(404)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            error_response = {"status": "error", "message": "Endpoint not found"}
            self.wfile.write(json.dumps(error_response).encode("utf-8"))

def run(server_class=HTTPServer, handler_class=ScrapedDataAPIHandler, port=8000):
    server_address = ('', port)
    httpd = server_class(server_address, handler_class)
    print(f"REST API running on port {port}...")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    httpd.server_close()

if __name__ == '__main__':
    run()