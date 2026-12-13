"""Self-check for the fiction-mode signals: python3 test_english_style_scan.py"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from english_style_scan import audit  # noqa: E402

BODY = " ".join(["Mara carried the crate down to the boat and counted the nets twice."] * 20)
LESSON_END = BODY + "\n\nShe understood now that grief was only love with nowhere to go."
EPILOGUE_END = BODY + "\n\n## Epilogue\n\nYears later, the harbour was quiet."
SCENTED = "The smell of tar. The scent of salt. An odour of fish. A stench of rope. " * 3
DIALOGUE = '"Where were you?" he asked. "Out," she said, and shut the door.'


def warned(text: str, mode: str, needle: str) -> bool:
    return any(needle in w for w in audit(text, mode=mode)["warnings"])


assert warned(LESSON_END, "fiction", "realisation/lesson")
assert not warned(BODY, "fiction", "realisation/lesson")
assert not warned(LESSON_END, "email", "realisation/lesson")
assert warned(EPILOGUE_END, "fiction", "jumps forward or looks back")
assert not warned(BODY, "fiction", "jumps forward or looks back")
assert warned(SCENTED, "fiction", "Scent cues are dense")
assert audit("Her chest tightened. She swallowed hard.", "fiction")["pattern_counts"]["body-emotion shorthand"] == 2
assert 0.3 < audit(DIALOGUE, "fiction")["dialogue_share"] < 0.6
assert audit(BODY, "email")["dialogue_share"] is None
print("ok")
