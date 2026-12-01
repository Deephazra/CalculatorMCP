
import asyncio
import math
import sys

from pathlib import Path
from mcp import Client, StdioServerParameters


# --------------------------------
# SERVER CONFIGURATION
# --------------------------------

SERVER_PATH = Path(__file__).resolve().with_name("server.py")


# --------------------------------
# OPERATION MENU
# --------------------------------

OPERATIONS = {
    "1": {
        "name": "Addition",
        "tool": "add",
        "inputs": [
            ("a", "Enter first number: "),
            ("b", "Enter second number: ")
        ]
    },
    "2": {
        "name": "Subtraction",
        "tool": "subtract",
        "inputs": [
            ("a", "Enter first number: "),
            ("b", "Enter second number: ")
        ]
    },
    "3": {
        "name": "Multiplication",
        "tool": "multiply",
        "inputs": [
            ("a", "Enter first number: "),
            ("b", "Enter second number: ")
        ]
    },
    "4": {
        "name": "Division",
        "tool": "divide",
        "inputs": [
            ("a", "Enter first number: "),
            ("b", "Enter second number: ")
        ]
    },
    "5": {
        "name": "Power",
        "tool": "power",
        "inputs": [
            ("a", "Enter base: "),
            ("b", "Enter exponent: ")
        ]
    },
    "6": {
        "name": "Modulus",
        "tool": "modulo",
        "inputs": [
            ("a", "Enter first number: "),
            ("b", "Enter second number: ")
        ]
    },
    "7": {
        "name": "Square Root",
        "tool": "square_root",
        "inputs": [
            ("value", "Enter number: ")
        ]
    },
    "8": {
        "name": "Percentage",
        "tool": "percentage",
        "inputs": [
            ("value", "Enter base value: "),
            ("percent", "Enter percentage: ")
        ]
    }
}


# --------------------------------
# READ NUMERICAL INPUT
# --------------------------------

def read_number(prompt: str) -> float:

    while True:

        user_input = input(prompt).strip()

        try:
            number = float(user_input)

            if not math.isfinite(number):
                print("Please enter a finite number.")
                continue

            return number

        except ValueError:
            print("Invalid input. Please enter a valid number.")


# --------------------------------
# DISPLAY RESULT
# --------------------------------

def display_result(result):

    if result.is_error:

        error_messages = [
            block.text
            for block in result.content
            if hasattr(block, "text")
        ]

        print("\nCalculation failed:")

        for message in error_messages:
            print(message)

        return

    data = result.structured_content

    if isinstance(data, dict) and "result" in data:
        answer = data["result"]
    else:
        answer = data

    if isinstance(answer, (int, float)):
        answer = f"{answer:.12g}"

    print("\n=================================")
    print(f"Result: {answer}")
    print("=================================")


# --------------------------------
# CALCULATION HANDLER
# --------------------------------

async def perform_calculation(client, operation):

    arguments = {}

    # Collect inputs based on selected operation
    for key, prompt in operation["inputs"]:
        arguments[key] = read_number(prompt)

    print("\nCalculating...")

    # Invoke the MCP tool
    result = await client.call_tool(
        operation["tool"],
        arguments
    )

    # Display the response
    display_result(result)


# --------------------------------
# MAIN CALCULATOR APPLICATION
# --------------------------------

async def main():

    # Configure the server process
    server_params = StdioServerParameters(
        command=sys.executable,
        args=[str(SERVER_PATH)]
    )

    print("\nStarting Calculator MCP...")

    # Connect to MCP server
    async with Client(server_params) as client:

        print("Connected to Calculator MCP Server!")

        # Discover available tools
        tools = await client.list_tools()

        available_tools = {
            tool.name for tool in tools.tools
        }

        print("\nAvailable MCP tools:", ", ".join(sorted(available_tools)))

        while True:

            print("\n=================================")
            print("         CALCULATOR MCP")
            print("=================================")

            for choice, operation in OPERATIONS.items():
                print(f"{choice}. {operation['name']}")

            print("0. Exit")

            print("=================================")

            choice = input("Select an operation: ").strip()

            if choice == "0":
                print("\nThank you for using Calculator MCP!")
                break

            if choice not in OPERATIONS:
                print("\nInvalid choice. Please select a valid option.")
                continue

            operation = OPERATIONS[choice]

            if operation["tool"] not in available_tools:
                print("\nSelected tool is not available on the server.")
                continue

            print(f"\nSelected operation: {operation['name']}")

            try:
                await perform_calculation(client, operation)

            except Exception as exc:
                print(f"\nUnexpected error: {exc}")


# --------------------------------
# APPLICATION ENTRY POINT
# --------------------------------

if __name__ == "__main__":

    try:
        asyncio.run(main())

    except KeyboardInterrupt:
        print("\nCalculator closed by user.")

    except Exception as exc:
        print(f"\nUnable to start calculator: {exc}")
