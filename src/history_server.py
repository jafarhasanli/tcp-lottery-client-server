import socket, json

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 10001))
server.listen(5)
print("[HISTORY] History server running on port 10001...")

while True:
    conn, addr = server.accept()
    print(f"[HISTORY] Connected from {addr}")
    data = conn.recv(4096)
    if not data:
        conn.close()
        continue

    record = json.loads(data.decode())
    with open("history.json", "a") as f:
        json.dump(record, f)
        f.write("\n")

    print("[HISTORY] Logged:", record)
    conn.close()