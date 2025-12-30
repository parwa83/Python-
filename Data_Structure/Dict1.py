my_dict={
         100:{"name":'Parwa',"age":24,"grade":'A'},
         110:{"name":'Fokil',"age":19,"grade":'B'},
         120:{"name":'Wris',"age":29,"grade":'C'},
         130:{"name":'Hoshit',"age":29,"grade":'A'}
        }

print(my_dict.keys())
print(my_dict.values())
for key,values in my_dict.items():
    print(key,values,"\n")