from collections import defaultdict
from core.models import ScreenTime, AppUsage


class DigitalFootprintAnalyzer:
    def __init__(self):
        self.screen_time = []
        self.app_usage = []
        self.browsing = []

    def load_screen_time(self, data):
        self.screen_time = [ScreenTime(d["date"], d["minutes"]) for d in data]

    def load_app_usage(self, data):
        self.app_usage = [AppUsage(d["app"], d["category"], d["minutes"]) for d in data]

    def load_browsing(self, data):
        self.browsing = data

    def average_screen_time(self):
        total = sum(d.minutes for d in self.screen_time)
        return round(total / len(self.screen_time), 1)

    def top_category(self):
        category_time = defaultdict(int)
        for app in self.app_usage:
            category_time[app.category] += app.minutes
        return max(category_time, key=category_time.get)

    def risky_site_visits(self, risky_sites):
        return sum(1 for site in self.browsing if site in risky_sites)
