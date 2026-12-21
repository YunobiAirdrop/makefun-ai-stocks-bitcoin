import os

LINE = (
    "Bitcoin beats AI stocks over the next 12 months, +68% to $172,400 vs +14%: "
    "450 new coins a day meet ETF bids while $612B of AI capex depreciates. "
    "Scarcity compounds; servers rot."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
