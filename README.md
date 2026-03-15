# CryptoChat-Py: A Secure Messaging Experiment

A lightweight, backend-oriented chat application developed in **Python**, designed with a focus on secure message persistence, cryptographic experiments, and clean code practices.

## 🧪 The Experiment
This project serves as a practical experiment in combining **NoSQL databases (MongoDB)** with **custom cryptographic implementations**. Unlike standard chat apps, it focuses on the logic of key derivation and stream ciphers to protect message content at rest.

### Key Technical Objectives:
1.  **Key Derivation**: Using `bcrypt`'s KDF (Key Derivation Function) with unique salts to transform simple user passwords into strong 256-bit cryptographic keys.
2.  **XOR Stream Cipher**: A custom encryption layer using bitwise XOR operations, optimized with Python's `itertools.cycle` for efficient processing.
3.  **NoSQL Persistence**: Managing unstructured message data and user profiles using MongoDB.

## 🚀 Features
*   **Encrypted Storage**: Messages are stored as `Binary` blobs in MongoDB, unreadable without the correct derived key.
*   **Secure Config**: Sensitive data (MongoDB URIs, API keys) is managed via environment variables (`.env`).
*   **Clean Architecture**: Modular design with full type hints, docstrings, and context-managed database connections.

## 🛠️ Technology Stack
*   **Language**: Python 3
*   **Database**: MongoDB (Atlas)
*   **Libraries**: 
    *   `pymongo`: Database interaction.
    *   `bcrypt`: Key derivation and hashing.
    *   `python-dotenv`: Environment variable management.

## 📋 Installation & Setup

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/Tiroleza/cryptochat-py.git
    cd cryptochat-py
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure environment variables**:
    Create a `.env` file in the root directory:
    ```env
    MONGODB_URI="your_mongodb_connection_string"
    CRIPTO_KEY="your_experimental_default_key"
    ```

4.  **Run the application**:
    ```bash
    python main.py
    ```

## 🔐 Security Warning
This project is an **educational experiment**. While it implements strong key derivation (bcrypt), the XOR cipher is a primitive encryption method and should not be used for production-grade security without a formal cryptographic review.

---
Developed as a study in Python backend development and data security.
