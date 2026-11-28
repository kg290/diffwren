def order_sessions(sessions):
    return sorted(sessions, key=lambda session: session[1].casefold())
