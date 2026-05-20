invitees_list_fn=["wassim","kawtar","yassmin","farah","adam","sajid","rayan"]
invitees_list_ln=["tatari","chaal"]

invitees_check_fn=input("please enter your fisrt name all letters lowcases : ")
invitees_check_ln=input("please enter your last name all letters lowcases : ")

if invitees_check_fn in invitees_list_fn and invitees_check_ln in invitees_list_ln:
    print("Welcome to our event")
else:
    print("you are not invited(Enterd not allowed)")