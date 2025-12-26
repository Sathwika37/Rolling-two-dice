import numpy as np

# Number of simulations
num_rolls = 1000

# Roll first die (values from 1 to 6)
die1 = np.random.randint(1, 7, size=num_rolls)

# Roll second die (values from 1 to 6)
die2 = np.random.randint(1, 7, size=num_rolls)

# Sum of both dice for each roll
sum_of_dice = die1 + die2

# Print first 10 results as sample
print("First 10 rolls of Die 1:", die1[:10])
print("First 10 rolls of Die 2:", die2[:10])
print("First 10 sums:", sum_of_dice[:10])

# Frequency of each possible sum (2 to 12)
unique, counts = np.unique(sum_of_dice, return_counts=True)

print("\nSum : Frequency")
for u, c in zip(unique, counts):
    print(u, ":", c)
