import socketserver
import logging

MAX_LOGS = 1000
logs = []

class UDPHandler(socketserver.BaseRequestHandler):
    def handle(self):
        data = self.request[0].strip().decode('utf-8')
        if len(logs) >= MAX_LOGS:
            logs.pop(0)
        logs.append(data)
        logging.info(f"Log received: {data}")

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    HOST, PORT = "localhost", 9999
    with socketserver.UDPServer((HOST, PORT), UDPHandler) as server:
        print(f"UDP Log Server running on port 9999")
        server.serve_forever()
