scores = {
    "Math": 18,
    "Science": 12,
    "PE": 20,
    "Art": 14
}


def average(scores):
    return sum(scores.values()) / len(scores)

avg = average(scores)
print(avg)


for i, score in scores.items():
    if score < avg:
        print(score)


words = ["apple", "banana", "apple", "orange", "banana", "apple"]

def count_words(words):
    counts = {}

    for word in words:
        counts[word] = words.count(word)

    return counts



result = count_words(words)

for word in result:
    print(word, ":", result[word])

prices = {
    "pen": 2,
    "book": 15,
    "bag": 30,
    "ruler": 3
}

def expensive_items(prices, limit):
    items = []

    for name in prices:
        if prices[name] > limit:
            items.append(name)
    return items
result = expensive_items(prices, 10)
print(result)
print(len(result))