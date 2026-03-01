# Geometric Calculator

A simple, interactive command-line Geometric Calculator written in Python.

## Features

This calculator allows you to create and manipulate various geometric shapes and perform calculations using an interactive REPL (Read-Eval-Print Loop) environment. 

Supported geometric entities and their methods:
- **Point**: Represents a 2D coordinate.
  - `Point(x, y)`
  - `.distance(other_point)`: Calculates the distance to another point.
- **Line**: Represents a line segment between two points.
  - `Line(point1, point2)`
  - `.length()`: Calculates the length of the line.
- **Square**: Represents a square given its side length.
  - `Square(side)`
  - `.area()`: Calculates the area.
  - `.perimeter()`: Calculates the perimeter.
- **Rectangle**: Represents a rectangle given the bottom-left point, width, and height.
  - `Rectangle(bottom_left_point, width, height)`
  - `.area()`
  - `.perimeter()`
- **Circle**: Represents a circle given its center point and radius.
  - `Circle(center_point, radius)`
  - `.area()`
  - `.circumference()`
- **Distance**: An alternative way to calculate distance between two points.
  - `Distance(point1, point2).distance()`
  
## Usage

### Using the built-in Interactive prompt

1. Run the script from your terminal:
   ```bash
   python calculator.py
   ```
2. You will be greeted with a prompt `> `.
3. Enter your geometric expressions using standard Python syntax. Because expressions are evaluated dynamically, you can combine creations and method calls natively.

### Using Python REPL / Command Line

For usage of this program in the command line, use this command in your terminal:
1. First, open your terminal and type `python` to start the Python REPL.
2. Then, type:
   ```python
   from calculator import *
   ```
You can now create objects and perform calculations directly in the Python shell.

### Examples

```python
> Point(0, 0)
Point(0, 0)

> Line(Point(0, 0), Point(3, 4)).length()
5.0

> Square(5).area()
25

> Circle(Point(0, 0), 10).circumference()
62.83185307179586
```

4. To exit the interactive calculator, simply type `exit`.

## Note
This program uses Python's `eval()` to execute user input, which makes it flexible for quick mathematical and geometric operations, but it should be run only in a trusted, local environment.
