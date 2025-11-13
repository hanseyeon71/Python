current_passwd = 6666
failed_count = 1

while failed_count <= 5:
    input_passwd = input("Enter your password: ")
    if int(input_passwd) == current_passwd:
        print("The password is corrent.")
        break
    else:
        print("The password is wrong. Please re-enter.")
        failed_count += 1