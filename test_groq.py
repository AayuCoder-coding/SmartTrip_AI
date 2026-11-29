# import os
# from dotenv import load_dotenv
# from groq import Groq

# load_dotenv()

# api_key = os.getenv("GROQ_API_KEY")

# if not api_key:
#     print("API key not found!")
# else:
#     client = Groq(api_key=api_key)

#     response = client.chat.completions.create(
#         model="openai/gpt-oss-20b",
#         messages=[
#             {"role": "user", "content": "Say hello in one sentence."}
#         ],
#         max_completion_tokens=100
#     )

#     print(response.choices[0].message.content)












# import os
# import json
# from itertools import product
# from dotenv import load_dotenv
# from groq import Groq


# # ==========================================
# # SMARTTRIP AI
# # LLM-Powered Constraint-Based Planning
# # ==========================================


# # 1. GROQ LLM CONNECTION

# load_dotenv()

# api_key = os.getenv("GROQ_API_KEY")

# if not api_key:
#     raise ValueError("GROQ_API_KEY not found in .env file")

# client = Groq(api_key=api_key)

# MODEL = "openai/gpt-oss-20b"


# # 2. INITIAL PLANNING TOOL

# def create_initial_plan():

#     print("\nCreating initial travel plan...")

#     plan = {
#         "hotel": 8000,
#         "transport": 8000,
#         "food": 4000,
#         "activities": 3000
#     }

#     return plan


# # 3. BUDGET CALCULATION TOOL

# def calculate_budget(plan):

#     total = (
#         plan["hotel"]
#         + plan["transport"]
#         + plan["food"]
#         + plan["activities"]
#     )

#     return total


# # 4. CONSTRAINT VALIDATION TOOL

# def validate_budget(total, budget):

#     if total <= budget:
#         return {
#             "valid": True,
#             "message": "Budget constraint satisfied"
#         }

#     return {
#         "valid": False,
#         "message": "Budget constraint violated"
#     }


# # 5. REPLANNING TOOL

# def replan_trip(budget):

#     print("\nSearching for alternative options...")

#     hotels = [8000, 6000, 5000]
#     transport = [8000, 7000, 6000]
#     food = [4000, 3500]
#     activities = [3000, 2500]

#     all_combinations = product(
#         hotels,
#         transport,
#         food,
#         activities
#     )

#     valid_plans = []

#     for hotel, transport_cost, food_cost, activity_cost in all_combinations:

#         plan = {
#             "hotel": hotel,
#             "transport": transport_cost,
#             "food": food_cost,
#             "activities": activity_cost
#         }

#         total = calculate_budget(plan)

#         if total <= budget:
#             valid_plans.append(plan)

#     if not valid_plans:
#         print("No feasible plan found within budget")
#         return None

#     best_plan = min(
#         valid_plans,
#         key=calculate_budget
#     )

#     print("Number of valid plans:", len(valid_plans))
#     print("Best alternative selected:", best_plan)

#     return best_plan


# # 6. COMPLETE PYTHON PLANNING WORKFLOW

# def run_budget_planner(budget):

#     print("\nExecuting SmartTrip planning tool...")

#     initial_plan = create_initial_plan()

#     initial_total = calculate_budget(initial_plan)

#     initial_validation = validate_budget(
#         initial_total,
#         budget
#     )

#     if initial_validation["valid"]:

#         final_plan = initial_plan
#         replanning_performed = False

#     else:

#         print("\nInitial plan exceeds the budget.")

#         final_plan = replan_trip(budget)
#         replanning_performed = True

#     if final_plan is None:

#         return {
#             "success": False,
#             "budget": budget,
#             "initial_plan": initial_plan,
#             "initial_total": initial_total,
#             "message": "No feasible plan found within the given budget."
#         }

#     final_total = calculate_budget(final_plan)

#     final_validation = validate_budget(
#         final_total,
#         budget
#     )

#     return {
#         "success": final_validation["valid"],
#         "budget": budget,
#         "initial_plan": initial_plan,
#         "initial_total": initial_total,
#         "final_plan": final_plan,
#         "final_total": final_total,
#         "remaining_budget": budget - final_total,
#         "replanning_performed": replanning_performed,
#         "validation": final_validation["message"]
#     }


# # 7. DEFINE THE LLM TOOL

# tools = [
#     {
#         "type": "function",
#         "function": {
#             "name": "run_budget_planner",
#             "description": (
#                 "Plan a trip within the user's stated total budget. "
#                 "Calculate the initial cost, validate the budget constraint, "
#                 "and replan using available options if the initial plan "
#                 "exceeds the budget."
#             ),
#             "parameters": {
#                 "type": "object",
#                 "properties": {
#                     "budget": {
#                         "type": "number",
#                         "description": "The user's total trip budget in Indian rupees."
#                     }
#                 },
#                 "required": ["budget"]
#             }
#         }
#     }
# ]


# # 8. MAIN LLM AGENT WORKFLOW

# def run_smarttrip_agent():

#     print("\n================================")
#     print("          SMARTTRIP AI")
#     print("================================")

#     user_request = input(
#         "\nDescribe your trip and budget: "
#     )

#     if not user_request.strip():
#         print("Please enter a trip request.")
#         return

#     messages = [
#         {
#             "role": "system",
#             "content": (
#                 "You are SmartTrip AI, a budget-aware travel planning assistant. "
#                 "Understand the user's request. If a clear total budget in INR "
#                 "is provided, call the run_budget_planner tool with that budget. "
#                 "Do not calculate or invent the tool results yourself. "
#                 "Use the returned tool result to explain the final plan. "
#                 "If the user has not provided a budget, ask them for it. "
#                 "The available cost options are sample data, not live travel prices. "
#                 "Do not claim to book hotels or transport."
#             )
#         },
#         {
#             "role": "user",
#             "content": user_request
#         }
#     ]

#     # Ask the LLM to understand the request and choose a tool

#     response = client.chat.completions.create(
#         model=MODEL,
#         messages=messages,
#         tools=tools,
#         tool_choice="auto",
#         max_completion_tokens=700
#     )

#     assistant_message = response.choices[0].message

#     # Check whether the LLM requested a tool

#     if not assistant_message.tool_calls:

#         print("\nSMARTTRIP AI RESPONSE:\n")
#         print(assistant_message.content)
#         return

#     # Add the LLM's tool request to conversation history

#     messages.append(
#         assistant_message.model_dump(exclude_none=True)
#     )

#     # Execute the requested Python tool

#     for tool_call in assistant_message.tool_calls:

#         function_name = tool_call.function.name
#         arguments = json.loads(tool_call.function.arguments)

#         print("\nLLM requested tool:", function_name)
#         print("Tool arguments:", arguments)

#         if function_name == "run_budget_planner":

#             tool_result = run_budget_planner(
#                 budget=arguments["budget"]
#             )

#         else:
#             tool_result = {
#                 "error": "Unknown tool requested"
#             }

#         # Send Python tool result back to the LLM

#         messages.append(
#             {
#                 "role": "tool",
#                 "tool_call_id": tool_call.id,
#                 "content": json.dumps(tool_result)
#             }
#         )

#     # LLM generates the final response using the tool result

#     final_response = client.chat.completions.create(
#         model=MODEL,
#         messages=messages,
#         max_completion_tokens=700
#     )

#     print("\n================================")
#     print("       SMARTTRIP AI RESULT")
#     print("================================")

#     print(final_response.choices[0].message.content)


# # 9. RUN THE APPLICATION

# if __name__ == "__main__":
#     run_smarttrip_agent()

