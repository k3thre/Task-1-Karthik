# DecodeLabs Rule-Based AI Engine

A lightweight, deterministic command-line chatbot built in Python. This project serves as **Project 1** for DecodeLabs, demonstrating foundational software engineering principles including continuous input loops, input sanitization, and constant-time dictionary lookups.

---

## 🚀 Features

* **Continuous Input Loop:** Runs indefinitely until explicitly terminated by the user.
* **Input Sanitization:** Automatically handles unexpected whitespace and case sensitivity variations to prevent broken lookups.
* **$O(1)$ Constant Time Lookup:** Utilizes a Python dictionary as a deterministic knowledge base for ultra-fast intent matching.
* **Secure Exit Strategy:** Provides a clean break kill-command (`exit`) to terminate the session safely.
* **Graceful Fallback:** Implements an atomic default response for unrecognized inputs, ensuring the application never crashes on unknown data.

---

## 🛠️ Architecture & Logic Flow

The chatbot operates on a strict deterministic pipeline:

1. **Capture:** Accepts raw string input from the user.
2. **Sanitize:** Strips leading/trailing whitespaces and converts the string to lowercase.
3. **Evaluate:** Evaluates if the command is a termination signal (`exit`).
4. **Lookup:** If not an exit signal, queries the predefined intent dictionary.
5. **Respond:** Returns the matching intent string or triggers the fallback rule.

---

## 📦 Getting Started

### Prerequisites
* Python 3.x installed on your system.

### Running the Chatbot
1. Clone this repository or download the `chatbot.py` file.
2. Open your terminal or command prompt.
3. Navigate to the directory containing the file and run:
   ```bash
   python chatbot.py
