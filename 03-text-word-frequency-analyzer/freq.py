from collections import Counter
text = 'python makes data science simple and python is fun'
print(Counter(text.split()).most_common(3))
