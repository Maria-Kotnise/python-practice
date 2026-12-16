name = input("Enter a word: ")
rev =""
# for i in name:
#     rev = i+ rev

# print(f"The reverse of the word {name} is {rev}")
for i in range(len(name)-1, -1, -1):
    print(name[i])
    rev = rev + name[i]

print(rev)