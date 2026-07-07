# Python CLI Credential Manager

A simple Python command-line application created as a teaching project.

This project was built to introduce Python programming concepts through practical software development. Instead of focusing only on syntax exercises, the application was developed step by step to demonstrate how real programs are structured and built.

The project covers:

* Python program structure
* Functions and program flow
* Modules and code organization
* Data structures
* File handling
* User input handling
* Basic application design

The goal is to help programmers understand how existing programming knowledge transfers into Python.

---

# About The Project

This project was created as a practical introduction to Python development.

The focus was not on creating a production-ready credential manager, but on understanding how to design and build an application:

1. Break a problem into smaller parts
2. Create functions for specific responsibilities
3. Separate code into modules
4. Store and retrieve data
5. Improve the design over time

---

# Concepts Demonstrated

## Functions

Functions are used to separate tasks and control application flow.

Example:

```text
User Input
    |
    v
Function Call
    |
    v
Process Data
    |
    v
Return Result
```

---

## Modules

The project separates responsibilities into different files.

Examples:

```text
auth.py
    Authentication logic

manager.py
    User and credential management

data_utility.py
    Data handling functions
```

This demonstrates how larger programs are organized.

---

## Data Structures

The project uses Python dictionaries and nested structures to store information.

Example:

```json
{
    "user": {
        "credentials": {
            "service": {
                "username": "example"
            }
        }
    }
}
```

This introduces:

* Dictionaries
* Nested data
* Key-value relationships
* Data organization

---

## Programming Concepts Across Languages

Many programming concepts transfer between languages.

Examples:

| Concept      | Python | Similar Idea               |
| ------------ | ------ | -------------------------- |
| Functions    | def    | Functions in C             |
| Classes      | class  | Structs with behavior      |
| Dictionaries | dict   | Hash maps                  |
| Lambda       | lambda | Small anonymous functions  |
| Modules      | import | Separating code into files |

The goal is understanding programming concepts rather than memorizing one language.

---

# Project Structure

```text
project/
├── main.py
│   └── Application entry point
│
├── cli.py
│   └── Command-line interface
│
├── core/
│   ├── auth.py
│   │   └── Authentication logic
│   │
│   └── manager.py
│       └── Credential management
│
├── storage/
│   └── users.json
│       └── Current data storage
│
└── utility/
    ├── data_utility.py
    │   └── Data operations
    │
    ├── hash.py
    │   └── Hashing utilities
    │
    └── id.py
        └── ID generation
```

---

# Current Storage

The application currently stores data using JSON.

Example:

```json
{
    "user@email.com": {
        "Username": "username",
        "Password": "password",
        "credentials": {}
    }
}
```

JSON was chosen because it is simple and easy to understand while learning.

Future improvements can replace it with:

* SQLite
* A proper database layer
* Improved security

---

# Running The Project

Requirements:

* Python 3.12+

Run:

```bash
python main.py
```

---

# Future Improvements

Possible next steps:

## Storage

* Replace JSON with SQLite
* Learn database design
* Add structured queries

## Design

* Introduce classes
* Improve object-oriented design
* Add cleaner abstractions

## Security

* Password hashing
* Encryption
* Safer credential handling

## Quality

* Automated tests
* Better error handling
* Improved CLI experience

---

# Purpose

This project demonstrates that programming fundamentals transfer between languages.

A programmer who understands problem solving, logic, and software design can learn a new language by applying existing concepts while learning the language's own style and tools.