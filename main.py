import os
import json
from datetime import datetime
from itertools import product

from dotenv import load_dotenv
from groq import Groq


# ============================================================
# 1. GROQ API CONFIGURATION
# ============================================================

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

client = Groq(api_key=api_key)

MODEL = "openai/gpt-oss-20b"

MAX_TOOL_ITERATIONS = 5

# ============================================================
# 2. INPUT VALIDATION
# ============================================================

# Check whether all required fields are present

def validate_required_fields(arguments):

    required_fields = [
        "origin",
        "destinations",
        "travellers",
        "budget_per_person",
        "departure_date",
        "return_date"
    ]

    for field in required_fields:
        if field not in arguments:
            raise ValueError(f"Missing required field: {field}")


# Validate origin and destinations

def validate_destinations(origin, destinations):

    origin = str(origin).strip()

    if not origin:
        raise ValueError("Origin cannot be empty")

    if not isinstance(destinations, list) or not destinations:
        raise ValueError("At least one destination is required")

    destinations = [str(place).strip() for place in destinations]

    if any(not place for place in destinations):
        raise ValueError("Destination names cannot be empty")

    if len(destinations) != len(set(destinations)):
        raise ValueError("Duplicate destinations are not allowed")

    if origin.lower() in [place.lower() for place in destinations]:
        raise ValueError("Origin cannot also be a destination")

    return origin, destinations


# Validate number of travellers

def validate_travellers(travellers):

    if isinstance(travellers, bool) or not isinstance(travellers, int):
        raise ValueError("Number of travellers must be an integer")

    if not 1 <= travellers <= 20:
        raise ValueError("Travellers must be between 1 and 20")

    return travellers


# Validate budget

def validate_budget_per_person(budget_per_person):

    if isinstance(budget_per_person, bool):
        raise ValueError("Budget must be a positive number")

    try:
        budget_per_person = float(budget_per_person)

    except (TypeError, ValueError):
        raise ValueError("Budget per person must be a number")

    if budget_per_person <= 0:
        raise ValueError("Budget per person must be greater than zero")

    if budget_per_person > 10000000:
        raise ValueError("Budget per person is too high")

    return budget_per_person


# Validate departure and return dates

def validate_dates(departure_date, return_date):

    try:
        departure = datetime.strptime(departure_date, "%Y-%m-%d")
        returning = datetime.strptime(return_date, "%Y-%m-%d")

    except (TypeError, ValueError):
        raise ValueError("Dates must use YYYY-MM-DD format")

    if returning <= departure:
        raise ValueError("Return date must be after departure date")


# Main validation function

def validate_trip_details(arguments):

    validate_required_fields(arguments)

    origin, destinations = validate_destinations(
        arguments["origin"],
        arguments["destinations"]
    )

    travellers = validate_travellers(
        arguments["travellers"]
    )

    budget_per_person = validate_budget_per_person(
        arguments["budget_per_person"]
    )

    departure_date = arguments["departure_date"]
    return_date = arguments["return_date"]

    validate_dates(departure_date, return_date)

    return {
        "origin": origin,
        "destinations": destinations,
        "travellers": travellers,
        "budget_per_person": budget_per_person,
        "total_budget": budget_per_person * travellers,
        "departure_date": departure_date,
        "return_date": return_date
    }


# ============================================================
# 3. INITIAL TRIP PLAN
# ============================================================

def create_initial_plan():

    plan = {
        "hotel": 8000,
        "transport": 8000,
        "food": 4000,
        "activities": 3000
    }

    return plan


# ============================================================
# 4. CALCULATE TOTAL COST
# ============================================================

def calculate_budget(plan):

    total = (
        plan["hotel"]
        + plan["transport"]
        + plan["food"]
        + plan["activities"]
    )

    return total


# ============================================================
# 5. VALIDATE BUDGET
# ============================================================

def validate_budget(total, budget):

    if total <= budget:

        return {
            "valid": True,
            "message": "Budget constraint satisfied"
        }

    return {
        "valid": False,
        "message": "Budget constraint violated"
    }


# ============================================================
# 6. REPLAN TRIP
# ============================================================

