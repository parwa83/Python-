import qrcode

url=input("Enter you url")
filename=input("Filename you want to save it as: ")
filename=filename+".jpg"
img=qrcode.make(url)
img.save(filename)