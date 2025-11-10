# 🤖 Jarvis Notes - Personal AI Notes Assistant

An AI-powered assistant that answers questions based on your personal notes using Groq's LLaMA model and vector search.



## ✨ Features

- 📚 **Automatic Note Indexing** - Reads and indexes all your `.txt` and `.md` files
- 💬 **Natural Language Queries** - Ask questions in plain English
- ⚡ **Super Fast Responses** - Powered by Groq's lightning-fast LLaMA API
- 🔍 **Semantic Search** - Uses ChromaDB vector database for intelligent retrieval
- 🔒 **Privacy First** - All notes stored locally, only queries sent to API
- 🆓 **Completely Free** - Uses Groq's free tier

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/jarvis-notes.git
cd jarvis-notes
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Get Your Free Groq API Key

1. Go to [console.groq.com/keys](https://console.groq.com/keys)
2. Sign up (free, no credit card required)
3. Create a new API key
4. Copy the key (starts with `gsk_`)

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```
GROQ_API_KEY=your_groq_api_key_here
```

### 5. Add Your Notes

Place your notes in the `my_notes/` folder:

```
my_notes/
  ├── study_notes.txt
  ├── meeting_notes.md
  └── ideas.txt
```

### 6. Run the Assistant

```bash
python notes_assistant_groq.py
```

## 💡 Usage Example

```
You: What are the main topics in my economics notes?
Assistant: Based on your notes, the main topics covered are: 
- Market structures
- Supply and demand
- Economic theories...

You: Explain monopoly from my notes
Assistant: According to your notes, a monopoly is...
```

## 🛠️ Tech Stack

- **Python** - Core language
- **Groq API** - Ultra-fast LLaMA 3.3 inference
- **ChromaDB** - Local vector database for semantic search
- **python-dotenv** - Environment variable management

## 📁 Project Structure

```
jarvis-notes/
├── notes_assistant_groq.py    # Main application
├── requirements.txt            # Python dependencies
├── .env                        # Your API keys (not in git)
├── .env.example               # Template for .env
├── .gitignore                 # Git ignore rules
├── README.md                  # This file
├── my_notes/                  # Your personal notes
│   ├── note1.txt
│   └── note2.md
└── chroma_db/                 # Vector database (auto-created)
```

## ⚙️ Configuration

### Available Models

Change the model in `notes_assistant_groq.py`:

```python
model="llama-3.3-70b-versatile"  # Best quality
model="llama-3.1-8b-instant"     # Fastest
model="mixtral-8x7b-32768"       # Alternative
```

### Supported File Types

By default, the assistant reads:
- `.txt` files
- `.md` (Markdown) files

To add more types, modify the `file_extensions` parameter.

## 🔒 Security Notes

- ⚠️ **Never commit your `.env` file** - It contains your API key
- ✅ The `.gitignore` is configured to exclude `.env` automatically
- ✅ Use `.env.example` as a template for others
- 🔐 If you accidentally expose your API key, immediately delete it from [console.groq.com/keys](https://console.groq.com/keys) and create a new one

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests

## 📄 License

MIT License - feel free to use this project for personal or commercial purposes.

## 🙏 Acknowledgments

- [Groq](https://groq.com) for the amazing fast LLaMA API
- [ChromaDB](https://www.trychroma.com/) for the vector database
- Inspired by Jarvis from Iron Man 🦾

## 📧 Contact

Created by [Your Name] - feel free to reach out!

---

⭐ If you find this useful, please star the repository!