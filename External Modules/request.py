import requests

r=requests.get("https://XYZ.com")

with open("ReadMe.txt","w") as f:
    f.write(r.text)                 #Copies r text into ReadMe.txt