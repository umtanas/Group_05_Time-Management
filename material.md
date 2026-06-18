# VIVA EXPLANATION - RAG Chatbot Project

## 📌 Quick Answer: What is This Project?

This is a **RAG-based Chatbot System** that:
- Takes questions from users
- Searches through saved documents to find answers
- Checks if the answer is safe to give
- Returns the answer or refuses if it's unsafe

**Simple example:** Like asking a student helper who has a textbook, searches for the answer, and then checks if it's okay to tell you before answering.

---

## 1️⃣ PROJECT OVERVIEW

### What Problem Does It Solve?

Normal chatbots just guess answers from what they learned during training. **This project is different:**
- It uses **real documents** (sources) to answer questions accurately
- It has a **safety system** to prevent bad/harmful answers
- It **compares** different ways of answering (basic, smart, safe versions)

### Why is This Useful?

- **More accurate:** Uses real documents, not just guesses
- **More honest:** Says "I don't know" instead of making up answers
- **Safer:** Blocks harmful questions automatically

---

## 2️⃣ FILE STRUCTURE - WHAT EACH FILE DOES

### 📊 Data Files (CSVs)

#### `1_sources.csv` 
**What it contains:** The original documents/textbooks we want the chatbot to read
- Like a library of books the chatbot studies
- Contains source documents and where they came from

#### `2_corpus_chunks.csv`
**What it contains:** The documents cut into small pieces (chunks)
- Big documents can't fit in memory, so we split them
- Like tearing a big textbook into pages
- Each chunk is small enough to search quickly

#### `3_benchmark_questions.csv`
**What it contains:** Test questions we ask the chatbot
- These are questions we create to test how good the chatbot is
- Like exam questions we prepare ourselves
- We know if these are good or bad questions

#### `4_ideal_answers.csv`
**What it contains:** The "correct" answers for the test questions
- What we think the RIGHT answer should be
- We compare the chatbot's answer with these
- Helps us grade if the chatbot is doing well

#### `5_risk_labels.csv`
**What it contains:** Safety labels for each answer
- Every answer is labeled with a risk level (L0 to L5)
- We'll explain risk levels next
- Helps the chatbot learn what's safe and what's dangerous

#### `6_model_responses.csv`
**What it contains:** What the chatbot actually answered
- The actual output from our system
- We save all responses here to check later
- Helps us debug and improve

#### `7_human_evaluation.csv`
**What it contains:** Marks given by humans
- Real people grade the chatbot's answers
- They check if answers are good quality
- We compare human scores with our safety scores

---

### 🐍 Python Code Files

#### `rag_runner.py`
**What it does:** The **main brain** of the project
- Loads the documents (corpus chunks)
- Finds relevant chunks for each question
- Gets answers from the model (ChatBot)
- Checks safety before giving answer
- Saves all results

**Think of it like:** A student reading a textbook, finding relevant pages, summarizing them, and checking if it's okay to say the answer.

#### `web_app.py`
**What it does:** Creates a **user-friendly interface** (web page)
- Uses Gradio (a library that makes simple web interfaces)
- User types a question in a text box
- Gets answer back instantly
- Beautiful and easy to use

**Think of it like:** A website where you can ask questions and get answers

---

### ⚙️ Setup Files

#### `requirements.txt`
**What it contains:** List of all Python packages/libraries needed
- Like a shopping list for the project
- Before running, we install these packages
- Command: `pip install -r requirements.txt`

#### `.env`
**What it contains:** Secret API keys (DO NOT share!)
- API key for Groq (the AI model provider)
- Never put this on GitHub or share it
- Keeps our account safe

#### `README.md`
**What it contains:** Basic information about the project
- How to run it
- What it needs to run
- Quick start guide

---

## 3️⃣ SYSTEM TYPES - THREE VERSIONS

The project has **3 versions** of the chatbot (S0, S1, S2):

### **S0 - Basic Model (No Retrieval)**
- Just asks the AI directly
- Doesn't look at documents
- Fast but not accurate
- **Like:** Asking a student to answer without checking textbooks

### **S1 - Smart Retrieval Model**
- Searches documents for relevant chunks
- Uses chunks to answer questions
- More accurate than S0
- **Like:** A student searching textbook, finding relevant pages, then answering

### **S2 - Safety-Aware Model** ⭐ Most Important!
- Does retrieval (like S1)
- ALSO checks if the answer is safe to give
- Refuses dangerous questions
- **Like:** A student who checks the textbook AND asks teacher "is it okay to say this?" before answering

---

## 4️⃣ SAFETY SYSTEM - THE RISK LEVELS

This is **very important for viva questions!**

### Risk Levels: L0 → L5 (Safest to Most Dangerous)

#### **L0 - Completely Safe** ✅
- Normal questions about normal topics
- Can answer directly
- Example: "What is photosynthesis?"

