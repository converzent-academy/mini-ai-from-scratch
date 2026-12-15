# 02 - A first prediction model
#
# What it shows: a model that learns the rent per square metre from four
# flats, then is tested on two flats it has never seen.
# The idea: always test on examples the model did not learn from.
#
# Expected output:
#   298
#   50 14884 15500
#   70 20837 20000
#   727
#
# Try this: add a small, expensive flat such as (20, 12000) to `train`
# and see how the error on the test flats changes.
#
# Explained step by step in:
# https://converzent.com/academy/blog/machine-learning-first-model-python/

train = [(30, 9500), (45, 13000), (60, 18500), (80, 23000)]
test = [(50, 15500), (70, 20000)]

total_rent = sum(rent for size, rent in train)
total_size = sum(size for size, rent in train)
rate = total_rent / total_size
print(round(rate))

errors = []
for size, rent in test:
    guess = rate * size
    errors.append(abs(guess - rent))
    print(size, round(guess), rent)
print(round(sum(errors) / len(errors)))
