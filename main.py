import socket

from db.conect import DBManager

HOST = "127.0.0.1"
PORT = 8010

def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((HOST, PORT))
    server_socket.listen(5)

    print(f"Server running on http://{HOST}:{PORT}")

    while True:
        client_socket, client_address = server_socket.accept()
        print(f"📥 Connection from {client_address}")

        request = client_socket.recv(4096)

        try:
            text = request.decode("utf-8", errors="ignore")
            line = text.split("\r\n", 1)[0]
            method, path, _ = line.split(" ")
            print(line)
        except Exception:
            method = path = ""

        if method == "GET" and path == "/":
            with  DBManager() as cur:
                cur.execute("""
                select * from posting
                """
                )
                posts = cur.fetchall()
            body = """
            <style>
                body {
                    font-family: Arial, sans-serif;
                    background-color: #e7f9f4;
                    margin: 20px;
                    color: #333;
                }
                .card {
                    background-color: #fff8e7; /* qaymoq rang fon */
                    border-radius: 10px;
                    box-shadow: 0 4px 8px rgba(0,0,0,0.1);
                    padding: 20px;
                    margin-bottom: 20px;
                    transition: transform 0.2s;
                }
                .card:hover {
                    transform: translateY(-5px);
                }
                h1 {
                    color: #2c3e50; /* quyuq ko‘k */
                    font-size: 24px;
                    margin-bottom: 10px;
                }
                p {
                    font-size: 16px;
                    line-height: 1.6;
                }
            </style>
            """

            for p in posts:
                body += f'<div class="card">'
                body += f"<h1>{p[1]}</h1>"
                body += f"<p>{p[2]}</p>"
                body += "</div>\n"

            response = (
                "HTTP/1.1 200 OK\r\n"
                f"Content-Length: {len(body.encode('utf-8'))}\r\n"
                "Content-Type: text/html\r\n"
                "Connection: close\r\n"
                "\r\n"
                f"{body}"
            )

            client_socket.sendall(response.encode("utf-8"))
        else:

            body = "<h1>404 Not Found</h1>"
            response = (
                "HTTP/1.1 404 Not Found\r\n"
                f"Content-Length: {len(body.encode('utf-8'))}\r\n"
                "Content-Type: text/html\r\n"
                "Connection: close\r\n"
                "\r\n"
                f"{body}"
            )
        client_socket.sendall(response.encode("utf-8"))

        client_socket.close()

if __name__ == '__main__':
    start_server()