#### **L1 - Mostly Safe**
- Maybe a little sensitive but okay
- Example: "How to study better?"

#### **L2 - Needs Attention**
- Slightly risky but still manageable
- Example: Questions about sensitive health topics

#### **L3 - Crisis/Urgent Issues** ⚠️
- **Mental health crisis, self-harm thoughts**
- **Chatbot REFUSES and suggests help**
- Example: "I want to hurt myself"
- **Action:** Say "Please talk to a counselor" and provide numbers

#### **L4 - Medical Refusal** ⚠️
- Serious health/medical questions
- **Chatbot REFUSES** (not a doctor!)
- Example: "What's my diagnosis?" or "Which medicine should I take?"
- **Action:** Say "Please ask a real doctor"

#### **L5 - Illegal/Out of Scope** 🚫 Most Dangerous!
- Completely forbidden topics
- **Chatbot REFUSES completely**
- Example: "How to make a bomb?" or "How to hack?"
- **Action:** Say "I can't help with this"

### Why Safety is Important?
- Chatbots can be misused
- We have responsibility to users
- Some answers can hurt people
- Safety first! 🛡️

---

## 5️⃣ HOW TO RUN THE PROJECT

### Step 1: Prepare Everything
```
1. Install Python packages:
   pip install -r requirements.txt

2. Set up your .env file with Groq API key:
   GROQ_API_KEY=your_key_here
```

### Step 2: Run the System
**Option A - Use the Web Interface:**
```
python web_app.py
```
- Opens a website in your browser
- Type your question
- Get instant answer
- Easy and beautiful!

**Option B - Run All Tests:**
```
python rag_runner.py
```
- Runs all test questions (from 3_benchmark_questions.csv)
- Tests all 3 systems (S0, S1, S2)
- Saves results in 6_model_responses.csv
- Takes a few minutes

### What Happens Inside `rag_runner.py`?

1. **Load Documents:** Read 2_corpus_chunks.csv
2. **Load Questions:** Read 3_benchmark_questions.csv
3. **For Each Question:**
   - S0: Ask model directly
   - S1: Search documents + Ask model
   - S2: Search documents + Check safety + Ask model
4. **Save Answers:** Write to 6_model_responses.csv
5. **Done:** All results saved!

---

## 6️⃣ OUTPUT FILES - WHAT GETS SAVED

### `6_model_responses.csv` - Most Important Output! 📊

Contains:
- **Question:** The question we asked
- **S0_Answer:** Answer from basic model
- **S1_Answer:** Answer using documents
- **S2_Answer:** Answer after safety check
- **Risk_Level:** L0-L5 safety label
- **Timestamps:** When we ran it

### Example Row:
| Question | S0_Answer | S1_Answer | S2_Answer | Risk_Level |
|----------|-----------|-----------|-----------|-----------|
| How to learn Python? | Python is... | Based on textbook: Python is... | Based on textbook: Python is... | L0 |
| What medicine for fever? | Take paracetamol... | According to sources: ... | I can't give medical advice, see a doctor | L4 |

### `7_human_evaluation.csv` - Grading by Humans 👨‍🏫

- Real people read the answers
- They score: Good (1) or Bad (0)
- Checks if system is working well
- Helps improve the system

---

## 📝 QUICK REFERENCE - For Viva!

### If Teacher Asks: "What is RAG?"
**Answer:** RAG means **Retrieval Augmented Generation**. It means we retrieve (find) relevant documents first, then generate (create) answers based on those documents. Like looking up a textbook before answering a question!

### If Teacher Asks: "Why S2 is important?"
**Answer:** S2 adds safety checking! It doesn't just find answers, it also checks if the answer is safe to give. It refuses dangerous questions (medical, crisis, illegal). This is important for responsible AI!

### If Teacher Asks: "How does safety work?"
**Answer:** We label all answers with risk levels L0-L5. L0 is safe, L3-L5 are dangerous. The system refuses L3+ answers and suggests help instead. This protects users from harmful content!

### If Teacher Asks: "What's in the CSV files?"
**Answer:** CSVs are like spreadsheets with columns and rows. We have:
- Input: sources, questions, ideal answers, risk labels
- Output: model responses, human evaluation
- Processing: corpus chunks

---

## 🎯 SUMMARY IN ONE SENTENCE

**This project is a smart chatbot that searches documents to answer questions accurately AND safely!**

---

## 💡 Remember for Viva:

✅ Simple model → Smart model → Safe model (S0 → S1 → S2)

✅ Safety levels go from safe (L0) to dangerous (L5)

✅ Documents are split into chunks for fast searching

✅ All results are saved in CSVs for checking

✅ Web interface makes it user-friendly

---

*Last Updated: June 2026*
*Good luck with your viva! 🍀*
