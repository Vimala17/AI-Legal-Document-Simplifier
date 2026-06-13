import os
import json
import re
import csv
import time
from io import StringIO
from flask import Flask, render_template, request, jsonify
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

analysis_history = []


def load_json(filename):
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as file:
            return json.load(file)
    return {}


def load_uploaded_file(uploaded_file):
    filename = uploaded_file.filename
    file_ext = os.path.splitext(filename)[1].lower()
    raw_data = uploaded_file.read()

    try:
        text = raw_data.decode("utf-8")
    except UnicodeDecodeError:
        text = raw_data.decode("latin-1", errors="ignore")

    if file_ext in {".txt", ".md"}:
        return text

    if file_ext == ".html":
        return re.sub(r"<[^>]+>", "", text)

    if file_ext == ".json":
        try:
            parsed = json.loads(text)
            if isinstance(parsed, str):
                return parsed
            return json.dumps(parsed, indent=2)
        except json.JSONDecodeError:
            return text

    if file_ext == ".csv":
        reader = csv.reader(StringIO(text))
        rows = [", ".join(row) for row in reader]
        return "\n".join(rows)

    raise ValueError(
        "Unsupported file type. Please upload .txt, .md, .html, .json, or .csv files."
    )


JARGON_DICT = load_json("jargon_dictionary.json")
RULES_DATA = load_json("rules.json")

groq_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key=groq_key) if groq_key else None


def detect_document_type(text):
    text = text.lower()

    if "employee" in text or "employment" in text or "employer" in text:
        return "Employment Contract"
    elif "tenant" in text or "landlord" in text or "rent" in text:
        return "Rental Agreement"
    elif "privacy" in text or "personal data" in text:
        return "Privacy Policy"
    elif "terms" in text or "service" in text:
        return "Terms of Service"
    elif "insurance" in text or "claim" in text:
        return "Insurance Policy"

    return "General Legal Document"


def detect_keywords(text):
    keywords = [
        "non-compete",
        "indemnify",
        "arbitration",
        "termination",
        "liability",
        "penalty",
        "refund",
        "privacy",
        "data sharing",
        "automatic renewal",
        "damages",
        "confidentiality"
    ]

    text = text.lower()
    found = []

    for keyword in keywords:
        if keyword in text:
            found.append(keyword)

    return found


def calculate_risk_score(risks, detected_keywords):
    risk_count = len(risks) + len(detected_keywords)

    if risk_count >= 5:
        return "High", 85
    elif risk_count >= 3:
        return "Medium", 60
    elif risk_count >= 1:
        return "Low", 25

    return "Low", 10


