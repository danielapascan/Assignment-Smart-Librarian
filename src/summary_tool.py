import json

with open('data/book_summaries.txt', 'r') as f:
    books = json.load(f)

book_summaries_dict = {
    book["title"]: book["summary"] for book in books
}

def get_summary_by_title(title: str) -> str:
    return book_summaries_dict.get(
        title,
        "Sorry, I couldn't find a summary for that book."
    )
