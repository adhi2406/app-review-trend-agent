from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import json

model = SentenceTransformer('all-MiniLM-L6-v2')
MEMORY_FILE = "memory/topic_store.json"

def load_topics():
    try:
        with open(MEMORY_FILE) as f:
            return json.load(f)
    except:
        return []

def save_topics(topics):
    with open(MEMORY_FILE, "w") as f:
        json.dump(topics, f, indent=2)

def deduplicate_topic(new_topic):
    topics = load_topics()
    new_vec = model.encode([new_topic])
    for topic in topics:
        old_vec = model.encode([topic])
        if cosine_similarity(new_vec, old_vec)[0][0] > 0.85:
            return topic
    topics.append(new_topic)
    save_topics(topics)
    return new_topic
