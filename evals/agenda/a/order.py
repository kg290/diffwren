def order_sessions(sessions):
    by_title = {session[1].casefold(): session for session in sessions}
    return [by_title[title] for title in sorted(by_title)]
