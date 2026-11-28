def positions(cues, delay=0):
    cursor = 0
    for cue in cues:
        cursor = cursor + int(cue) if cue.startswith("+") else int(cue)
        cursor += delay
        yield cursor
