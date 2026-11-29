# SmartTrip AI — Agentic Travel Planning Assistant

An LLM-powered travel planning proof of concept that uses Groq function calling and Python-based constraint validation to create budget-aware sample travel plans.

## 1. Project Overview

SmartTrip AI is an agentic AI application that understands travel requirements expressed in natural language, extracts structured trip information, and invokes Python tools to calculate and validate a sample travel budget.

When the initial plan exceeds the user's budget, the Python planner searches alternative cost combinations and selects a feasible option.

**Core objective:** Demonstrate how an LLM can coordinate deterministic Python tools to solve a constraint-based planning problem.

## 2. Key Features

- Natural-language travel requirement extraction using an LLM.
- Groq API integration.
- Function calling / tool calling.
- Structured trip details: origin, destinations, travellers, budget and dates.
- Input validation.
- Per-person and total group budget calculation.
- Budget constraint validation.
- Automatic alternative selection when the initial plan exceeds the budget.
- Bounded agent tool-calling loop.
- Human-readable final responses.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application and planning logic |
| Groq API | LLM inference |
| GPT-OSS 20B | Language model used by the application |
| Groq Tool Calling | LLM-to-Python function invocation |
| python-dotenv | Secure environment variable loading |
| itertools.product | Generate cost combinations |

## 4. Project Workflow

1. User enters travel requirements in natural language.
2. The LLM interprets the request and extracts the required details.
3. The LLM selects the `run_trip_planner` tool.
4. Python validates the extracted information.
5. Python calculates the total group budget.
6. The initial sample plan is checked against the budget.
7. If the initial plan exceeds the budget, alternative combinations are evaluated.
8. The selected plan and validation result are returned to the LLM.
9. The LLM generates a readable response for the user.

## 5. Architecture

```text
User
  |
  v
Groq LLM
  |
  v
Requirement Extraction
  |
  v
Tool Selection
  |
  v
run_trip_planner()
  |
  v
Python Validation
  |
  v
Budget Calculation
  |
  v
Constraint Validation
  |
  +------ Budget satisfied ------+
  |                              |
  |                         Return plan
  |
  +------ Budget exceeded -------+
                 |
                 v
          Alternative Search
                 |
                 v
          Select Feasible Plan
                 |
                 v
          Return Tool Result
                 |
                 v
              Groq LLM
                 |
                 v
           Final Response
```

## 6. Example Demonstration

**Example user request:**

Plan a trip from Bengaluru to Mysore, Wayanad and Coonoor for 4 travellers. Our budget is ₹4,250 per person. We will depart on 2026-12-11 and return on 2026-12-16.

**Expected budget calculation:**

<img width="524" height="172" alt="image" src="https://github.com/user-attachments/assets/4f72bb88-003c-4f3a-932e-da5a50fe2ab6" />
<img width="508" height="433" alt="image" src="https://github.com/user-attachments/assets/4da3d66e-1e78-4ab3-a707-06fe8e6688ba" />
<img width="523" height="103" alt="image" src="https://github.com/user-attachments/assets/90b64a7e-0f51-402e-9475-7112a0146fbd" />
<img width="518" height="247" alt="image" src="https://github.com/user-attachments/assets/5a89078f-849a-43a3-b9f1-264ec8b7461b" />


## 7. Installation and Setup

### Step 1: Clone the repository

```bash
git clone [YOUR_GITHUB_REPOSITORY_URL](https://github.com/AayuCoder-coding/SmartTrip_AI.git)
cd SmartTrip_AI
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Configure the API key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_actual_groq_api_key
```

Get an API key from the Groq developer platform.

### Step 5: Run the application

```bash
python main.py
```

Enter your travel requirements in natural language.

## 8. Important Implementation Notes

- The LLM handles natural-language understanding and tool selection.
- Python handles deterministic calculations and budget validation.
- The planner uses a bounded tool-calling loop.
- The current cost options are illustrative sample values.
- The application does not currently retrieve live hotel or transport prices.
- It does not perform real bookings or payments.

## 9. Future Enhancements

- Dynamic cost calculation based on travellers and trip duration.
- Destination-aware itinerary planning.
- Real-time route and weather API integration.
- Hotel and transport data integration.
- LangGraph-based agent workflow.
- Streamlit user interface.
- More advanced multi-constraint optimization.

## 10. Learning Objective

This project demonstrates the practical integration of Generative AI and Agentic AI concepts, particularly LLM-based tool calling, deterministic Python execution, constraint validation and automated replanning.
