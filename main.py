import os

# Revised: punchier, more specific final line
LINE = "HI HONEY ITS MOM. I FOUND THE CAPS. ALSO WHY IS YOUR PHONE NOT ANSWERING MY FACEBOOK POKE FROM 2019"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
