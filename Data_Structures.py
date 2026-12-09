# Topic :List
# 1. Create a list of 5 random numbers and print the list.
my_list = [10,20,30,40,50]
print(my_list)
# 2. Insert 3 new values to the list and print the updated list.
my_list.extend([60,70,80])
print(my_list)
# 3. Try to use a for loop to print each element in the list.
for i in my_list:
    print(i)

# Topic: Dictionary
# 1. Create a dictionary with keys 'name', 'age', and 'address' and values 'John', 25, and 'New York' respectively.
dic = {"name":"John","age":25,"address":"New York"}
# 2. Add a new key-value pair to the dictionary created in Question 1 with key 'phone' and value '1234567890'.
dic.update({"phone":1234567890})
print(dic)

#Topic: Set
#1.Create a set with values 1, 2, 3, 4, and 5.
s={1,2,3,4,5}
#2. Add the value 6 to the set created in Question 1.
s.add(6)
print(s)
#3. Remove the value 3 from the set created in Question 1.
s.discard(3)
print(s)

#Topic:Tuple
#1. Create a tuple with values 1, 2, 3, and 4
t=(1,2,3,4)
#2. Print the length of the tuple created in Question 1.
print("length of the tuple",len(t))
