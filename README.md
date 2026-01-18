# AskBuddy – AI QnA Chatbot

AskBuddy is a simple AI-powered Question & Answer chatbot built using **LangChain** and **Streamlit**.  
It allows users to ask questions interactively and receive responses from a large language model.

## Features
- Interactive chat interface using Streamlit
- Conversation history management
- Integration with LangChain-compatible LLMs
- Simple and clean project structure

## Project Structure
```
.
├── app.py                # Streamlit web application
├── Chatbot.ipynb         # Notebook for testing the chatbot logic
├── manage_history.py     # Script for managing chat history (CLI-based)
├── requirement.txt       # Project dependencies
└── README.md             # Project documentation
```

## Installation

1. Clone the repository:
```bash
git clone <your-github-repo-url>
cd <project-folder>
```

2. Create and activate a virtual environment (optional but recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirement.txt
```

## Running the Application

Run the Streamlit app:
```bash
streamlit run app.py
```

Then open the browser URL shown in the terminal.

## Usage
- Type your question in the chat input box.
- Type `exit`, `quit`, or `bye` to end the conversation.

## Technologies Used
- Python
- Streamlit
- LangChain
- Large Language Models (LLMs)

## Author
Akshata Mandhare
