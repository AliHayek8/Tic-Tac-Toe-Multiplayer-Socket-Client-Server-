#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Aug 20 18:39:13 2025

@author: alihayek
"""
import socket
import threading

HOST = "127.0.0.1"
PORT = 65432

clients = {}
available = set()
games = []

# ----------------------- Game Class -----------------------
class Game:
    def __init__(self, player1, player2):
        self.board = ["-"] * 9
        self.players = [player1, player2]
        self.turn = player1
        self.over = False

    def other_player(self, player):
        return self.players[1] if self.players[0] == player else self.players[0]


# ----------------------- Client Handler -----------------------
class ClientThread(threading.Thread):
    def __init__(self, conn, addr):
        super().__init__()
        self.conn = conn
        self.addr = addr
        self.name = None
        self.symbol = None
        self.game = None

    def run(self):
        try:
            self.conn.sendall(b"Welcome! Enter your name: ")
            self.name = self.conn.recv(1024).decode().strip()
            clients[self.name] = self
            available.add(self.name)
            print(f"[SERVER] {self.name} connected")

            while True:
                data = self.conn.recv(1024)
                if not data:
                    break
                self.handle_command(data.decode().strip())
        except:
            pass
        finally:
            self.cleanup()

    def send(self, msg):
        try:
            self.conn.sendall((msg + "\n").encode())
        except:
            pass

    def handle_command(self, msg):
        if msg.upper() == "LIST":
            self.send("AVAILABLE " + " ".join(available - {self.name}))
        elif msg.startswith("PLAY"):
            _, opponent_name = msg.split(maxsplit=1)
            self.start_game(opponent_name)
        elif msg.startswith("MOVE"):
            if self.game:
                _, pos = msg.split(maxsplit=1)
                handle_move(self.game, self, pos)
            else:
                self.send("MESSAGE You are not in a game")
        else:
            self.send("MESSAGE Unknown command")

    def start_game(self, opponent_name):
        if opponent_name not in available:
            self.send("MESSAGE Opponent not available")
            return

        opponent = clients[opponent_name]
        game = Game(self, opponent)
        self.game = game
        opponent.game = game
        games.append(game)

        available.discard(self.name)
        available.discard(opponent_name)

        self.symbol = "X"
        opponent.symbol = "O"

        self.send("START X")
        opponent.send("START O")

        self.send("STATE " + "".join(game.board) + " 1 -1 -")
        opponent.send("STATE " + "".join(game.board) + " 0 -1 -")

    def cleanup(self):
        if self.name in clients:
            del clients[self.name]
        if self.name in available:
            available.discard(self.name)
        if self.game:
            opp = self.game.other_player(self)
            opp.send("MESSAGE Opponent disconnected")
            opp.game = None
            available.add(opp.name)
        self.conn.close()
        print(f"[SERVER] {self.name} disconnected")


# ----------------------- Game Logic -----------------------
def handle_move(game, player, pos):
    if game.turn != player:
        player.send("MESSAGE Not your turn")
        return

    try:
        pos = int(pos)
    except:
        player.send("MESSAGE Invalid position")
        return

    if pos < 0 or pos > 8 or game.board[pos] != "-":
        player.send("MESSAGE Invalid move")
        return

    # ضع الرمز
    game.board[pos] = player.symbol

    # تحقق من الفوز
    winner = check_winner(game.board)
    if winner:
        game.over = True
        for p in game.players:
            if p.symbol == winner:
                p.send(f"END win {p.name} {''.join(game.board)}")
            else:
                p.send(f"END lose {p.name} {''.join(game.board)}")
            p.game = None
            available.add(p.name)
        return

    # تحقق من التعادل
    if "-" not in game.board:
        game.over = True
        for p in game.players:
            p.send(f"END draw none {''.join(game.board)}")
            p.game = None
            available.add(p.name)
        return

    # ✅ بدّل الدور أولاً
    game.turn = game.other_player(player)

    # ✅ الآن أرسل STATE بالقيمة الصحيحة
    for p in game.players:
        your_turn = "1" if p == game.turn else "0"
        p.send(f"STATE {''.join(game.board)} {your_turn} {pos} {player.symbol}")


def check_winner(board):
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # cols
        (0, 4, 8), (2, 4, 6)              # diagonals
    ]
    for a, b, c in wins:
        if board[a] != "-" and board[a] == board[b] == board[c]:
            return board[a]
    return None


# ----------------------- Main -----------------------
def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"[SERVER] Listening on {HOST}:{PORT}")
        while True:
            conn, addr = s.accept()
            thread = ClientThread(conn, addr)
            thread.start()


if __name__ == "__main__":
    main()
