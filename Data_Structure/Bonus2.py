my_dict={
    "ProductA":900,
    "ProductC":100,
    "ProductV":1200,
    "ProductD":90000,
    "ProductAC":800
}

#Returns highest price product(key),Returns only product(key)
print(max(my_dict,key=my_dict.get))


#What's happening is (my_dict.get) returns (values) associated with (keys),
#Then max find the product(key) with the maximum price(values).

#if you also want the price(value) of the highest product(key):
p=max(my_dict,key=my_dict.get)   #its hold the highest price product(key), Not the value
print(p,my_dict[p])  #p=Highest price product(key), [p]=(value) opposite to the key
#my_dict[key]---->returns value of that key
#See what it returns
print(my_dict["ProductA"])
#Same does get
print(my_dict.get("ProductA"))  #It'll return the value of A i.e 900.



