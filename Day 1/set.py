companies={'APPLE','GOOGLE','BMW','DDAIF'}
print(companies)

#converting list into set type
lst=[12,45,65,65,87,98,65]
t=set(lst)
print(t)

#create a blank set and check the type 
set1=set() 
print(type(set1))

#counting the number of elements in a set
print(len(t)) 

#maximum value from the set
print(max(t))

#Minimum value
print(min(companies))

#adding element
t.add(432)
print(t)

#removing and discarding
t.remove(45)
print(t)
t.discard(430)
print(t)

#pop deletes any element from the set
t.pop()
print(t)

# deleting whole set
del(t)

#Union
old={32,45,31,455,778,54,30}
new={78,66,42,78,45}
print(old.union(new))

#intersection
print(old.intersection(new))
