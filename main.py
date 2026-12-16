"""Technically True: The Late Excuse Open.

Draft candidates judged against the brief (technically true first,
funniest second; literal truth, unexpected turn, every word pulls
weight, sayable at the door with a straight face):
  1. "Sorry I'm late - I took a shortcut I don't know."
     True and visual, but the unknown-shortcut turn is well worn.
  2. "Sorry - I left on time, in the wrong direction."
     Clean, but implies a navigational error anyone can claim.
  3. "Sorry - I drove here exactly as fast as the car in front."
     Irrefutable, yet reads as a traffic line in disguise.
  4. "Sorry I'm late - I ran the whole way, starting twenty
     minutes late." Honest, but the setup outruns the snap.
  5. "Sorry I'm late - I left exactly when I should have arrived."
     Literally possible, precise, no stock traffic/alarm material,
     and it snaps shut on the final word. Strongest.
"""
import os

LINE = "Sorry I'm late \u2014 I left exactly when I should have arrived."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
