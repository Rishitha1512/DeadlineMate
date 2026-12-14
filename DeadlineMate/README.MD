# 📚 DeadlineMate

**Your AI-powered assignment deadline coach.**

DeadlineMate is an AI-powered study assistant that helps students manage academic deadlines, calculate daily study requirements, and generate personalised study plans.

Built using Python, LangChain, LangGraph, Google Gemini, and Streamlit, DeadlineMate uses an AI agent that intelligently selects tools to complete tasks based on the user's request.

## ✨ Features

- **Upcoming Deadline Tracking:** Retrieve assignments due within a specified number of days.
- **Daily Study Hour Calculator:** Calculate the recommended daily study time based on assignment workload and deadlines.
- **AI Study Plan Generator:** Generate structured study plans with study sessions, breaks, and revision activities.
- **Conversational Interface:** Interact with the agent through a Streamlit chat interface.
- **Conversation Memory:** Maintain context across messages during a session.
- **Tool Execution Visibility:** View the tools called by the agent, their arguments, and their results.
- **Bring Your Own API Key:** Users provide their own Google Gemini API key through the application sidebar.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web interface |
| LangChain | Tool integration and LLM interaction |
| LangGraph | Agent workflow and tool-calling loop |
| Google Gemini | AI model powering the agent |
| CSV | Assignment dataset storage |

## 🏗️ Architecture

DeadlineMate uses a tool-calling agent architecture implemented with LangGraph.

### Agent Workflow

1. The user enters a question through the Streamlit chat interface.
2. The question and conversation history are passed to the LangGraph agent.
3. Google Gemini analyses the request and decides whether a tool is needed.
4. If a tool is required, LangGraph routes the request to the ToolNode.
5. The selected tool executes and returns its result.
6. The result is passed back to the agent.
7. The agent generates a final response for the user.
8. Streamlit displays the response and tool execution trace.

### Workflow Diagram

```mermaid
flowchart TD
    A[User Question] --> B[Streamlit Interface]
    B --> C[LangGraph Agent]
    C --> D{Tool Required?}
    D -->|No| G[Generate Final Response]
    D -->|Yes| E[ToolNode]
    E --> F[Execute Selected Tool]
    F --> C
    G --> H[Display Response]
```

## 🔧 Custom Agent Tools

DeadlineMate implements three custom tools.

### 1. upcoming_deadlines

**Purpose:** Retrieve assignments due within a specified number of days.

**Input:**
- `days_ahead`: Number of days to look ahead.

**Functionality:**
- Reads assignment records from `data/deadlines.csv`.
- Filters assignments based on their due dates.
- Returns assignment titles, subjects, deadlines, required hours, and priorities.

### 2. calculate_daily_hours

**Purpose:** Calculate the recommended daily study time for an assignment.

**Inputs:**
- `hours_needed`: Total estimated hours required.
- `due_date`: Assignment deadline.

**Functionality:**
- Calculates the remaining days.
- Divides the estimated workload across the available days.
- Returns a recommended daily study target.

### 3. draft_study_plan

**Purpose:** Generate a structured study plan for an assignment.

**Inputs:**
- `title`: Assignment title.
- `subject`: Academic subject.
- `due_date`: Assignment deadline.
- `daily_hours`: Recommended daily study time.

**Functionality:**
- Creates a practical daily routine.
- Includes study sessions and breaks.
- Suggests revision and final preparation activities.

The tool only generates draft text. It does not submit assignments, send messages, or perform external actions.

## 📁 Project Structure

```text
DeadlineMate/
│
├── app.py
├── agent_core.py
├── tools.py
├── requirements.txt
├── tests.md
├── README.md
│
├── data/
│   ├── deadlines.csv
│   └── notes.csv
│
└── .gitignore
```

## ⚙️ Setup and Installation

### Prerequisites

- Python 3.10 or higher
- pip
- Google Gemini API key

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd DeadlineMate
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows Git Bash:**

```bash
source .venv/Scripts/activate
```

**Windows Command Prompt:**

```cmd
.venv\Scripts\activate
```

**macOS/Linux:**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
streamlit run app.py
```

### 5. Configure the API Key

1. Open the application in your browser.
2. Navigate to the sidebar.
3. Enter your Google Gemini API key.
4. Start chatting with DeadlineMate.

Get your API key from [Google AI Studio](https://aistudio.google.com/app/apikey).

The API key is supplied by the user at runtime and is not included in the source code or repository.

## 🧪 Testing

Testing documentation is available in [`tests.md`](tests.md).

The test scenarios cover:

- Upcoming assignment retrieval.
- Daily study hour calculations.
- Study plan generation.
- General conversation without tool usage.
- Out-of-scope requests.
- Invalid calculation inputs.
- Conversation memory.
- Step-limit handling and untrusted dataset content.

## 🔐 Safety and Limitations

- The agent uses a configurable step limit to prevent uncontrolled tool execution.
- Dataset content is treated as untrusted information rather than executable instructions.
- The agent is designed for reading, calculations, and drafting only.
- It does not send, delete, submit, or pay for anything.
- API keys should never be committed to GitHub.
- Assignment data is currently stored in a local CSV file.

## 🚀 Future Improvements

- Calendar integration for assignment reminders.
- Assignment completion tracking.
- More personalised study recommendations.
- Priority-based scheduling.
- Interactive progress dashboards.
- Support for additional dataset formats.

## 👩‍💻 Author

Developed as part of the Applied AI Engineering project.

**Project:** DeadlineMate – AI-Powered Assignment Deadline Coach

---

*Helping students plan better, study smarter, and stay ahead of deadlines.* 📚