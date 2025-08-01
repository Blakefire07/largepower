# 🔢 large_power Python Function

A simple Python function that checks if a number raised to a power is greater than 5000.

## 📌 Function Description

This function is named `large_power()` and takes two parameters:

- `base`: the number to be raised
- `exponent`: the power to raise it to

It returns:

- `True` if `base ** exponent > 5000`
- `False` otherwise

---

## 💻 Example Usage

```python
from large_power import large_power

print(large_power(10, 3))  # Output: False
print(large_power(10, 4))  # Output: True
print(large_power(5, 5))   # Output: False
print(large_power(9, 5))   # Output: True
