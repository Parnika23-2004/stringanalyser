print("----------String Analyser----------")
text=input("Enter a string to analyse: ")
vowels=0
consonants=0
spaces=0
digits=0
special_characters=0
print("Analysing the string using for loop...")
for char in text:
    if char.isalpha():
        if char.lower() in 'aeiou':
            vowels+=1
        else:
            consonants+=1
    elif char.isspace():
        spaces+=1
    elif char.isdigit():
        digits+=1
    else:
        special_characters+=1

print("Result Analysis using for loop:")
print(f"Vowels: {vowels}")
print(f"Consonants: {consonants}")
print(f"Spaces: {spaces}")
print(f"Digits: {digits}")
print(f"Special Characters: {special_characters}")
print("-----------------------------------")
print("Analysing the string using while loop...")
i=0
vowels=consonants=spaces=digits=special_characters=0
while i<len(text):
    char=text[i]
    if char.isalpha():
        if char.lower() in 'aeiou':
            vowels+=1
        else:
            consonants+=1
    elif char.isspace():
        spaces+=1
    elif char.isdigit():
        digits+=1
    else:
        special_characters+=1
    i+=1
print("Result Analysis using while loop:")
print(f"Vowels: {vowels}")
print(f"Consonants: {consonants}") 
print(f"Spaces: {spaces}")
print(f"Digits: {digits}")  
print(f"Special Characters: {special_characters}")