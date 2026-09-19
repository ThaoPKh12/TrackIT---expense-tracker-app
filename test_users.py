from users import create_user, get_user, update_user

create_user("Eddy", "eddy@test.com", "2000-12-30", "Hanoi123@")

result = get_user(1)
print(result) #should print all details of the first user data above.

#result = update_user(1, email="eddy@new.com")
#print(result)
#should print the return msg if email is successfully updated.
#print(get_user(1))
#should update the new email from the get_user.