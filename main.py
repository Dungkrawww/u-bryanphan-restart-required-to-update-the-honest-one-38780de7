# u-bryanphan-restart-required-to-update-the-honest-one-38780de7:
# one fixed one-liner: the brutally honest "Restart Required to Install Updates" popup.
import os

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
LINE = "Restart required: I waited until your cursor hovered over Save \u2014 the 40-minute job form unsaved, 60 seconds left \u2014 to move the Settings icon 2 pixels left. [Restart now] [Remind me later (it lies)]"

os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
