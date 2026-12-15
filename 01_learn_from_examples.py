# 01 - Learn from examples
#
# What it shows: a program that "learns" which words are good or bad from
# six short reviews, then scores a review it has never seen.
# The idea: learning here is only counting. Nothing is understood.
#
# Expected output:
#   2
#
# Try this: change the review to "great food" and run it again.
# Then try a word the program has never seen, such as "amazing".
#
# Explained step by step in:
# https://converzent.com/academy/blog/how-does-ai-learn-python-example/

good = ["great food", "loved the food", "great service"]
bad = ["cold food", "slow service", "bad taste"]

score = {}
for text in good:
    for word in text.split():
        score[word] = score.get(word, 0) + 1
for text in bad:
    for word in text.split():
        score[word] = score.get(word, 0) - 1

review = "great food but slow service"
total = sum(score.get(word, 0) for word in review.split())
print(total)
