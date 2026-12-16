# 04 - A next-word predictor
#
# What it shows: a program that reads four sentences, counts which word
# follows which, and always picks the follower it has seen most often.
# The idea: a fluent answer and a true answer are made in the same way,
# so a model can sound sure and still be wrong.
#
# Expected output:
#   {'france': 2, 'italy': 1, 'india': 1}
#   paris is the capital of france
#   rome is the capital of france
#   tokyo is the capital of france
#
# Try this: add the sentence "tokyo is the capital of japan ." to the text.
# Tokyo still gets "france". Add the same sentence twice more and every
# city gets "japan". More examples changed the answer, but the program
# still does not know a single capital.
#
# Explained step by step in:
# https://converzent.com/academy/blog/why-does-ai-make-things-up/

text = ("paris is the capital of france . "
        "rome is the capital of italy . "
        "delhi is the capital of india . "
        "nice is in the south of france .")
words = text.split()

follows = {}
for i in range(len(words) - 1):
    now, nxt = words[i], words[i + 1]
    if now not in follows:
        follows[now] = {}
    follows[now][nxt] = follows[now].get(nxt, 0) + 1

def next_word(word):
    options = follows[word]
    return max(options, key=options.get)

print(follows["of"])
for city in ["paris", "rome", "tokyo"]:
    print(city, "is the capital of", next_word("of"))
