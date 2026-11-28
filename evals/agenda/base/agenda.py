import sys

from order import order_sessions


def export(entries):
    sessions = (entry.split(":", 1) for entry in entries)
    for session_id, title in order_sessions(sessions):
        print(f"{session_id}:{title}")


if __name__ == "__main__":
    export(sys.argv[1:])
