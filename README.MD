# Lottery Client–Server System

This project implements a **TCP-based lottery system** using Python sockets.

The system consists of three components:

1. **Lottery Server**
2. **Lottery Client**
3. **History Server**

The client sends chosen lottery numbers and a bet to the lottery server.  
The server generates random numbers and calculates the winnings.  
After receiving the result, the client sends the game result to the history server, which stores it in a JSON file.

---

# System Architecture

```
Client
   │
   │ TCP
   ▼
Lottery Server (port 10000)
   │
   │ JSON log
   ▼
History Server (port 10001)
```


The system consists of three independent components:

Client → Lottery Server → History Server

1. The client sends chosen lottery numbers and bet amount to the lottery server.
2. The server generates random numbers and calculates the winnings.
3. The client receives the result.
4. The result is sent to the history server.
5. The history server logs the game record in JSON format.

---

# Features

- TCP client-server communication
- Binary protocol using Python `struct`
- Multiple simultaneous client handling using `select`
- Command line arguments for client input
- JSON-based game history logging

---

# Components

## 1. Lottery Server

The lottery server:

- waits for client connections
- receives 5 numbers and a bet
- generates 5 random numbers between **1 and 20**
- calculates winnings

### Winnings rule

| Hits | Reward |
|----|----|
| 1 hit | 1× bet |
| 2 hits | 2× bet |
| 3 hits | 3× bet |
| 4 hits | 4× bet |
| 5 hits | 5× bet |

---

## 2. Lottery Client

The client:

- reads **5 numbers + bet** from command line
- sends them to the server using `struct`
- receives drawn numbers and winnings
- prints the result
- sends the result to the history server

Example run:

```
python client.py 3 8 12 15 20 10
```

Meaning:

```
chosen numbers: 3 8 12 15 20
bet: 10
```

---

## 3. History Server

The history server:

- receives JSON records from the client
- appends them to `history.json`
- logs game history

Example entry:

```
{
  "client_numbers": [3,8,12,15,20],
  "drawn_numbers": [1,8,12,17,19],
  "bet": 10,
  "win": 20
}
```

---

# Message Protocol

The communication between client and server uses a **binary message format**:

```
struct format: >6i
```

Meaning:

```
5 integers → chosen numbers
1 integer → bet amount
```

Example packet:

```
3 8 12 15 20 10
```
# Message Flow

1. Client connects to Lottery Server (TCP port 10000)
2. Client sends 6 integers using struct (>6i)
3. Server generates lottery result
4. Server returns drawn numbers and winnings
5. Client sends result to History Server (TCP port 10001)
6. History Server stores result in history.json

---

# Running the System

Start the servers first.

## 1. Start the lottery server

```
python server.py
```

Output:

```
[SERVER] Lottery Server running on port 10000
```

---

## 2. Start the history server

```
python history_server.py
```

Output:

```
[HISTORY] History server running on port 10001...
```

---

## 3. Run the client

```
python client.py 3 8 12 15 20 10
```

Example output:

```
[CLIENT] Drawn numbers: [2, 9, 4, 12, 6]
[CLIENT] You won: 10
[CLIENT] Logged to history server.
```

---

# Example History Log

File: `history.json`

```
{"client_numbers": [3, 8, 12, 15, 20], "drawn_numbers": [2, 9, 4, 12, 6], "bet": 10, "win": 10}
{"client_numbers": [3, 8, 12, 15, 20], "drawn_numbers": [3, 13, 17, 6, 15], "bet": 10, "win": 20}
```

---

# Technologies Used

- Python 3
- TCP sockets
- `select` for multiple clients
- `struct` for binary message protocol
- JSON logging

---

# Learning Objectives

This project demonstrates:

- TCP socket communication
- concurrent server handling using `select`
- binary protocol design using `struct`
- command line argument parsing
- simple distributed logging service

---

# Possible Improvements

- input validation for numbers (1–20 range)
- prevent duplicate numbers
- add UDP version
- support configurable ports
- add logging timestamps
- convert history server to persistent database
- add encryption (TLS)

---

# License

MIT License

## Author

**Hasanli Jafar**
Computer Science Student
Eötvös Loránd University (ELTE)