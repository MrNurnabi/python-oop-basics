# Python Object-Oriented Programming (OOP) - Car Class Example

This is a simple beginner-friendly project demonstrating the core concepts of **Object-Oriented Programming (OOP)** in Python, specifically focusing on **Classes** and **Objects**.

## 🚀 Features

- **Class Definition**: Implements a `Car` blueprint with properties and methods.
- **Constructor (`__init__`)**: Dynamically assigns `brand` and `color` to each car instance.
- **Instance Methods**: Contains a `show_info()` method to display object-specific data formatted using f-strings.
- **Object Creation**: Demonstrates how to instantiate multiple unique objects (`car1`, `car2`) from a single class.

## 🛠️ Code Structure

```python
class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def show_info(self):
        print(f"This is a {self.color} color {self.brand} car")

# Creating unique car objects
car1 = Car("Toyota", "Red")
car2 = Car("Rolls Royce", "White")

# Displaying information
car1.show_info()
car2.show_info()
```

## 💻 Expected Output

```text
This is a Red color Toyota car
This is a White color Rolls Royce car
```

## 📚 What I Learned From This Project

- How to define a blueprints using `class`.
- The purpose of the `__init__` constructor and the `self` keyword in Python.
- How to create (instantiate) distinct objects with individual properties.
- Utilizing object methods to manage and print data cleanly.
