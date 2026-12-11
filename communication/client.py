"""Example of Python socket programming (client). Ported from Client.java."""
import socket

HOST, PORT = "127.0.0.1", 8888


def main() -> None:
    with socket.create_connection((HOST, PORT)) as s, \
            s.makefile("r", encoding="utf-8") as reader, \
            s.makefile("w", encoding="utf-8") as writer:
        print("start client completed.")
        while True:
            cmd = input()
            writer.write(cmd + "\n")  # never miss the "\n" as a sign of end of line
            writer.flush()
            if cmd == "exit":
                print("shutting down the client and server")
                break
            # read the message returned by the server
            print("Server:", reader.readline().rstrip("\n"))


if __name__ == "__main__":
    main()
