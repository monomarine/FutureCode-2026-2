

history = [3242134,432432,423432]
try:
    index = history.index('X')
except ValueError:
    index = -1
print(index)