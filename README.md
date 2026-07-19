# 🤖 AI Chatbot with Stateful Conversation

An AI-powered chatbot built with Python that maintains conversation context and generates intelligent responses using a Large Language Model (LLM).

## 🚀 Features

- 💬 Interactive AI chatbot
- 🧠 Stateful conversation history
- ⚡ Real-time response generation
- 🔄 Multi-turn conversations
- 📌 Context-aware replies
- 🔐 Secure API key management using `.env`

## 🛠️ Technologies Used

- Python
- Groq API / OpenAI API (depending on your implementation)
- Llama 3.3 70B (or the model you used)
- python-dotenv

## 📂 Project Structure

```text
Chatbot/
│
├── app.py
├── chatbot.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/your-username/your-repository.git
```

Navigate to the project folder:

```bash
cd your-repository
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file and add your API key:

```text
GROQ_API_KEY=your_api_key_here
```

## ▶️ Run the Project

```bash
python app.py
```

## 💡 Example Conversation

**User**

```
Hello!
```

**Assistant**

```
Hi! How can I help you today?
```

---

**User**

```
Can you recommend a laptop for programming?
```

**Assistant**

```
Sure! What's your budget and which programming languages do you mainly use?
```

## 📈 Future Improvements

- Streamlit web interface
- Conversation export
- Chat history saving
- Multiple AI model support
- Voice input and output

## 📄 License

This project is created for educational purposes as part of the DecodeLabs AI Internship.