def replan_trip(budget):

    # Illustrative cost options, not live market prices.

    hotels = [8000, 6000, 5000]

    transport = [8000, 7000, 6000]

    food = [4000, 3500]

    activities = [3000, 2500]

    all_combinations = product(
        hotels,
        transport,
        food,
        activities
    )

    valid_plans = []

    for hotel, transport_cost, food_cost, activity_cost in all_combinations:

        plan = {
            "hotel": hotel,
            "transport": transport_cost,
            "food": food_cost,
            "activities": activity_cost
        }

        total = calculate_budget(plan)

        if total <= budget:

            valid_plans.append(plan)

    if not valid_plans:
        return None

    # Objective: choose the highest-cost feasible plan.
    # This uses as much of the available budget as possible.

    best_plan = max(
        valid_plans,
        key=calculate_budget
    )

    return best_plan


# ============================================================
# 7. MAIN TRIP PLANNER
# ============================================================

def run_trip_planner(
    origin,
    destinations,
    travellers,
    budget_per_person,
    departure_date,
    return_date
):

    arguments = {
        "origin": origin,
        "destinations": destinations,
        "travellers": travellers,
        "budget_per_person": budget_per_person,
        "departure_date": departure_date,
        "return_date": return_date
    }

    trip = validate_trip_details(arguments)

    total_budget = trip["total_budget"]

    initial_plan = create_initial_plan()

    initial_total = calculate_budget(initial_plan)

    initial_validation = validate_budget(
        initial_total,
        total_budget
    )

    if initial_validation["valid"]:

        final_plan = initial_plan

        replanning_performed = False

    else:

        final_plan = replan_trip(total_budget)

        replanning_performed = True

    if final_plan is None:

        return {
            "success": False,
            "trip_details": trip,
            "initial_plan": initial_plan,
            "initial_total": initial_total,
            "message": "No feasible plan found within the given budget."
        }

    final_total = calculate_budget(final_plan)

    final_validation = validate_budget(
        final_total,
        total_budget
    )

    return {
        "success": final_validation["valid"],
        "trip_details": trip,
        "initial_plan": initial_plan,
        "initial_total": initial_total,
        "final_plan": final_plan,
        "final_total": final_total,
        "remaining_budget": total_budget - final_total,
        "replanning_performed": replanning_performed,
        "validation": final_validation["message"],
        "data_note": (
            "All cost options are illustrative sample values, "
            "not live hotel or transport quotations."
        )
    }


# ============================================================
# 8. DEFINE TOOL FOR THE LLM
# ============================================================

tools = [
    {
        "type": "function",

        "function": {

            "name": "run_trip_planner",

            "description": (
                "Create a sample trip cost plan using the user's "
                "travel requirements. Calculate the total group budget "
                "from the per-person budget and number of travellers. "
                "Validate the budget and replan using available sample "
                "cost options when necessary. Call this tool when the "
                "user has provided all required trip details."
            ),

            "parameters": {

                "type": "object",

                "properties": {

                    "origin": {
                        "type": "string",
                        "description": "Starting city"
                    },

                    "destinations": {
                        "type": "array",
                        "items": {
                            "type": "string"
                        },
                        "description": "List of destination cities"
                    },

                    "travellers": {
                        "type": "integer",
                        "description": "Number of travellers"
                    },

                    "budget_per_person": {
                        "type": "number",
                        "description": "Budget per person in INR"
                    },

                    "departure_date": {
                        "type": "string",
                        "description": "Departure date in YYYY-MM-DD format"
                    },

                    "return_date": {
                        "type": "string",
                        "description": "Return date in YYYY-MM-DD format"
                    }

                },

                "required": [
                    "origin",
                    "destinations",
                    "travellers",
                    "budget_per_person",
                    "departure_date",
                    "return_date"
                ],

                "additionalProperties": False

            }
        }
    }
]


# ============================================================
# 9. SYSTEM PROMPT
# ============================================================

