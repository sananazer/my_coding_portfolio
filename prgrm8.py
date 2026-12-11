email = (input("enter email id:"))
if ("@") in email and (".")in email:
   if email.index("@")< email.index("."):
     print("valid email")
   else:
     print("invalid email")
else:
   print("invalid email")