
from urllib.parse import quote_plus


def get_youtube_link(topic):
    search_query = quote_plus(topic + " tutorial for students")
    return f"https://www.youtube.com/results?search_query={search_query}"
