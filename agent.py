import os
import json
from openai import OpenAI
from dotenv import load_dotenv
from browser import BrowserController
from tools import TOOL_DEFINITIONS

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


class BrowserAgent:
    def __init__(self):
        self.browser = BrowserController(headless=False)
        self.browser.start()

    def run(self, user_task: str, max_steps: int = 8):
        messages = [
            {
                "role": "system",
                "content": (
                    "You are a web automation agent.\n"
                    "You must use the provided tools to interact with the browser.\n"
                    "After opening a page or performing an action, call get_page_state "
                    "to understand available interactive elements before deciding next step.\n"
                    "Think step-by-step.\n"
                    "Stop when the task is complete."
                )

            },
            {"role": "user", "content": user_task}
        ]

        for step in range(max_steps):
            print(f"\n--- Step {step+1} ---")

            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=messages,
                tools=TOOL_DEFINITIONS,
                tool_choice="auto"
            )

            message = response.choices[0].message

            # If model wants to call a tool
            if message.tool_calls:
                messages.append(message)

                for tool_call in message.tool_calls:
                    tool_name = tool_call.function.name
                    arguments = json.loads(tool_call.function.arguments)

                    print(f"Tool called: {tool_name}")
                    print(f"Arguments: {arguments}")

                    result = self.execute_tool(tool_name, arguments)

                    messages.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": str(result)
                    })

            else:
                print("\nFinal Answer:\n")
                print(message.content)
                break

        self.browser.close()

    def execute_tool(self, tool_name: str, arguments: dict):
        if tool_name == "open_url":
            self.browser.open_url(arguments["url"])
            return "URL opened successfully."

        elif tool_name == "click":
            self.browser.click(arguments["selector"])
            return "Element clicked."

        elif tool_name == "type_text":
            self.browser.type_text(arguments["selector"], arguments["text"])
            return "Text entered."

        elif tool_name == "extract_text":
            text = self.browser.extract_text(arguments["selector"])
            return text[:10000]

        elif tool_name == "get_page_state":
            return self.browser.get_page_affordances()

        else:
            return "Unknown tool."
