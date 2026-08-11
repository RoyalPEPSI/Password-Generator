import random

length = int(input("How long would you like your password to be?\nEnter: "))
uppercase = int(input("Would you prefer your password to have uppercased letters? (Yes [1], No [0])\nEnter: "))
numbers = int(input("Would you prefer your password to have numbers? (Yes [1], No [0])\nEnter: "))

password = ""
password_len = []
len_display = length
uppercase_count = random.randint(1, length)
numbers_count = random.randint(1, length)

chars = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L',
'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']




while length > 0:
    password_len.append(random.choice(chars).lower())
    length -= 1

if uppercase == 1:

    while uppercase_count > 0:
        password_len[random.randint(0, len_display - 1)] = random.choice(chars)
        uppercase_count -= 1

if numbers == 1:

    while numbers_count > 0:
        password_len[random.randint(0, len_display - 1)] = str(random.randint(0, 9))
        numbers_count -= 1

for i in password_len:
    password += i


print(f"\nYour new password is ready:\n{password}")