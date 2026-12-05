list = [1, 5, 8, 1, 7, 5, 2]
unique = []
for item in list:
    if item not in unique:
        unique.append(item)
#print(unique)

coordinates = (1, 2, 3)
x = coordinates[0]
y = coordinates[1]
z = coordinates[2]
#x, y, z = coordinates

customer= {
    "name" : "Timi",
    "age" : 20,
    "is_verified": True
}
#print(customer["name"])
#print(customer.get("age"))
customer["job"] = "Engineer"
#print(customer)


#user = input("Please enter your 4-digit number: ")
digits = {
    "1": "One",
    "2": "Two",
    "3": "Three",
    "4": "Four"
}
#output = ""
#for ch in user:
 #   output += digits.get(ch, "!") + " "
    #print(output)

#message= input(">>>>>")
#words = message.strip().split(' ')
#print(words) 


#FUNCTION
def greet(name):
    print("Welcome Here, " + name + "!")

#greet("Timi")

def square(num):
    return num * num
print(square(3))
