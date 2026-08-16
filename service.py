from http.server import BaseHTTPRequestHandler, HTTPServer
import json
class Handler(BaseHTTPRequestHandler):
 def do_GET(self):
  data=json.dumps({"project":'gcp-batch-planner',"status":"healthy","workflow":'create a constrained plan from user goals and available resources for cloud batch report transformation.'}).encode(); self.send_response(200); self.send_header("Content-Type","application/json"); self.end_headers(); self.wfile.write(data)
HTTPServer(("0.0.0.0",8080),Handler).serve_forever()
