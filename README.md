# 🏨 StayGate: AI Concierge Agent for Hotel Bookings

*Book hotel rooms through conversation, with a human approving every booking.*

StayGate is an AI-powered hotel concierge chatbot. It uses intelligent agents and tool calling to manage room availability, reservations, cancellations, check-ins, and refund requests through natural language conversations.

## Overview

StayGate lets guests talk to a conversational assistant instead of navigating separate booking screens. They can browse hotels and rooms, check availability, make a booking, cancel it, check in, or request a refund, all from one chat.

The project shows how AI agents, workflow orchestration, and external tool integration can work together to automate real-world hotel operations while keeping important decisions under human supervision. Before any booking is confirmed, it passes through a human approval gate, where it can be approved, edited, or rejected.

## ✨ Key Features

* **Hotel Room Discovery:** View available hotels, room types, pricing, and room inventory.
* **Room Availability:** Check room availability before making a reservation.
* **Booking Management:** Create reservations by providing guest details, room type, and check-in/check-out dates.
* **Booking Cancellation:** Cancel existing reservations.
* **Check-in Management:** Handle guest check-in operations.
* **Refund Management:** Process refund requests within predefined refund limits.
* **Human-in-the-Loop (HITL):** Review, approve, edit, or reject booking requests before they are confirmed.
* **MCP Tool Integration:** Connect AI agents to backend hotel operations using the Model Context Protocol.
* **Conversation Checkpointing:** Keep conversation state using SQLite-based LangGraph checkpointing.
* **LLM Monitoring:** Trace and monitor agent runs with Langfuse.

## 🛠️ Built With

* [Python](https://www.python.org/)
* [Streamlit](https://streamlit.io/) - Interactive chatbot interface
* [LangGraph](https://www.langchain.com/langgraph) - Agent workflow orchestration
* [LangChain](https://www.langchain.com/) - LLM and tool integration
* [Groq](https://groq.com/) - Large Language Model inference
* [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) - Backend tool integration
* [FastMCP](https://gofastmcp.com/) - MCP server implementation
* [SQLite](https://www.sqlite.org/) - Database and conversation checkpoint storage
* [Langfuse](https://langfuse.com/) - LLM observability and tracing

## 📁 Project Structure

```text
StayGate/
├── agent/          # LangGraph agent, LLM setup, state, and system prompt
├── backend/        # MCP server, database, middleware (HITL), and hotel tools
├── frontend/       # Streamlit chat interface (app.py)
├── mcp_client/     # MCP client used by the agent
├── monitoring/     # Langfuse tracing and configuration
└── requirements.txt
```

## 🚀 Getting Started

Follow these steps to set up the project locally.

### Prerequisites

Make sure you have the following:

* Python 3
* pip
* Git
* A Groq API key
* A Langfuse account and credentials (for monitoring)

### Installation

1. **Clone the repository:**

   ```bash
   git clone https://github.com/Monika-023/StayGate_AI_Concierge_Agent_For_Hotel_Bookings.git
   cd StayGate_AI_Concierge_Agent_For_Hotel_Bookings
   ```

2. **Create a virtual environment:**

   ```bash
   python -m venv .venv
   ```

   Activate it on Windows:

   ```bash
   .venv\Scripts\activate
   ```

3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**

   Create a `.env` file in the root directory and add your API credentials:

   ```env
   GROQ_API_KEY=your_groq_api_key
   GROQ_MODEL=openai/gpt-oss-20b

   LANGFUSE_PUBLIC_KEY=your_langfuse_public_key
   LANGFUSE_SECRET_KEY=your_langfuse_secret_key
   LANGFUSE_HOST=your_langfuse_host
   ```

   Keep your `.env` file private. Never upload API keys or secret credentials to GitHub.

## 💻 Usage

1. Activate your virtual environment.
2. Make sure your `.env` file contains the required credentials.
3. Start the Streamlit application:

   ```bash
   streamlit run frontend/app.py
   ```

4. Open the local URL shown in your terminal.
5. Start chatting with StayGate.

**Example conversation:**

```text
User: Show me the available hotels.

User: What room types are available?

User: Check availability for a Deluxe room.

User: I want to book a Deluxe room for 2 nights.

Assistant: Please review your booking details.

User: Approve booking.
```

The Human-in-the-Loop workflow lets you review the booking details and approve, edit, or reject the booking before it is executed.

## 🤝 Contributing

Contributions are welcome! To contribute:

1. Fork the project.
2. Create a feature branch (`git checkout -b feature/AmazingFeature`).
3. Commit your changes (`git commit -m 'Add AmazingFeature'`).
4. Push to the branch (`git push origin feature/AmazingFeature`).
5. Open a Pull Request.

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information
## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.
