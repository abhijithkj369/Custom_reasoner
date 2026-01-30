# Custom_reasoner 🧠

A specialized implementation designed to give Large Language Models (LLMs) a "scratchpad" for thinking. This project forces the AI to slow down and process logic step-by-step before delivering a final answer.

## 📖 The "Scratchpad" Analogy
Imagine asking a student a complex math problem. 
* **Standard AI:** The student blabs out the first number that comes to mind. They are fast, but often wrong.
* **Custom_reasoner:** The student is required to use a **scratchpad**. They must write down "Step 1, Step 2, and Step 3" before they are allowed to speak the answer. 

By forcing the AI to "show its work," we make it significantly more accurate and logical.

## 🚀 Project Goals
The goal of **Custom_reasoner** is to bridge the gap between simple chat and complex reasoning by:
1. **Enforcing Chain-of-Thought (CoT):** Using strict templates to guide the model's "internal monologue."
2. **Structuring Thoughts:** Separating the "Thinking Process" from the "Final Result" using tags like `<thinking>` and `<answer>`.
3. **Improving Accuracy:** Trading a bit of time (compute) for a much higher quality of logic.

## 📂 Folder Structure
* `main.py` - The entry point for the reasoning engine.
* `prompts/` - Templates that teach the AI how to think.
* `utils/` - Helper functions for parsing the AI's "thought" tags.

## 🛠️ Getting Started
1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/Custom_reasoner.git](https://github.com/YOUR_USERNAME/Custom_reasoner.git)
Install requirements:

Bash
pip install -r requirements.txt
Run a reasoning task:

Bash
python main.py
Built with the goal of making AI more deliberate and reliable.

