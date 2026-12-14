from users import create_user, log_in
from expenses import add_expense, list_expenses
from accounts import total_assets
from currency import supported_currencies 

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
        print('4. Quit')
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
            break
