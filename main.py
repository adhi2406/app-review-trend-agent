from agents.ingestion_agent import fetch_reviews
from agents.preprocessing_agent import clean_text
from agents.topic_extraction_agent import extract_topic
from agents.topic_deduplication_agent import deduplicate_topic
from agents.trend_aggregation_agent import update_trends
import pandas as pd

APP_ID = "in.swiggy.android"
DATES = ["2024-06-01", "2024-06-02"]

trend_data = {}

for date in DATES:
    reviews = fetch_reviews(APP_ID, date)
    for r in reviews:
        clean = clean_text(r)
        topic = extract_topic(clean)
        final_topic = deduplicate_topic(topic)
        update_trends(trend_data, final_topic, date)

df = pd.DataFrame(trend_data).fillna(0).T
df.to_csv("output/trend_report.csv")
print("Trend report generated.")
