# AI Content Creator

A multi-agent content generation system built using the **OpenAI Agents SDK**, designed to produce high-quality written content through a structured pipeline of specialized agents.

The system supports multiple formats (blogs, social media, newsletters, scripts) and allows iterative refinement using conversational memory.

---

## 🚀 Features

* 🤖 Multi-agent pipeline (Researcher → Writer → Editor)
* 🔄 Agent handoff-based collaboration
* 🧠 Context-aware memory for follow-up refinements
* 🛠 Tool-based architecture for modular generation
* ✍️ Supports multiple content formats
* 🎯 Tone and audience customization
* 💬 Interactive UI built with Gradio

---

## 🧱 Tech Stack

* Python
* OpenAI Agents SDK
* OpenAI API
* Gradio
* python-dotenv

---

## 🧠 System Overview

The system is built around three specialized agents:

* **Researcher Agent**
  Gathers structured insights and generates a research brief using `fetch_topic_data`

* **Writer Agent**
  Converts research into a complete content draft using `generate_blog`

* **Editor Agent**
  Optimizes and refines the draft using `optimize_content`

Agents communicate using **handoffs**, forming a sequential pipeline:

```
Researcher → Writer → Editor
```

This workflow is orchestrated using the OpenAI Agents SDK (see `agents_config.py`).

---

## 🛠 Tool Integration

Each agent uses dedicated tools:

* `fetch_topic_data` → structured research generation
* `generate_blog` → draft creation
* `optimize_content` → content refinement

These tools are implemented as function-based utilities and invoked dynamically by agents.

---

## 🧠 Memory Mechanism

The system maintains a lightweight conversation memory that:

* Stores previous inputs and outputs
* Tracks last topic, format, and tone
* Enables follow-up queries like:

  * “Make it shorter”
  * “Change tone to casual”

See implementation in `memory.py`.

---

## 📂 Project Structure

```id="z3m8ke"
app.py              # Gradio UI and interaction logic
agents_config.py    # Agent definitions and orchestration
tools.py            # Tool implementations
memory.py           # Conversation memory
requirements.txt
```

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```bash id="j3p9sk"
git clone https://github.com/your-username/ai-content-creator.git
cd ai-content-creator
```

### 2. Create virtual environment

```bash id="h8q2nx"
python -m venv venv
source venv/bin/activate      # Mac/Linux
venv\Scripts\activate         # Windows
```

### 3. Install dependencies

```bash id="d7l4mf"
pip install -r requirements.txt
```

### 4. Add environment variables

Create a `.env` file:

```bash id="m2x7qa"
OPENAI_API_KEY=your_api_key
```

---

## ▶️ Run the Application

```bash id="n5k2vb"
python app.py
```

Open in browser:

```id="x1c8qp"
http://127.0.0.1:7860
```

---

## 🧪 Key Highlights 

- **Multi-agent system using OpenAI Agents SDK**  
  → Agent definitions and orchestration in `agents_config.py`

- **Agent handoffs for sequential collaboration (Researcher → Writer → Editor)**  
  → Implemented using `handoff()` in `agents_config.py`

- **Tool usage within agents (function-based tools)**  
  → Defined in `tools.py` (`fetch_topic_data`, `generate_blog`, `optimize_content`)

- **Context-aware memory for iterative refinement**  
  → Implemented in `memory.py`

- **Interactive UI with structured inputs and outputs**  
  → Built using Gradio in `app.py`

- **Support for follow-up refinement using conversation history**  
  → Handled via `followup_async()` in `agents_config.py` and UI in `app.py`


---

## 🚧 Future Improvements

* Add real-time data sources (web/search APIs)
* Export content (PDF/Markdown)
* Version history for generated drafts
* Fine-tuned templates for each content type

---

## 👤 Author

Divya Priyadarshini