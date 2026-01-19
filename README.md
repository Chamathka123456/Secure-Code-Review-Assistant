# 🔐 Secure Code Review Assistant

A lightweight **DevSecOps-focused API** that helps developers identify common security issues in source code *before* deployment.
Built for **developers**, **security engineers**, and **security-aware teams** who want to shift security left.

---

## 🚀 Overview

Secure Code Review Assistant is a static code analysis tool designed to automatically detect **insecure coding patterns** such as:

* Dangerous function usage
* Hardcoded secrets
* Debug configurations left enabled
* Poor security hygiene in application code

This project demonstrates how **security can be embedded directly into the development lifecycle**, not added as an afterthought.

---

## 🎯 Key Features

* 🔍 Static analysis of source code
* ⚠️ Detects high-risk coding patterns
* 🧩 Easy-to-extend rule engine
* 🛠 Developer-friendly REST API
* 🌍 Cross-platform (Windows, Linux, Kali, Termux)

---

## 🧠 Why This Project Matters

Many real-world breaches happen due to:

* Hardcoded credentials
* Unsafe functions like `eval()`
* Debug modes enabled in production

This tool helps developers **catch these issues early**, aligning with **Secure SDLC** and **DevSecOps best practices**.

---

## 🛠 Tech Stack

* **Python**
* **FastAPI**
* **Uvicorn**
* Rule-based static analysis

---

## 📁 Project Structure

```
Secure-Code-Review-Assistant/
│
├── app/
│   ├── main.py          # API entry point
│   ├── reviewer.py      # Security rule engine
│
├── requirements.txt
├── README.md
```

---

## ▶️ Getting Started

### 1️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 2️⃣ Run the Application

```bash
uvicorn app.main:app --reload
```

### 3️⃣ Open API Docs

```
http://127.0.0.1:8000/docs
```

---

## 📡 Example Usage

Send a POST request to `/review` with source code:

```json
{
  "code": "password = 'admin123'\neval(user_input)"
}
```

### Sample Response

```json
{
  "issues": [
    "Dangerous use of eval() detected",
    "Possible hardcoded password found"
  ],
  "total_issues": 2,
  "status": "needs_review"
}
```

---

## 🔒 Security Philosophy

This project is:

* ✅ Defensive & ethical
* ✅ Designed for education and secure development
* ❌ Not an exploitation or offensive hacking tool

---

## 🧩 Future Enhancements

* AI-powered vulnerability detection
* OWASP Top 10 mapping
* GitHub Actions integration
* Multi-language support

---

## 👨‍💻 Author

**Chamathka Prabhashana**
Cybersecurity & Software Development Enthusiast

---

## ⭐ License

This project is open-source and intended for educational and professional use.


