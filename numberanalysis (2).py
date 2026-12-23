
# Number Analysis Program

num = int(input("Enter an integer: "))

# 1. Check Even or Odd
if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")

# 2. Check Prime Number
if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print("Not a Prime Number")
            break
    else:
        print("Prime Number")
else:
    print("Not a Prime Number")

# 3. Reverse the Number
temp = abs(num)
reverse = 0

while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp = temp // 10

if num < 0:
    reverse = -reverse

print("Reverse:", reverse)

# 4. Sum of Digits
temp = abs(num)
sum = 0

while temp > 0:
    digit = temp % 10
    sum = sum + digit
    temp = temp // 10

print("Sum of Digits:", sum)

# 5. Check Palindrome
if num >= 0 and num == reverse:
    print("Palindrome Number")
else:
    print("Not a Palindrome Number")
