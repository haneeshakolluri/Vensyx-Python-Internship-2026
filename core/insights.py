class InsightGenerator:
    def __init__(self, analyzer):
        self.analyzer = analyzer

    def generate(self, risky_sites):
        avg = self.analyzer.average_screen_time()
        category = self.analyzer.top_category()
        risky = self.analyzer.risky_site_visits(risky_sites)

        usage = "High Productivity usage" if category == "Productivity" else f"High {category} usage"

        return f"""
--- Digital Footprint Insights ---
 Average daily screen time: {avg} minutes
 {usage}
 Risky site visits: {risky}
"""
