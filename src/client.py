import socket, struct, sys, json

if len(sys.argv) != 7:
    print("Give commandline parameters")
    sys.exit(1)

numbers = list(map(int, sys.argv[1:6]))
bet = int(sys.argv[6])

packet = struct.pack('>6i', *(numbers + [bet]))

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect(("localhost", 10000))
    s.sendall(packet)
    data = s.recv(4096)

result = struct.unpack('>6i', data)
drawn = list(result[:5])
win = result[5]

print(f"[CLIENT] Drawn numbers: {drawn}")
print(f"[CLIENT] You won: {win}")

entry = {
    "client_numbers": numbers,
    "drawn_numbers": drawn,
    "bet": bet,
    "win": win
}

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as h:
    h.connect(("localhost", 10001))
    msg = json.dumps(entry).encode()
    h.sendall(msg)
print("[CLIENT] Logged to history server.")