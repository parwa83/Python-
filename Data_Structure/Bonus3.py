Dict1={
         100:{"name":'Parwa',"age":24,"grade":'A'},
         110:{"name":'Fokil',"age":19,"grade":'B'},
         120:{"name":'Wris',"age":29,"grade":'C'},
         130:{"name":'Hoshit',"age":29,"grade":'A'}
        }

Dict2={
    "ProductA":900,
    "ProductC":100,
    "ProductV":1200,
    "ProductD":90000,
    "ProductAC":800
}

u=Dict1|Dict2     #Merges both dictionary
print(u)