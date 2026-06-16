# B2B Smart Retain: Universal Customer Intelligence

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![MySQL/MariaDB](https://img.shields.io/badge/MySQL_/_MariaDB-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![Groq](https://img.shields.io/badge/Groq_API-F55036?style=for-the-badge&logo=groq&logoColor=white)

B2B Smart Retain is an AI-driven Software as a Service (SaaS) prototype designed as a Decision Support System for Enterprise Account Managers. It digitizes the customer retention process by ingesting historical resolution data and utilizing a Retrieval-Augmented Generation (RAG) architecture to analyze current client feedback, proactively predicting churn risk.

## Core Functionalities

* **Universal Knowledge Ingestion:** Processes raw structural data (CSV) or relational database queries to instantly learn historical customer service patterns.
* **Proactive Churn Prediction:** Assigns a 1-10 risk score to clients based on sentiment and issue recurrence, shifting retention strategies from reactive to proactive.
* **AI-Orchestrated SOPs:** Utilizes the Llama 3.1 Large Language Model to generate mitigation recommendations that strictly adhere to the company's historical business rules.
* **Automated Data Cleaning:** Implements automated data sanitization to handle corrupt rows and formatting inconsistencies, ensuring reliable processing.

## Technology Stack

* **Frontend & Orchestration:** `Streamlit` for rapid web interface prototyping.
* **Data Engineering:** `Pandas` for structural data extraction and dataframe manipulation.
* **AI Engine:** `Groq API` (Llama-3.1-8b-instant model) for high-speed, low-latency text inference.
* **Database Architecture:** Schema designed for full compatibility with local RDBMS (`MariaDB` / `MySQL`) via `SQLAlchemy`.

## Local Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/ossa-dev/b2b_universal_intelligence.git