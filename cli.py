from users import create_user, log_in
from expenses import add_expense, list_expenses
from accounts import total_assets
from currency import supported_currencies 
from budgets import budget_status
from categories import list_categories

logged_in_user_id = None

while True:
    if logged_in_user_id is None:
        print('1. Sign up')
        print('2. Log in')
        print('3. Quit')
        choice = input('Choose an option: ')

        if choice == '1':
            name = input('Enter your full name: ')
            email = input('Enter your email address: ')
            dob = input('Enter your dob: ')
            password = input('Enter your account password: ')
            result = create_user(name, email, dob, password)
            print(result)
        elif choice == '2':
            email = input('Enter your registered email: ')
            password = input('Enter your registered password: ')
            result = log_in(email, password)
            if isinstance(result, str):
                print(result)
            else:
                logged_in_user_id = result
                print('Successfully logged in!')
            
        elif choice == '3':
            break   
    else:
        print('1. Add expense')
        print('2. View expense')
        print('3. Show total assets')
        print('4. Show budget status')
        print('5. Quit')
        choice = input('Choose an option: ')

        if choice == '1':
            account_id = input('Enter your account ID (Axxxxxxxxx): ')
            category_id = input('Enter your category ID (CATxxxxxxx): ')
            date = input('Enter date (YYYY-MM-DD): ')
            amount = float(input('Enter amount (xx.xx): '))
            detail = input('Enter detail of the expense: ')
            result = add_expense(account_id, category_id, logged_in_user_id, date, amount, detail)
            print(result)
        elif choice == '2':
            account_id = input('Enter your account ID (Axxxxxxxxx): ')
            result = list_expenses(account_id)
            print(result)
        elif choice == '3':
            target_curr = input(f'Enter the type of currency for your account total assets {", ".join(supported_currencies)}:').upper().strip()
            try: 
                total = total_assets(logged_in_user_id, target_curr)
                print(f'{total:.2f} {target_curr}')
            except ValueError as e:
                print(e)
        elif choice == '4':
            categories = list_categories(logged_in_user_id)
            for cat_id, user_id, name in categories:
                print(f'Category ID: {cat_id}')
            
            category_id = input('Enter your category ID (CATxxxxxxx): ')
            result = budget_status(logged_in_user_id, category_id)

            if isinstance(result, str): #if the result is a string, it means there was an error or message to display
                print(result)
            else:
                for i in result: #result is a list storing many dictionaries of different budgets
                    print(f"---Budget Status for Category ID {category_id} by {i['period']} period---")
                    print(f"Total Budget: {i['budget']}")
                    print(f"Total Spent: {i['spent']}")
                    print(f"Remaining Budget: {i['remaining_budget']}")
                    print(f"Day(s) Left: {i['day_left']}")
        elif choice == '5':
            break
