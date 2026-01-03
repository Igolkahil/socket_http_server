import socket
import json

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 9000))
server.listen(5)

print("server started on localhost:9000")

while True:
    client, addr = server.accept()
    request = client.recv(4096).decode()

    if not request:
        client.close()
        continue

    header, body = request.split("\r\n\r\n", 1)

    if header.startswith("GET"):
        body_resp = "ok"
        response = (
            "HTTP/1.1 200 OK\r\n"
            "Content-Type: text/plain\r\n"
            f"Content-Length: {len(body_resp)}\r\n"
            "\r\n"
            f"{body_resp}"
        )

    elif header.startswith("POST"):
        try:
            data = json.loads(body)
            a, b = data

            if b == 0:
                body_resp = json.dumps({
                    "error": "Internal server error: division by zero"
                })
                response = (
                    "HTTP/1.1 500 Internal Server Error\r\n"
                    "Content-Type: application/json\r\n"
                    f"Content-Length: {len(body_resp)}\r\n"
                    "\r\n"
                    f"{body_resp}"
                )
            else:
                result = a / b
                body_resp = json.dumps({"result": result})
                response = (
                    "HTTP/1.1 200 OK\r\n"
                    "Content-Type: application/json\r\n"
                    f"Content-Length: {len(body_resp)}\r\n"
                    "\r\n"
                    f"{body_resp}"
                )

        except:
            body_resp = json.dumps({
                "error": "Invalid JSON format"
            })
            response = (
                "HTTP/1.1 400 Bad Request\r\n"
                "Content-Type: application/json\r\n"
                f"Content-Length: {len(body_resp)}\r\n"
                "\r\n"
                f"{body_resp}"
            )

    client.send(response.encode())
    client.close()
