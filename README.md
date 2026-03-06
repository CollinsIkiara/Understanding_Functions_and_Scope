# Python Functions & Scope – Project Showcase

A collection of three beginner-to-intermediate Python projects built to demonstrate core programming concepts, specifically **function design**, **input validation**, **scope**, and **string manipulation**.

---

## Projects

### 1. `Apply_Discount_Function.py` — Discount Price Calculator
A utility function that computes the final price of an item after applying a percentage-based discount.

**Concepts demonstrated:**
- Defining and calling functions with parameters
- Type checking with `isinstance()`
- Input validation and meaningful error messages
- Basic arithmetic and variable scope within a function

**Example:**
```python
apply_discount(100, 20)   # → 80.0
apply_discount(74.5, 20.0) # → 59.6
```

---

### 2. `Caesar_Cipher.py` — Text Encryption & Decryption
An implementation of the classic Caesar Cipher — a substitution cipher that shifts each letter in a string by a fixed number of positions in the alphabet.

**Concepts demonstrated:**
- Functions with default parameter values (`encrypt=True`)
- String indexing and slicing to build a shifted alphabet
- Using `str.maketrans()` and `str.translate()` for efficient character mapping
- Separating concerns by wrapping a core function with dedicated `encrypt()` and `decrypt()` helpers

**Example:**
```python
encrypt("Hello World", 3)   # → "Khoor Zruog"
decrypt("Khoor Zruog", 3)   # → "Hello World"
```

---

### 3. `RPG_Character.py` — RPG Character Creator
A character creation function inspired by role-playing games. It takes a name and three stat values and returns a formatted character sheet with a visual dot-based stat display.

**Concepts demonstrated:**
- Multi-condition input validation (type, length, whitespace, value range, point-budget constraints)
- Dictionary iteration for cleaner stat processing
- String formatting with f-strings
- Using Unicode characters (`●` / `○`) to build a visual output

**Example:**
```python
create_character("Ren", 4, 2, 1)
# Ren
# STR ●●●●○○○○○○
# INT ●●○○○○○○○○
# CHA ●○○○○○○○○○
```

---

## Key Concepts Covered

| Concept | Where Used |
|---|---|
| Function parameters & return values | All three projects |
| Input validation & error handling | All three projects |
| Local variable scope | `Apply_Discount_Function.py` |
| Default parameter values | `Caesar_Cipher.py` |
| String manipulation | `Caesar_Cipher.py`, `RPG_Character.py` |
| Dictionaries & iteration | `RPG_Character.py` |
| F-strings & formatting | `RPG_Character.py` |
