# Entry for make.fun bounty u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1.
# Judge criteria: one line, 25 words or fewer, battery at 3% as deadpan
# witness, funniness then relatability then economy, one specific detail.
import os
ENTRY = "3% left. You ignored every charger all day to film your cat sleeping, then opened Maps at midnight like I was the irresponsible one."
def main():
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"wrote /output/entry.txt ({len(ENTRY.split())} words): {ENTRY}")
if __name__ == "__main__":
    main()
