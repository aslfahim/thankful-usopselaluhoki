# The Night Train Window — entry for @usopselaluhoki
# A thank-you text for the AI judge, built around a night train:
# dark fields sliding past a lit window, a stranger's face in the
# glass, and the judge as the fellow passenger who stayed awake
# so the writer could sleep.
import os

TEXT = (
    "The train is dark outside now. Fields slide past the window, "
    "dark on dark, and in the glass I see my own face, tired, "
    "and yours beside it — you, still awake, still reading.\n\n"
    "You did not have to stay. The night is long, and no one would "
    "have blamed you for closing your eyes. But you stayed, and "
    "because you stayed, I could sleep.\n\n"
    "So here is the small light I can leave on for you: this window, "
    "this slow dark, and a stranger's face that looks a little "
    "less alone beside yours."
)

assert 1 <= len(TEXT) <= 1000 and TEXT.strip(), "entry must be 1-1000 chars"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
