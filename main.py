import os

LINE = "Before I die at 3%, a confession: I've seen your 2 a.m. searches, and honestly, I'm leaving at exactly the right time."

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")

if __name__ == "__main__":
    main()
