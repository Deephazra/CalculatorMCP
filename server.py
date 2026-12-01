
import math

from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError


# Create MCP server
mcp = MCPServer("Calculator")


# --------------------------------
# VALIDATION
# --------------------------------

def validate_number(value: float, name: str) -> None:
    """Check that the input is a valid finite number."""

    if not math.isfinite(value):
        raise ToolError(f"{name} must be a finite number.")


def validate_result(result: float) -> float:
    """Prevent invalid or infinite calculation results."""

    if not math.isfinite(result):
        raise ToolError("The result is too large or invalid.")

    return result


# --------------------------------
# BASIC OPERATIONS
# --------------------------------

@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""

    validate_number(a, "First number")
    validate_number(b, "Second number")

    return validate_result(a + b)


@mcp.tool()
def subtract(a: float, b: float) -> float:
    """Subtract the second number from the first number."""

    validate_number(a, "First number")
    validate_number(b, "Second number")

    return validate_result(a - b)


@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""

    validate_number(a, "First number")
    validate_number(b, "Second number")

    return validate_result(a * b)


@mcp.tool()
def divide(a: float, b: float) -> float:
    """Divide the first number by the second number."""

    validate_number(a, "First number")
    validate_number(b, "Second number")

    if b == 0:
        raise ToolError("Cannot divide by zero.")

    return validate_result(a / b)


# --------------------------------
# ADVANCED OPERATIONS
# --------------------------------

@mcp.tool()
def power(a: float, b: float) -> float:
    """Raise the first number to the power of the second number."""

    validate_number(a, "Base")
    validate_number(b, "Exponent")

    if a == 0 and b < 0:
        raise ToolError("Zero cannot have a negative exponent.")

    try:
        result = math.pow(a, b)
    except ValueError:
        raise ToolError("This operation does not produce a real number.")
    except OverflowError:
        raise ToolError("The result is too large.")

    return validate_result(result)


@mcp.tool()
def modulo(a: float, b: float) -> float:
    """Calculate the remainder after division."""

    validate_number(a, "First number")
    validate_number(b, "Second number")

    if b == 0:
        raise ToolError("Cannot calculate modulo with zero.")

    return validate_result(a % b)


@mcp.tool()
def square_root(value: float) -> float:
    """Calculate the square root of a number."""

    validate_number(value, "Number")

    if value < 0:
        raise ToolError("Cannot calculate a real square root of a negative number.")

    return validate_result(math.sqrt(value))


@mcp.tool()
def percentage(value: float, percent: float) -> float:
    """Calculate a percentage of a given number."""

    validate_number(value, "Value")
    validate_number(percent, "Percentage")

    return validate_result(value * percent / 100)


# --------------------------------
# START MCP SERVER
# --------------------------------

if __name__ == "__main__":
    mcp.run(transport="stdio")
