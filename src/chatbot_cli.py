import os
import json
from openai import OpenAI
from summary_tool import get_summary_by_title
from load_books_to_chromadb import search_books_by_theme

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_summary_by_title",
            "description": "Get the full summary of a book by exact title",
            "parameters": {
                "type": "object",
                "properties": {
                    "title": {
                        "type": "string",
                        "description": "The exact title of the book"
                    }
                },
                "required": ["title"]
            }
        }
    }
]

def chat():
    print("Welcome!")
    print("Ask for book suggestions or summaries. Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        moderation = client.moderations.create(input=user_input)
        if moderation.results[0].flagged:
            print("Librarian: Please use respectful language.\n")
            continue

        results = search_books_by_theme(user_input)
        books = results['metadatas'][0] if results['metadatas'] else []

        book_context = ""
        if books:
            book_context += "These books are available in your library:\n"
            for book in books:
                book_context += f"- {book['title']}\n"
            book_context += "\nPlease recommend or summarize based only on the list above."

        messages = []
        if book_context:
            messages.append({"role": "system", "content": book_context})
        messages.append({"role": "user", "content": user_input})

        response = client.chat.completions.create(
            model="gpt-3.5-turbo-1106",
            messages=messages,
            tools=tools,
            tool_choice="auto"
        )

        message = response.choices[0].message

        if message.tool_calls:
            tool_messages = []

            for tool_call in message.tool_calls:
                if tool_call.function.name == "get_summary_by_title":
                    args = json.loads(tool_call.function.arguments)
                    title = args.get("title")
                    summary = get_summary_by_title(title)

                    tool_messages.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "name": "get_summary_by_title",
                        "content": summary
                    })

            follow_up = client.chat.completions.create(
                model="gpt-3.5-turbo-1106",
                messages=[
                    *messages,
                    message,
                    *tool_messages
                ]
            )

            print("\nLibrarian:", follow_up.choices[0].message.content, "\n")

        else:
            print("\nLibrarian:", message.content, "\n")


if __name__ == "__main__":
    chat()