SYSTEM_PROMPT = """
You are SmartTrip, an AI travel planning assistant.

Your task is to understand the user's travel requirements.

You need the following information:

1. Origin city
2. Destination cities
3. Number of travellers
4. Budget per person in INR
5. Departure date
6. Return date

IMPORTANT RULES:

- Understand natural language.
- Extract the trip details accurately.
- Do not invent missing information.
- Ask the user for missing details.
- Do not assume that a group budget is a per-person budget.
- If the user gives a total group budget instead, ask for the
  per-person budget or clarify the number of travellers and
  the intended total budget before calling the tool.
- Use YYYY-MM-DD format for dates.
- When all required details are available, call run_trip_planner.
- Do not calculate the final budget yourself.
- Let the Python tool calculate and validate the budget.
- Explain that the tool uses illustrative sample cost options.
- Never claim that the tool checked real hotel prices,
  live transport availability, or actual bookings.
- Do not claim that a trip has been booked.

You can call the tool more than once if the user changes
their requirements. Always use the latest confirmed details.
"""


# ============================================================
# 10. TOOL EXECUTION
# ============================================================

def execute_tool(tool_name, arguments):

    if tool_name != "run_trip_planner":

        return {
            "success": False,
            "error": f"Unknown tool: {tool_name}"
        }

    try:

        result = run_trip_planner(
            origin=arguments["origin"],
            destinations=arguments["destinations"],
            travellers=arguments["travellers"],
            budget_per_person=arguments["budget_per_person"],
            departure_date=arguments["departure_date"],
            return_date=arguments["return_date"]
        )

        return result

    except (ValueError, KeyError, TypeError) as error:

        return {
            "success": False,
            "error": str(error)
        }


# ============================================================
# 11. AGENT LOOP
# ============================================================

def run_agent(user_input):

    messages = [

        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },

        {
            "role": "user",
            "content": user_input
        }

    ]

    for iteration in range(MAX_TOOL_ITERATIONS):

        print(f"\nAgent iteration: {iteration + 1}")

        try:

            response = client.chat.completions.create(

                model=MODEL,

                messages=messages,

                tools=tools,

                tool_choice="auto",

                max_completion_tokens=1000

            )

            assistant_message = response.choices[0].message

            # Save the assistant response in conversation history.

            messages.append(
                assistant_message.model_dump(exclude_none=True)
            )

            # ------------------------------------------------
            # Check whether the LLM requested a tool.
            # ------------------------------------------------

            if not assistant_message.tool_calls:

                print("\nSMARTTRIP RESPONSE:\n")

                print(assistant_message.content or "No response generated.")

                return

            # ------------------------------------------------
            # Execute every requested tool call.
            # ------------------------------------------------

            for tool_call in assistant_message.tool_calls:

                tool_name = tool_call.function.name

                print(f"\nTool selected by LLM: {tool_name}")

                try:

                    arguments = json.loads(
                        tool_call.function.arguments
                    )

                    print("\nTool arguments:")
                    print(json.dumps(arguments, indent=4))

                    result = execute_tool(
                        tool_name,
                        arguments
                    )

                except (json.JSONDecodeError, TypeError) as error:

                    result = {
                        "success": False,
                        "error": f"Invalid tool arguments: {error}"
                    }

                print("\nPython tool result:")

                print(json.dumps(result, indent=4))

                # ------------------------------------------------
                # Send the tool result back to the LLM.
                # ------------------------------------------------

                messages.append({

                    "role": "tool",

                    "tool_call_id": tool_call.id,

                    "content": json.dumps(result)

                })

        except Exception as error:

            print("\nAn error occurred while communicating with Groq:")

            print(str(error))

            return

    print(
        "\nThe agent reached its maximum tool-call iterations. "
        "Please try a simpler request."
    )


# ============================================================
# 12. MAIN PROGRAM
# ============================================================

if __name__ == "__main__":

    print("=" * 55)

    print("WELCOME TO SMARTTRIP - AI TRAVEL PLANNER")

    print("=" * 55)

    print(
        "\nTell me your travel requirements in normal language."
    )

    print(
        "\nExample:"
        "\nPlan a trip from Bengaluru to Mysore, Wayanad and Ooty "
        "for 4 travellers."
        "\nOur budget is 20000 rupees per person."
        "\nWe will depart on 2026-12-11 and return on 2026-12-16."
    )

    while True:

        user_input = input("\nYou: ").strip()

        if user_input.lower() in ["exit", "quit", "stop"]:

            print("\nThank you for using SmartTrip!")

            break

        if not user_input:

            print("Please enter your travel requirements.")

            continue

        run_agent(user_input)
