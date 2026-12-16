#b = "Hello, world!"
# a1= b[:5]
# a2 = b[2:]
# a3 =b[1:5]
#a4 = b[-5:-2]
# a5 = b[-3:-1]
# print ("a1 : " + a1)
# print ("a2 : " + a2)
# print ("a3 : " + a3)
#print ("a4 : " + a4)
# print ("a5 : " + a5)

# a = "Hello,to  World!"
# print(a.split(",")) # returns ['Hello', ' World!']

# #Escape character
# print("We are the \"vikings\" in canada")
# price = 45
# txt = f"The price of th eproduct is {price}"
# print(txt)
# text = "hhhhelllllllo world"
# ct = text.count('l')
# print(ct)

# Initials from a full name
name = input("Enter your name : ")


def getInitials(name1):
    name_list = name1.split(" ")
    initials1 =""
    print(name_list)
    for i in name_list:
      letter = i[0].upper()
      initials1 = initials1 +letter + "."
    return initials1
initials = getInitials(name)
print(initials)

