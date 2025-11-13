a=input()
dictionary={}
words = a.split()
clean_words = []
for word in words:
    clean_word = ""
    for char in word:
        if char.isalpha():  # если это буква
            clean_word += char
    if clean_word:  # если слово не пустое
        clean_words.append(clean_word)

words = clean_words 
u=0
width=0
for i in range(len(words)):
    if words[i] == words[i].lower:
        u+=1
    if len(words[i])>width:
        width=len(words[i])
        lon_word=words[i]
    words[i]=words[i].lower()
    for char in words[i]:
        dictionary[char]=dictionary.get(char,0)+1

print(lon_word)
print(width)
print(dictionary)