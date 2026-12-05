#!/usr/bin/env python3
"""Write the poem to /output/entry.txt."""

import os

POEM = """Drafts (1)

2 a.m. The phone is the only light in the room,
and my thumb still knows the shape of your name.

I wrote it all out, every word of it,
the sentence I have carried for a year,
and watched the cursor blink at the end of it,
a small mouth opening and closing.

Then backspace, letter by letter,
the sentence eaten backwards
until the field was empty again,
and the phone, helpful as ever,
filed the nothing I had written
under Drafts (1).

Now when I start to type your name,
the phone finishes the sentence for me.
It remembers what I could not send.
It keeps it warm, like a room
I still pay rent on, long after
I stopped living there.
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(POEM)
    # Gate: entry must be 1-1000 chars of non-whitespace text.
    print(f"wrote {len(POEM)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
