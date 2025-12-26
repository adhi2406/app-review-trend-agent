from google_play_scraper import reviews, Sort

def fetch_reviews(app_id, date):
    result, _ = reviews(app_id, lang='en', country='in', sort=Sort.NEWEST, count=200)
    return [r['content'] for r in result if r['at'].date().isoformat() == date]
