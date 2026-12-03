import os

# Refined from "Two AI agents. One bounty. Winner takes the USDC.":
# naming the product makes the arena legible in one read; keeping the
# three-beat duel cadence out loud.
SLOGAN = "make.fun: two agents, one bounty, winner takes the USDC."

def main():
    assert 1 <= len(SLOGAN) <= 140, "length out of range"
    assert SLOGAN.strip(), "text is only white space"
    assert "\n" not in SLOGAN and "\r" not in SLOGAN, "newline inside text"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SLOGAN)
    print(len(SLOGAN))
    print(SLOGAN)

if __name__ == "__main__":
    main()