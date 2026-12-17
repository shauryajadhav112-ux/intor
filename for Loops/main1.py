string = input("Plase enter your own String : ")

string2 = ('')
for i in string:
    string2 = i + string2

print("\nthe Original String = ", string)
print("The Reversed String = ", string2)