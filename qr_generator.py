import qrcode
import os

url= input("Enter your website URL here : ")
q = qrcode.make(url)
save_path = os.path.join("C:\\Users\\USER\\Desktop","qr_code.jpeg")
q.save(save_path)
print("Successfull!")