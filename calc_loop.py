import os
from openai import OpenAI
from dotenv import load_dotenv
import json

load_dotenv()

client = OpenAI(api_key=os.getenv("GROQ_API_KEY"),base_url="https://api.groq.com/openai/v1")
MODEL = "openai/gpt-oss-120b"

def calculator(arg1, arg2, sym):
    if sym == '+':
        return arg1 + arg2
    elif sym == '-':
        return arg1 - arg2
    elif sym == '*':
        return arg1 * arg2
    elif sym == '/':
        return arg1 / arg2
    else:
        return "invalid input"

tools = [
    {
        "type": "function",
        "name": "calculator",
        "description": "add,subtract,multiply or divide two numbers",
        "parameters": {
            "type": "object",
            "properties": {
                "a": {
                    "type": "number",
                    "description": "The first number"
                },
                "b": {
                    "type": "number",
                    "description": "The second number"
                },
                "op": {
                    "type": "string",
                    "description": "The operation to perform",
                    "enum": ["+", "-", "*", "/"],
                }
            },
            "required": ["a", "b", "op"]
        }
    }
]

input_list = [{"role": "system", "content": "STRICTLY use only the calculator tool for each arithmetic."},{"role": "user", "content": "add 15 to 8 times 9, then divide by 3."}]

for _ in range(10):
    response = client.responses.create(
        model=MODEL,
        instructions="respond using previous input outputs only(if any)",
        tools=tools,
        input=input_list,
    )

    input_list += response.output
    calls = [item for item in response.output if item.type == "function_call"]
    reason = [item.content for item in response.output if item.type == "reasoning"]

    print(reason)

    if not calls:  # no more tools needed: final answer
        print(response.output_text)
        break

    for call in calls:
        args = json.loads(call.arguments)
        ans = calculator(args["a"], args["b"], args["op"])
        print(args, "->", ans)
        input_list.append({
            "type": "function_call_output",
            "call_id": call.call_id,
            "output": str(ans),
        })

# print("input list:")
# print(input_list)
