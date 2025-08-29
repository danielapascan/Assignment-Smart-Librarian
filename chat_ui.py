import os
import streamlit as st
from openai import OpenAI
import json
from src.summary_tool import get_summary_by_title
from src.load_books_to_chromadb import search_books_by_theme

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

st.title("Aleinad Library")
user_input = st.text_input("Ask something (e.g. 'Recommend a book about friendship'):")

if user_input:
    moderation = client.moderations.create(input=user_input)
    if moderation.results[0].flagged:
        st.warning("Please use respectful language.")
        st.stop()

    results = search_books_by_theme(user_input)
    books = results["metadatas"][0] if results["metadatas"] else []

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
            messages=[*messages, message, *tool_messages]
        )

        st.markdown("**Librarian:**")
        st.write(follow_up.choices[0].message.content)

    else:
        st.markdown("**Librarian:**")
        st.write(message.content)
