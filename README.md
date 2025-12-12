Tic-Tac-Toe Multiplayer (Socket Client–Server)

A Python-based multiplayer Tic-Tac-Toe game using TCP sockets and multithreading.
Two players can connect to the server, list available opponents, start a match, and play in real time.

⸻

  Features
	•	Multiplayer tic-tac-toe over TCP.
	•	Server manages:
	•	Connected clients
	•	Available players
	•	Game creation
	•	Turn management
	•	Win/lose/draw logic
	•	Client receives real-time board updates.
	•	Text-based communication protocol:
	•	LIST, PLAY, MOVE, STATE, END, MESSAGE
	•	Supports multiple simultaneous games.

⸻

  Project Structure

  project/
│── server.py     # Multi-client game server
│── client.py     # Terminal-based game client
│── README.md


How the System Works

   Server

The server handles:
	•	New connections
	•	Player availability
	•	Game creation (matching two players)
	•	Validating moves
	•	Tracking board state
	•	Checking win/draw
	•	Sending real-time updates to both players

The server uses:
	•	socket for networking
	•	threading to allow multiple clients

Run server:
python3 server.py

Output example:
[SERVER] Listening on 127.0.0.1:65432


Client

The client:
	•	Connects to server
	•	Shows available commands
	•	Lets user start games & make moves
	•	Displays board, last move, current turn
	•	Prints win/lose/draw messages

Run client:
python3 client.py


Communication Protocol

 1- LIST

Request list of available players:
LIST

Server response:
AVAILABLE Alice Bob Charlie

2- PLAY 

Start a match with another player.
PLAY Bob


Server assigns:
	•	X to requester
	•	O to opponent

Server sends to both:
START X
STATE --------- 1 -1 -

4- MOVE <0–8>

Place your symbol at a board position:
MOVE 4

If valid → server updates both players:
STATE X---O---- 0 4 X




4- STATE message format 
STATE <board> <yourTurn> <lastMove> <symbol>

Example:
STATE XO---X--- 1 5 O

Meaning:
	•	Board: XO---X---
	•	Your turn: 1 → yes
	•	Last move: 5
	•	Symbol played: O



  5- END (game finished)

  Win:
  END win Alice XOXXOOXOX

  Loss:
  END lose Bob XOXXOOXOX

  Draw:
  END draw none XOXOXOXOX


  6- MESSAGE

Used for general notifications:
MESSAGE Opponent disconnected



Board Index Guide

0 | 1 | 2
3 | 4 | 5
6 | 7 | 8

Client sends moves using these positions.


How to Play (Step-By-Step)

1- Start server:
python3 server.py

2- Start two clients (two terminals):
python3 client.py
python3 client.py

3- Each player enters a name.

4- Player A runs:
LIST
PLAY Bob

5- Game begins — players use:
MOVE <0-8>

6- Continue until:
	•	Someone wins
	•	Board is full (draw)

⸻

 Example Gameplay

Player A:
LIST
PLAY Bob
MOVE 4

Player B:
MOVE 0




Requirements
	•	Python 3.7+
	•	No external libraries required
Only built-ins:
	•	socket
	•	threading

⸻

 Author

Developed by Ali Hayek, 2025.




