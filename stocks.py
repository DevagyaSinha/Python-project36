
# Tallest Bar Scanner

# 1. Stock Profit Calculator
prices = [7, 1, 5, 3, 6, 4]
profit = 0

for i in range(1, len(prices)):
    if prices[i] > prices[i - 1]:
        profit += prices[i] - prices[i - 1]

print("Stock Profit:", profit)


# 2. Tallest Bar Scanner
bars = [4, 2, 0, 3, 2, 5]
n = len(bars)

left = [0] * n
right = [0] * n

left[0] = bars[0]
for i in range(1, n):
    left[i] = max(left[i - 1], bars[i])

right[n - 1] = bars[n - 1]
for i in range(n - 2, -1, -1):
    right[i] = max(right[i + 1], bars[i])

print("Left Tallest:", left)
print("Right Tallest:", right)


# 3. Rainwater Trapped
water = 0

for i in range(n):
    water += min(left[i], right[i]) - bars[i]

print("Total Rainwater:", water)
