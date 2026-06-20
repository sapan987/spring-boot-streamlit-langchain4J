# Intelligent Java DevOps & System Monitoring Agent

A modern, full-stack AI orchestration platform that gives an LLM (Large Language Model) native "hands" to safely execute system utilities on a host machine. 

Instead of a passive document reader (RAG), this application leverages **Agentic Tool Calling (Function Calling)** to connect a fast, server-side Python user interface with an industrial-strength, enterprise Java backend context container.

---

## Architecture Design & Data Flow

1. **User Request**: The user asks a question in Streamlit (e.g., *"What is my current CPU usage?"*).
2. **Server-to-Server Bridge**: Streamlit packages the query into JSON and makes a direct HTTP POST call to Spring Boot. Because this is backend-to-backend traffic, traditional browser **CORS security constraints are completely bypassed**.
3. **Dynamic Proxy Routing**: The request lands on the `ChatController`, which passes it to the pre-compiled LangChain4j `@AiService` bean proxy.
4. **Intelligent Intent Evaluation**: The proxy wraps the question with the system tool metadata schemas and queries Mistral. Mistral determines it cannot answer from memory and returns a structural command execution packet: `call: getCpuUsage()`.
5. **Native Execution Loop**: The LangChain4j proxy blocks the LLM pipeline, drops back down into native Java bytecode, and triggers your system hardware beans. 
6. **Polished Synthesis**: The tool return value (e.g., `12.5`) is attached to a `ChatMemory` state component and sent back to Mistral, which synthesizes a natural response string that returns cleanly to your Streamlit screen.


## Tech Stack & Core Libraries

* **Frontend Dashboard Layout:** Python 3.x, Streamlit (`st.chat_message`, `st.session_state`)
* **Core Application Platform:** Java 17+, Spring Boot 3.x
* **AI Orchestration Framework:** LangChain4j 0.33.0+
* **LLM Foundation Model:** Mistral AI (`mistral-small-latest` via cloud connection)
* **Build Automation Tool:** Apache Maven

## Setup & Execution Guide

### Prerequisites
* Ensure you have an active API Key from the **Mistral AI Developer Console**.
* Install Java 17 (or newer) and Python 3.8+.

### Backend Installation (Spring Boot)
1. Inject your API key directly into your operating system shell environment variables profile:
   ```bash
   # Linux/macOS
   export MISTRAL_API_KEY="your_api_key_here"
   
   # Windows (PowerShell)
   \$env:MISTRAL_API_KEY="your_api_key_here"
   ```
2. Build your Maven dependency tree target package structure:
   ```bash
   mvn clean compile
   ```
3. Run the Spring Application class. The runtime embedded server will map routes and announce initialization on port `8080`.

### Frontend Installation (Streamlit)
1. Open a separate terminal terminal workspace layout window and verify you have the `requests` and `streamlit` Python libraries installed:
   ```bash
   pip install streamlit requests
   
   2. Spin up your interactive monitoring web layout dashboard:
   ```bash
   streamlit run app.py
   ```
3. Your browser will automatically open `http://localhost:8501`. Type a query like *"Check my host computer's CPU storage metrics"* to observe the native execution cycle!