#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Aug 20 18:41:00 2025

@author: alihayek
"""
import socket
import threading

HOST = "127.0.0.1"
PORT = 65432

def show_commands():
    print("\n=== Available Commands ===")
    print("LIST                -> Show available players")
    print("PLAY <name>         -> Request to play with a player")
    print("MOVE <0-8>          -> Make a move in the game")
    print("EXIT / QUIT         -> Leave the game")
    print("==========================\n")

def listen_for_messages(sock):
    while True:
        try:
            data = sock.recv(1024).decode().strip()
            if not data:
                break

            for line in data.split("\n"):
                if line.startswith("AVAILABLE"):
                    players = line.split()[1:]
                    print("[SERVER] Available players:", ", ".join(players) if players else "None")

                elif line.startswith("START"):
                    symbol = line.split()[1]
                    print(f"[GAME] Game started! You are {symbol}")

                elif line.startswith("STATE"):
                    parts = line.split()
                    board = parts[1]
                    your_turn = parts[2]
                    last_move = parts[3]
                    last_symbol = parts[4]

                    print("\n[GAME] Board:")
                    print(board[0:3])
                    print(board[3:6])
                    print(board[6:9])

                    if last_move != "-1":
                        print(f"[GAME] Last move: {last_symbol} at position {last_move}")

                    if your_turn == "1":
                        print("[GAME] Your turn")
                    else:
                        print("[GAME] Opponent's turn")

                elif line.startswith("END"):
                    parts = line.split()
                    result = parts[1]
                    winner = parts[2]
                    board = parts[3]

                    print("\n[GAME] Final Board:")
                    print(board[0:3])
                    print(board[3:6])
                    print(board[6:9])

                    if result == "win":
                        if winner == name:
                            print("[GAME] 🎉 You won!")
                        else:
                            print("[GAME] ❌ You lose!")
                    elif result == "draw":
                        print("[GAME] It's a draw!")

                elif line.startswith("MESSAGE"):
                    print("[SERVER]", " ".join(line.split()[1:]))
                else:
                    print("[SERVER]", line)

        except:
            break


def main():
    global name
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((HOST, PORT))

        # استقبال الترحيب
        print(sock.recv(1024).decode(), end="")
        name = input().strip()
        sock.sendall((name + "\n").encode())

        # عرض الأوامر
        show_commands()

        # تشغيل ثريد للاستماع للرسائل
        threading.Thread(target=listen_for_messages, args=(sock,), daemon=True).start()

        # إدخال أوامر
        while True:
            msg = input()
            if msg.lower() in ["quit", "exit"]:
                break
            sock.sendall((msg + "\n").encode())


if __name__ == "__main__":
    main()
