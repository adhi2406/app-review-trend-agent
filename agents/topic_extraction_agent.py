import openai
openai.api_key = "YOUR_API_KEY"

def extract_topic(review):
    prompt = f"Extract main issue/request as short topic: {review}"
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )
    return response.choices[0].message.content.strip()
