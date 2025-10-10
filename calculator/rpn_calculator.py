"""
rpn_calculator.py
-----------------

A simple Reverse Polish Notation (RPN) calculator implemented in Python.

This module provides a command-line interface for evaluating mathematical expressions
written in Reverse Polish Notation (postfix notation). It supports typical arithmetic
operations, integer division, power, factorial, greatest common divisor (GCD), and
least common multiple (LCM).

Key features:
- Generic arithmetic functions for integers and floats.
- Type-safe operations using Python's typing system.
- Stack-based evaluation of expressions in RPN.
- Support for both unary and binary operations.

Functions:
- add(a, b): Returns the sum of two numbers (int or float).
- sub(a, b): Returns the difference between two integers.
- mul(a, b): Returns the product of two integers.
- div(a, b): Returns the quotient of two integers as a float.
- intdiv(a, b): Performs integer (floor) division on two integers.
- power(a, b): Raises an integer to the power of another integer.
- gcd(a, b): Computes the greatest common divisor of two integers.
- lcm(a, b): Computes the least common multiple of two integers.
- fact(a): Returns the factorial of an integer.
- rpn(tokens): Evaluates a list of RPN tokens (integers and callable operators).
- rpn_interpreter(input_str): Parses and evaluates a string expression in RPN format.
- main(): Provides a text-based interactive interface for user input.

Usage Example:
--------------
    Enter RPN calculation to compute: 3 4 + 2 *
    3 4 + 2 * = 14

    Enter RPN calculation to compute: 5 1 2 + 4 * + 3 -
    5 1 2 + 4 * + 3 - = 14

To exit the program, type "exit".

Author:
    Riki Miyoshi

Date:
    10/10/2025
"""

from typing import Union, Callable, TypeVar
import math
import inspect
UnaryIntFunc = Callable[[int], int]
BinaryIntFunc = Callable[[int, int], Union[int, float]]
RPNToken = Union[int, UnaryIntFunc, BinaryIntFunc]

N = TypeVar('N', int, float) # A numeric type allowed to be either an int or a float

def add(a: int, b: int) -> int:
    """
    A generic function that takes either two ints or two floats, and returns the sum.

    The return type will be the same as the call type. Mixing the argument types should
    be rejected by a type checker, but mypy will actually allow an int in place of a float.
    """
    return a+b

def sub(a: int, b: int) -> int:
    """
    A generic function that takes two ints, and returns the difference.
    The return type will be int.
    """
    return a-b

def mul(a: int, b: int)->int:
    """
    A generic function that takes two ints, and returns the product.
    The return type will be int.
    """
    return a*b


def div(a: int, b: int) -> float:
    """
    A generic function that takes two ints, and returns the quotient.
    The return type will be int.
    """
    return a / b

def intdiv(a: int, b: int) -> int:
    """
    A generic function that takes two ints, and returns the result of integer division.
    The return type will be int.
    """
    return a//b

def power(a: int ,b: int) -> int:
    """
    A generic function that takes two ints, and returns the power (a raised by b).
    The return type will be int.
    """
    r=a**b
    return r

def gcd(a: int, b: int) -> int:
    """
    Calculates the greatest common divisor of two integers a and b.
    """
    while b:
        a,b = b, a%b
    return abs(a)

def lcm(a:int, b:int) -> int:
    """
    Calculates the least common multiple of two integers a and b.
    """
    return math.lcm(a, b)

def fact(a: int) -> int:
    """
    A generic function that takes one int, and returns the factorial.
    The return type will be int.
    """
    return math.factorial(a)


def rpn(tokens: list[RPNToken]) -> Union[int, float]:
    """
    Interprets a list of tokens in Reverse Polish Notation.

    Tokens can either be integers or callable functions.
    """
    # The stack of integers yet to be used
    stack: list[Union[int, float]] = []

    # For each token in our list of RPN tokens
    for token in tokens:
        # If the token is a function (or any callable)
        if callable(token):
            # Determine how many arguments the function needs
            num_args = len(inspect.getfullargspec(token).args)
            # If there are too few remaining items on the stack, raise an error
            if len(stack) < num_args:
                raise ValueError(f"Not enough operands for function '{token.__name__}'")

            #Extracts the stacked arguments
            args: list[Union[int, float]] = [stack.pop() for _ in range(num_args)][::-1]

            #Would always be int, but due to checker
            result: Union[int, float] = token(*[int(arg) for arg in args])

            # Call function, push the result back onto the stack
            stack.append(result)
        else:
            stack.append(token)

    # We need a single output value, so after looping there should only be one element in the stack
    if len(stack) != 1:
        raise ValueError("Malformed RPN expression!")

    return stack[0]

token_map: dict[str, RPNToken] = {
    "+": add,
    "-": sub,
    "*": mul,
    "/": div,
    "//": intdiv,
    "**": power,
    "gcd": gcd,
    "lcm": lcm,
    "!": fact,
}

def rpn_interpreter(input_str: str) -> Union[int, float]:
    """
    A function that takes in a string input of the Reverse Polish Notation expression,
    splits each number and operator, and converts the operator to a word. 
    Returns each items as a list.
    """
    token_strs: list[str] = input_str.split(" ")
    tokens: list[RPNToken] = [token_map[t] if t in token_map else int(t) for t in token_strs]
    return rpn(tokens)


def main() -> None:
    """
    First called function which takes input from the user and prints out the result if successful.
    It raises an error if the input is invalid.
    """
    rpn_str: str = ""
    while rpn_str != "exit":
        rpn_str = input("Enter RPN calculation to compute: ")
        try:
            print(f"  {rpn_str} = {rpn_interpreter(rpn_str)}", "\n")
        except ValueError:
            print("Invalid RPN input!")
if __name__=="__main__":
    main()
