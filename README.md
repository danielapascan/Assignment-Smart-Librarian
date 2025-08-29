# Smart Librarian – Project Summary

This is a command-line AI chatbot that recommends books based on user interests and provides full summaries using OpenAI GPT and ChromaDB.

## ✅ Features Completed

### 1. Book Dataset

* A local file contains 10+ books.
* Each book has a title and a summary.
* Themes are written directly in the summary.

### 2. ChromaDB + Embeddings

* Used OpenAI's `text-embedding-3-small` model.
* Loaded all books into ChromaDB.
* Implemented semantic search by theme using `search_books_by_theme()`.

### 3. GPT Chatbot (CLI)

* Built a chatbot that accepts user input via terminal.
* Recommends books based on semantic match from ChromaDB.

### 4. Tool Function: get\_summary\_by\_title()

* Exposed as a function tool to GPT.
* When the user asks for a specific book (e.g. "What is Dune about?"), GPT auto-calls the tool.
* The tool returns the correct full summary.

### 5. Moderation Filter

* Integrated OpenAI's moderation API.
* If input is flagged, the chatbot refuses to answer politely.

## 🧪 Example Prompts

* I want a book about freedom and power
* What is The Alchemist about?
* Recommend a story with magic and friendship

## 🛠️ Technologies Used

* Python
* OpenAI API (GPT-3.5-Turbo-1106 + Embeddings)
* ChromaDB