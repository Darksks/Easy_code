text = 'Subaru_Natsiki'.replace(',', '').replace('.','').split()
longest = text[0]
count = len(text[0])
for word in text:
    if len(word) > len(longest):
        longest = word
        count = len(word)
print(longest)
print(count)