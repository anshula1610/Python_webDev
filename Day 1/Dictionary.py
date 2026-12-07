

student={'name':'Anshula','branch':'AI and DS','roll':19}

#check the type of the obejct
print(type(student))

#printing the dictionary objects
print(student)

#operations
student['percentage']=80
student['address']="Punjab" 
print(student)

#Updating an element in dictionary
student['percentage']=90
print(student)

#adding new element in an array that too of 
student['marks']=[55,98,54,78,52]
print(student)

#remove element use DEL keyword
del student['percentage']
print(student)

#checking the no. of objects
print(len(student))

#accessing element using key
print(student.get('name'))

#method 3 -- printing the keys of the dictionary
print(student.keys())

#method 2 -- printing the values of the dictionary -- return list 
print(student.values())

#get all elements -- method 1(returns tuples)
print(student.items())

#clearing all dictionary
student.clear()

# type conversion of the keys and values of the dictionary to list
d={'company':'Laures','price':245}
lst=[]
lst2=[]
print(type(d.values()))
lst=list(d.values())

print(lst)

lst2=list(d.keys())
print(lst2)

lst3=[]
lst3=list(d.items())
print(lst3)

# frequency of elements in the sentence
line="A futures contract is a derivative but the futures exchange doesn't call them derivatives they call them futures"
l=line.split(" ")
print(l)
freq={}
for i in l:
    if i in freq:
        freq[i]+=1
    else:
        freq[i]=1
print(freq)
    
