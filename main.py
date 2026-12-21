import os

EXCUSE = (
    "I hit snooze because my alarm and I are in a committed relationship, "
    "and every morning we renew our vows for exactly nine more minutes."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)

if __name__ == "__main__":
    main()