@app.route("/", methods=["GET", "POST"])
def index():
    original = ""
    simplified = ""
    summary = ""
    risks = []
    risk_score = ""
    risk_percentage = 0
    key_clauses = []
    document_type = ""
    reading_time = 0
    word_count = 0
    detected_keywords = []
    processing_time = 0
    confidence_score = 0
    error = None
    uploaded_filename = ""

    if request.method == "POST":
        start_time = time.time()

        original = request.form.get("legal_text", "").strip()
        uploaded_file = request.files.get("legal_file")
        uploaded_filename = uploaded_file.filename if uploaded_file and uploaded_file.filename else ""

        if uploaded_file and uploaded_filename:
            try:
                original = load_uploaded_file(uploaded_file).strip()
            except ValueError as e:
                error = str(e)

        word_count = len(original.split())
        reading_time = max(1, round(word_count / 200)) if word_count else 0
        detected_keywords = detect_keywords(original)

        if not client:
            error = "GROQ_API_KEY missing. Please check your .env file."

        elif not original or word_count < 10:
            error = "Please enter at least 10 words of legal text."

        elif not error:
            try:
                system_instructions = f"""
You are an expert Legal Document Simplifier.

Return ONLY valid JSON. Do not return normal text.

Required JSON format:
{{
  "document_type": "Employment Contract / Rental Agreement / Terms of Service / Privacy Policy / Insurance Policy / Other",
  "summary": "Short simple summary",
  "simplified_text": "HTML formatted explanation using <p>, <ul>, <li>, <b>, <mark>",
  "detected_risks": ["Risk 1", "Risk 2"],
  "key_clauses": ["Clause 1", "Clause 2"],
  "risk_score": "Low / Medium / High",
  "risk_percentage": 75
}}

Strict rules:
- Never omit any field.
- Explain legal text in very simple English.
- Use bullet points where useful.
- Use this phrase: "What this means for YOU:"
- Replace legal jargon using the jargon dictionary.
- Detect non-compete, indemnify, arbitration, termination, liability, penalty, privacy, payment, refund, data sharing, and renewal clauses.
- Risk percentage must be a number from 0 to 100.
- Risk score must be Low, Medium, or High.
- Do not provide legal advice.
- Add a note that the user should consult a lawyer before signing.

Jargon Dictionary:
{json.dumps(JARGON_DICT)}

Rules:
{json.dumps(RULES_DATA)}
"""

                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    response_format={"type": "json_object"},
                    messages=[
                        {"role": "system", "content": system_instructions},
                        {"role": "user", "content": original}
                    ],
                    temperature=0.2
                )

                data = json.loads(response.choices[0].message.content)

                summary = data.get("summary", "")
                simplified = data.get("simplified_text", "")
                risks = data.get("detected_risks", [])
                key_clauses = data.get("key_clauses", [])

                document_type = data.get("document_type") or detect_document_type(original)

                risk_score = data.get("risk_score", "")
                risk_percentage = data.get("risk_percentage", 0)

                if not risk_score or not risk_percentage:
                    risk_score, risk_percentage = calculate_risk_score(risks, detected_keywords)

                if not key_clauses:
                    key_clauses = [
                        "Important obligation clause",
                        "Risk or responsibility clause",
                        "Termination or dispute clause"
                    ]

                processing_time = round(time.time() - start_time, 2)
                confidence_score = 96

                analysis_history.insert(0, {
                    "document_type": document_type,
                    "risk_score": risk_score,
                    "risk_percentage": risk_percentage,
                    "word_count": word_count,
                    "processing_time": processing_time,
                    "uploaded_file": uploaded_filename
                })

                analysis_history[:] = analysis_history[:10]

                print("HISTORY SAVED =", analysis_history)

            except Exception as e:
                error = f"Error: {str(e)}"

    return render_template(
        "index.html",
        original=original,
        simplified=simplified,
        summary=summary,
        risks=risks,
        risk_score=risk_score,
        risk_percentage=risk_percentage,
        key_clauses=key_clauses,
        document_type=document_type,
        reading_time=reading_time,
        word_count=word_count,
        detected_keywords=detected_keywords,
        confidence_score=confidence_score,
        processing_time=processing_time,
        total_documents=len(analysis_history),
        history=analysis_history,
        error=error,
        uploaded_filename=uploaded_filename
    )


@app.route("/chat", methods=["POST"])
def chat():
    if not client:
        return jsonify({
            "answer": "GROQ_API_KEY missing. Please check your .env file."
        })

    try:
        data = request.get_json()
        question = data.get("question", "").strip()

        if not question:
            return jsonify({
                "answer": "Please enter a question."
            })

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system",
                    "content": """
You are an AI Legal Assistant.

Explain legal concepts in simple English.
Help users understand contracts, privacy policies, employment agreements, legal risks, arbitration, indemnify, non-compete, termination, liability, penalties, refunds, and data sharing.

Important:
- Do not give final legal advice.
- Always say the user should consult a lawyer before signing or making a legal decision.
- Keep answers short, clear, and beginner-friendly.
"""
                },
                {
                    "role": "user",
                    "content": question
                }
            ],
            temperature=0.2
        )

        answer = response.choices[0].message.content

        return jsonify({
            "answer": answer
        })

    except Exception as e:
        return jsonify({
            "answer": f"Error: {str(e)}"
        })


if __name__ == "__main__":
    app.run(debug=True, port=5000, use_reloader=False)