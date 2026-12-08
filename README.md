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
* **Docker Support:** Run the complete application inside a Docker container with persistent SQLite storage.

## 🛠️ Built With

* [Python](https://www.python.org/)
* [Streamlit](https://streamlit.io/) - Interactive chatbot interface
* [LangGraph](https://www.langchain.com/langgraph) - Agent workflow orchestration
* [LangChain](https://www.langchain.com/) - LLM and tool integration
* [Groq](https://groq.com/) - Large Language Model inference
* [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) - Backend tool integration
* [FastMCP](https://gofastmcp.com/) - MCP server implementation
* [SQLite](https://www.sqlite.org/) - Database and conversation checkpoint storage
* [Langfuse](https://langfuse.com/) - LL observability and tracing

## 📁 Project Structure

```text
## 📁 Project Structure

```text
StayGate/
├── agent/                  # LangGraph agent, LLM setup, state, and system prompt
├── backend/
│   ├── database/           # SQLite database connections and models
│   ├── middleware/         # Human-in-the-Loop workflow
│   ├── tools/              # Hotel operations and booking tools
│   ├── server.py           # MCP server
│   └── mcp_server.py       # MCP server implementation
├── frontend/
│   └── app.py              # Streamlit chatbot interface
├── mcp_client/             # MCP client for connecting agent to backend tools
├── monitoring/             # Langfuse tracing and configuration
├── data/                   # SQLite database and checkpoint files
├── .dockerignore           # Files excluded from Docker build context
├── .gitignore              # Files excluded from Git
├── Dockerfile              # Docker image configuration
├── docker-compose.yml      # Docker container configuration
├── requirements.txt        # Python dependencies
└── README.md
```

## 🚀 Getting Started

StayGate can be run locally using Python or inside a Docker container.

### Prerequisites

- Python 3.12 (recommended for the Docker environment)
- pip
- Git
- Docker Desktop (for Docker execution)
- A Groq API key
- Langfuse credentials (optional, for monitoring)

### Option 1: Run Locally Using Python

**1. Clone the repository**

```bash
git clone https://github.com/Monika-023/StayGate_AI_Concierge_Agent_For_Hotel_Bookings.git

cd StayGate_AI_Concierge_Agent_For_Hotel_Bookings
```

**2. Create a virtual environment**

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure environment variables**

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b

LANGFUSE_PUBLIC_KEY=your_langfuse_public_key
LANGFUSE_SECRET_KEY=your_langfuse_secret_key
LANGFUSE_HOST=your_langfuse_host
```

Never upload your `.env` file or API credentials to GitHub.

**5. Start the application**

```bash
streamlit run frontend/app.py
```

Open the local URL displayed in your terminal.

The MCP server is started automatically by the MCP client when required. You do not need to start it separately.

### Option 2: Run Using Docker

**1. Install and start Docker Desktop**

Make sure Docker Desktop is running.

**2. Configure environment variables**

Ensure your `.env` file exists in the project root and contains the required API credentials.

**3. Build and start the application**

From the project root, run:

```bash
docker compose up -d --build
```

This builds the Docker image and starts the application container.

**4. Access the chatbot**

Open:

```text
http://localhost:8501
```

**5. Useful Docker commands**

Stop the application:

```bash
docker compose down
```

Start the application:

```bash
docker compose up -d
```

View application logs:

```bash
docker compose logs -f
```

Check running containers:

```bash
docker ps
```

### Database Persistence

StayGate uses SQLite for hotel operations and LangGraph conversation checkpointing.

The project's `data` directory is mounted into the Docker container using a Docker Compose volume mapping:

```yaml
volumes:
  - ./data:/data
```

This keeps database files on the host machine, so data is preserved when the container is stopped or restarted.
```

## 🚀 Getting Started

Follow these steps to set up the project locally.

### Prerequisites

Make sure you have the following:

* Python 3
* pip
* Git
* Docker Desktop (for Docker execution)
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

5. **Start the backend MCP server:**

   The backend MCP server is located at backend/server.py.

      python backend/server.py

   The MCP server uses STDIO transport and is normally launched automatically by the MCP client when the chatbot needs its tools. Therefore, you do not need to run this command separately during normal application execution. It is included for standalone testing or debugging.
6. **Start the frontend application**

   streamlit run frontend/app.py

   Open the local URL displayed in your terminal and start chatting with StayGate.

**Option 2: Run Using Docker**

   **1. Start Docker Desktop**

   Make sure Docker Desktop is running.

   **2. Configure environment variables**

   Ensure your .env file exists in the project root and contains your required API credentials.

   **3. Build and start the application**

   docker compose up -d --build

   Docker starts the Streamlit frontend, and the MCP server is launched automatically by the MCP client when required.

   **4. Access the chatbot**

   Open:

   http://localhost:8501

   **5. Useful Docker commands**

   Stop the application:

   docker compose down

   Start the application:

   docker compose up -d

   View application logs:

   docker compose logs -f

   Check running containers:

   docker ps

**Database Persistence**

   StayGate uses SQLite for hotel operations and LangGraph conversation checkpointing.

   The project's data directory is mounted into the Docker container:

   volumes:
   - ./data:/data

   This ensures that hotel records, bookings, and conversation checkpoints persist across container restarts.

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

<<<<<<< HEAD
Distributed under the MIT License. See `LICENSE` for more information

=======
Distributed under the MIT License. See `LICENSE` for more information.
>>>>>>> 3be9a29 (Add Docker support and update project documentation)
