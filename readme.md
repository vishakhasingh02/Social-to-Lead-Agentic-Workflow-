AutoStream -- Social-to-Lead Agentic Workflow
============================================

This repository contains a Conversational AI Agent built as part of the **Machine Learning Intern Assignment** for **ServiceHive (Inflx)**.\
The agent simulates a social-media-facing AI assistant for a fictional SaaS product, **AutoStream**, which provides automated video editing tools for content creators.

The system goes beyond a simple chatbot by identifying user intent, answering questions using a knowledge base, detecting high-intent leads, and triggering backend actions for lead capture.

* * * * *

Features
--------

-   Intent classification (greeting, inquiry, high-intent)

-   RAG-based knowledge retrieval from a local knowledge base

-   Multi-turn conversation memory

-   Safe, conditional lead capture tool execution

-   Clean chat interface using Chainlit

-   Modular, production-style codebase using LangGraph

* * * * *

Tech Stack
----------

-   Python 3.9+

-   LangGraph (agent workflow)

-   LangChain

-   Groq LLM (LLaMA 3.1)

-   Chainlit (chat interface)

* * * * *

How to Run the Project Locally
------------------------------

### 1\. Clone the Repository

`git clone https://github.com/vishakhasingh02/Social-to-Lead-Agentic-Workflow-`

`Social-to-Lead-Agentic-Workflow-`

### 2\. Create and Activate Virtual Environment

`python -m venv venv`

**Windows**

`venv\Scripts\activate`

**macOS / Linux**

`source venv/bin/activate`

### 3\. Install Dependencies

`pip install -r requirements.txt`

### 4\. Configure Environment Variables

Create a `.env` file in the root directory:

`GROQ_API_KEY=your_groq_api_key_here`

### 5\. Run the Application

`chainlit run app.py`

Open the browser at:

`http://localhost:8000`

* * * * *

Architecture Explanation (≈200 words)
-------------------------------------

This project uses **LangGraph** to model the agent as a structured, state-driven workflow rather than a linear chatbot. LangGraph was chosen because it allows explicit control over decision-making steps such as intent classification, knowledge retrieval, and tool execution, which aligns closely with real-world agentic system design. Compared to monolithic prompt-based approaches, LangGraph provides clarity, safety, and extensibility.

Each user message triggers a single LangGraph execution. The graph consists of distinct nodes for intent detection, RAG-based response generation, and lead qualification. Routing logic determines which node executes based on the detected intent. This design avoids infinite loops while keeping the agent deterministic and easy to debug.

State is managed using a shared `AgentState` object, which stores intent, user details (name, email, platform), and other contextual information. This state is persisted across conversation turns using Chainlit's session management. On each new user message, the existing state is retrieved, passed into LangGraph, updated, and stored back into the session. This approach satisfies the requirement for memory across 5--6 conversation turns while keeping LangGraph focused on single-turn reasoning and Chainlit responsible for conversation-level memory.

* * * * *

WhatsApp Deployment via Webhooks
--------------------------------

To deploy this agent on WhatsApp, the system would integrate with the **WhatsApp Business API** (or a provider like Twilio). Incoming WhatsApp messages would be delivered to a backend server through a webhook. The webhook handler would extract the user message, retrieve the corresponding session state (mapped using the WhatsApp user ID), and pass the message and state into the LangGraph agent. The agent's response would then be sent back to the user using the WhatsApp API. Lead capture events could be logged to a database or CRM system. This architecture allows the same agent logic to be reused across channels without modification.