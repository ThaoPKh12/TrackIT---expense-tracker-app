from accounts import create_account, list_accounts, update_account, delete_account
from categories import create_category, list_categories, update_cat, delete_cat, get_cat

print(create_account(1, 'Everyday Spending', 'CommBank', 'AUD'))
#print(create_account(1, 'Savings', 'ANZ', 'AUD'))

print(list_accounts(1))
#print(delete_account('A000000001'))

print(create_category(1, 'Groceries'))
print(create_category(1, 'Bills'))
print(list_categories(1))

# copy a REAL category_id from the line above — don't guess/hardcode blindly
#print(update_cat(1, 'CAT0000001', 'Rent'))
#print(list_categories(1))   # confirm the name actually changed

#print(delete_cat('CAT0000002', 1))   # double check param order in your own delete_cat()
#print(list_categories(1))   # confirm it's gone