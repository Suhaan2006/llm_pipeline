AI Engineer Intern — Assignment 2: LLM Integration & Data Pipeline
Submitted By: SUHAAN KAPOOR

# 🚀 LLM-Powered Data Pipeline

> A fault-tolerant LLM data pipeline that converts messy real-world text into structured insights using direct API integration (no LangChain).

---

## ⚡ Quick Demo

```bash
python main.py
````

**Input:** PDF + TXT + URLs
**Output:** Structured JSON + CSV + Summary Report

✔ Handles API failures
✔ Recovers from malformed LLM output
✔ Skips bad inputs without crashing

---

## 📌 Overview

This project is a **modular, production-style data pipeline** that ingests unstructured text from multiple sources, processes it, and uses an LLM to extract structured insights.

It is designed with a strong focus on **robustness, error handling, and real-world data challenges**.

---

## ⚙️ Features

* Multi-source ingestion (PDF, TXT, URLs)
* Intelligent text cleaning and chunking
* Structured LLM extraction:

  * Summary (2–3 sentences)
  * Entities (people, places, organizations)
  * Sentiment + confidence score
  * 3 key questions
* Retry logic with exponential backoff
* Defensive JSON parsing (handles malformed outputs)
* Dual output: JSON + CSV + summary report

---

## 🧠 LLM Choice

**Model Used:** GPT-4o-mini (OpenAI)

**Why:**

* Reliable structured JSON generation
* Strong performance-to-cost ratio
* Consistent outputs for extraction tasks

---

## 🏗️ Project Structure

```bash
llm_pipeline/
│
├── ingestion/        # File + URL loaders
├── preprocessing/    # Cleaning + chunking
├── llm/              # API calls + parsing
├── storage/          # JSON + CSV writers
├── reporting/        # Summary report
├── utils/            # Retry + logging
│
├── outputs/          # Generated results
├── logs/             # Error logs
│
├── main.py           # Entry point
├── config.py         # Environment config
├── requirements.txt
└── README.md
```

---

## 🚀 How to Run

### 1. Clone the repository

```bash
git clone https://github.com/Suhaan2006/llm_pipeline.git
cd llm-pipeline
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set environment variable

```bash
export OPENAI_API_KEY="your_api_key_here"
```

### 4. Run the pipeline

```bash
python main.py
```

---

## 📥 Inputs

Edit in `main.py`:

```python
files = ["sample.pdf", "data.txt"]
urls = ["https://example.com"]
```

---

## 📤 Outputs

Stored in `/outputs`:

* `results.json` → Full structured output
* `results.csv` → Tabular format (per chunk)
* `report.txt` → Aggregated summary

---

## 🔁 Failure Handling

* Retries API calls with exponential backoff
* Handles timeouts, rate limits, and network errors
* Skips failed inputs without stopping execution
* Logs all errors for debugging


---

## 📌 Key Design Decisions

* Direct API usage for transparency and control
* Focus on robustness over abstraction
* Designed for noisy, real-world inputs
* Structured outputs for downstream usability

---

> Built with a focus on reliability, transparency, and real-world failure scenarios.

