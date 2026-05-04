
while True:
    print("1.Register")
    print("2.Login")

    o = int(input("Enter option: "))

    if o == 1:
        from register import register

    elif o == 2:
        from login import login
       