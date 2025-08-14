str1 = "Quality Thought"
words = str1.split()

if len(words) >= 3:
    result = words[0] + " " + words[len(words)//2] + " " + words[-1]
else:
    result = str1

print(result)
