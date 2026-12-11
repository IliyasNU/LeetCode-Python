"""Example of Python socket programming (server). Ported from Server.java.

Run `python server.py` first, then `python client.py` in another terminal.
"""
import socket

HOST, PORT = "127.0.0.1", 8888


def main() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as ss:
        ss.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        ss.bind((HOST, PORT))
        ss.listen(1)
        print("Starting server....")
        conn, addr = ss.accept()
        print(f"Client {addr} connected to the server")
        with conn, conn.makefile("r", encoding="utf-8") as reader, conn.makefile("w", encoding="utf-8") as writer:
            for line in reader:  # read messages sent by the client, line by line
                mess = line.rstrip("\n")
                print("received:", mess)
                if mess == "exit":
                    print("Shutting down server")
                    break
                writer.write(mess + "\n")  # echo it back
                writer.flush()
            else:
                print("lost connection!!")


if __name__ == "__main__":
    main()
