import socket, select, struct, random

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 10000))
server.listen(5)
server.setblocking(False)
print("[SERVER] Lottery Server running on port 10000")

inputs = [server]
clients = {}

while True:
    readable, _, _ = select.select(inputs, [], [])
    for s in readable:
        if s is server:
            conn, addr = server.accept()
            conn.setblocking(False)
            inputs.append(conn)
            clients[conn] = addr
            print(f"[SERVER] Client connected: {addr}")
        else:
            data = s.recv(4096)
            if not data:
                print(f"[SERVER] Client disconnected: {clients[s]}")
                inputs.remove(s)
                del clients[s]
                s.close()
                continue

            nums = struct.unpack('>6i', data)
            picks = list(nums[:5])
            bet = nums[5]
            print(f"[SERVER] Received numbers {picks} with bet {bet}")

            draw = random.sample(range(1, 21), 5)
            hits = sum(1 for n in picks if n in draw)
            win = hits * bet

            print(f"[SERVER] Drawn: {draw}, Hits: {hits}, Win: {win}")

            response = struct.pack('>6i', *(draw + [win]))
            s.sendall(response)