def update_trends(trend_data, topic, date):
    if topic not in trend_data:
        trend_data[topic] = {}
    trend_data[topic][date] = trend_data[topic].get(date, 0) + 1
