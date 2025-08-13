import random

quotes = ["Quote 1", "Quote 2", "Quote 3"]
print(random.choice(quotes))

quotes.extend(["Quote 4", "Quote 5"])

input("Press Enter to get a new quote: ")
print(random.choice(quotes))
