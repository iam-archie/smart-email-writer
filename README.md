# ✉️ Smart Email Generator

An AI-powered Email Writer that transforms bullet points into professional, well-structured emails. Built with **LangChain LCEL** and **Streamlit**.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-blue.svg" alt="Python">
  <img src="https://img.shields.io/badge/LangChain-LCEL-green.svg" alt="LangChain">
  <img src="https://img.shields.io/badge/Streamlit-1.28+-red.svg" alt="Streamlit">
  <img src="https://img.shields.io/badge/OpenAI-GPT--4o-purple.svg" alt="OpenAI">
</p>

---

## ✨ Features

- ✉️ Convert bullet points to professional emails
- 🎯 Clear structure with greeting, body & closing
- 💼 Professional yet friendly tone
- ⚡ Built with LangChain LCEL (modern approach)
- 🎨 Simple Streamlit UI

---

## 🎯 Use Cases

- 📧 Business emails
- 🤝 Client communication
- 📋 Meeting follow-ups
- 💼 Job applications
- 🙏 Thank you notes
- 📢 Announcements

---

## 🆕 LangChain LCEL

This project uses **LCEL (LangChain Expression Language)** - the modern way to build LLM chains:

```python
# LCEL Chain - Simple pipe syntax
chain = prompt | llm | parser

# Flow: Bullet Points → Prompt → LLM → Parser → Email
```

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| Framework | LangChain (LCEL) |
| LLM | OpenAI GPT-4o |
| UI | Streamlit |
| Language | Python 3.9+ |

---

## 📦 Installation

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/smart-email-generator.git
cd smart-email-generator

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment
cp .env.example .env
# Edit .env and add your OpenAI API key
```

---

## ⚙️ Configuration

Create a `.env` file:

```env
OPENAI_API_KEY=sk-your-api-key-here
```

---

## 🚀 Usage

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

---

## 📝 Example

### Input (Bullet Points):
```
- Meeting scheduled for Monday 10 AM
- Discuss Q4 budget
- Need to finalize marketing strategy
- Bring laptop for presentation
- Confirm attendance by Friday
```

### Output (Generated Email):
```
Dear Team,

I hope this email finds you well.

I am writing to remind you about our upcoming meeting scheduled 
for Monday at 10:00 AM. During this meeting, we will be 
discussing the Q4 budget and finalizing our marketing strategy.

Please remember to bring your laptops as we will have a 
presentation. Kindly confirm your attendance by Friday.

Looking forward to seeing everyone there.

Best regards,
[Your Name]
```

---

## 📁 Project Structure

```
smart-email-generator/
├── app.py              # Main Streamlit application
├── requirements.txt    # Dependencies
├── .env.example        # Environment template
├── .gitignore          # Git ignore file
└── README.md           # This file
```

---

## 📸 Screenshot

```
┌─────────────────────────────────────────┐
│  ✉️ Smart Email Writer                  │
├─────────────────────────────────────────┤
│                                         │
│  Enter key bullet points for your       │
│  email below:                           │
│  ┌─────────────────────────────────┐    │
│  │ - Meeting on Monday             │    │
│  │ - Discuss project updates       │    │
│  │ - Need approval for budget      │    │
│  └─────────────────────────────────┘    │
│                                         │
│  [Generate Email]                       │
│                                         │
│  Drafted Email:                         │
│  ┌─────────────────────────────────┐    │
│  │ Dear Team,                      │    │
│  │                                 │    │
│  │ I hope this email finds you...  │    │
│  └─────────────────────────────────┘    │
└─────────────────────────────────────────┘
```

---

## 🔑 Key Concepts

### PromptTemplate
```python
prompt = PromptTemplate(
    input_variables=["bullet_points"],
    template="""
    You are an expert email writer. Using the following bullet points, 
    draft a professional, friendly email:
    {bullet_points}
    Make sure the email has a greeting, clear structure and closing.
    """
)
```

### LCEL Chain
```python
chain = prompt | llm | parser
email = chain.invoke({"bullet_points": bullet_points})
```

---

## 📋 Requirements

```
streamlit>=1.28.0
langchain>=0.1.0
langchain-core>=0.1.0
langchain-openai>=0.0.5
python-dotenv>=1.0.0
openai>=1.0.0
```

---

## 💡 Tips for Better Emails

1. **Be specific** - Include names, dates, and details
2. **Keep it concise** - Short bullet points work best
3. **Add context** - Mention the purpose or recipient
4. **Include action items** - What do you need from them?

---

## 📚 Learning Resources

- [LangChain LCEL Docs](https://python.langchain.com/docs/concepts/lcel/)
- [Streamlit Docs](https://docs.streamlit.io/)
- [OpenAI API](https://platform.openai.com/docs/)

---

## 👨‍💻 Author

**Sathish**  

---

## 📄 License

MIT License

---

## ⭐ Show Your Support

If you found this helpful, give it a ⭐!
