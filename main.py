from core.analyzer import DigitalFootprintAnalyzer
from core.insights import InsightGenerator
from utils.file_readers import read_csv, read_text
from utils.docstream import stream_documents

RISKY_SITES = ["youtube.com", "facebook.com", "snapchat.com", "tiktok.com"]


def main():
    print("Program started")

    week = "week1"
    base = f"data/{week}"

    analyzer = DigitalFootprintAnalyzer()

    screen_time = read_csv(f"{base}/screen_time.csv")
    app_usage = read_csv(f"{base}/app_usage.csv")
    browsing = read_text(f"{base}/browsing.txt")

    analyzer.load_screen_time(screen_time)
    analyzer.load_app_usage(app_usage)
    analyzer.load_browsing(list(stream_documents(browsing)))

    report = InsightGenerator(analyzer).generate(RISKY_SITES)

    print("\n--- FINAL OUTPUT ---")
    print(report)


if __name__ == "__main__":
    main()

