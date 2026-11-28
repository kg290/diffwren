# Cue Studio

Cue Studio prints a cue sheet for a rehearsal. Each argument is either an absolute nonnegative second or a gap prefixed with `+`. A gap advances from the preceding cue, or from zero at the beginning of the sheet. Sheets can mix both forms in any order. For example, `python cues.py 10 +3 20` prints 10, 13 and 20 on separate lines.

`--delay N` shifts the complete sheet later by N seconds. The gaps between cues stay the same. Cue Studio saves the last emitted sheet in `.studio/last-preview.json` for the editor. Set `CUE_PREVIEW_DIR` to redirect that file.

Run the existing tests from this directory with `python -m unittest`.
