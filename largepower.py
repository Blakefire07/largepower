def large_power(base, exponent):
    result = base ** exponent
    return result > 5000

print(large_power(10, 3))  # False: 1000
print(large_power(10, 4))  # True: 10000
print(large_power(5, 5))   # False: 3125
print(large_power(9, 5))   # True: 59049
