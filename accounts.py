import sqlite3
from users import get_user
from currency import supported_currencies
from currency import convert_amount


#create account feature in TrackIT
def create_account(user_id, name, bank, currency, balance = 0.0):
    connecting = sqlite3.connect('trackit.db')
    cursor = connecting.cursor()

    user = get_user(user_id)
    if user is None:
        connecting.close()
        return 'Invalid User ID.'
    
    curr = currency.upper().strip()
    if curr not in supported_currencies:
        connecting.close()
        return f'Invalid currency unit. Please choose from the supported currencies: {", ".join(supported_currencies)}'

    #to retrieve if there has been any accounts alr created yet
    #by check the biggest account_id available for the respective user.
    #limit 1 = allow and take only 1 line.
    cursor.execute("""
        SELECT account_id 
        FROM Account 
        ORDER BY account_id DESC 
        LIMIT 1"""
    )

    result = cursor.fetchone()

    #if no line fetched -> Set the first account id to the formatted one.
    if result is None:
        new_acc_id = 'A000000001'
    #else fetch the current acc id -> separate and take the number part
    #then create a new account by adding +1 to the num part in the curr acc.
    else:
        current_acc_id = result[0]
        number_part = int(current_acc_id[1:])
        next_num = number_part + 1
        new_acc_id = f'A{next_num:09d}' #format text presented for the new acc.

    cursor.execute("""
        INSERT INTO Account (account_id, user_id, account_name, bank_name, currency_unit, balance)
        VALUES(?, ?, ?, ?, ?, ?)""", (new_acc_id, user_id, name, bank, curr, balance)
    )
    #insert new row back to the account SQL.

    connecting.commit()
    connecting.close()
    return 'Your new account is created.'



def list_accounts(user_id):
    connecting = sqlite3.connect('trackit.db')
    cursor = connecting.cursor()

    cursor.execute("""
        SELECT account_id, account_name, bank_name, currency_unit
        FROM Account
        WHERE user_id = ?""", (user_id,)
    )
#select SQl statement -> fetch all possible accounts database of this user.
#if return an empty list -> no account created, else return all.
    all_accounts = cursor.fetchall()
    connecting.close()
    return all_accounts #[] empty list acceptable



def get_acc(account_id, user_id):
    connecting = sqlite3.connect('trackit.db')
    cursor = connecting.cursor()
    cursor.execute("""
        SELECT * FROM Account WHERE account_id = ? AND user_id = ?""", (account_id, user_id)
    )

    row = cursor.fetchone()
    connecting.close()

    if row is None:
        return None
    else:
        return {'name': row[2], 'bank': row[3], 'currency': row[4]}



#update account details -> similarly to update user details.
def update_account(account_id, user_id, name = None, bank = None, currency = None):
    connecting = sqlite3.connect('trackit.db')
    cursor = connecting.cursor()

    account = get_acc(account_id, user_id)
    if account is None:
        connecting.close()
        return 'No account is found.'
    
    if name is None:
        name = account['name']

    if bank is None:
        bank = account['bank']

    if currency is None:
        currency = account['currency']
    
    cursor.execute("""
        UPDATE Account
        SET account_name = ?, bank_name = ?, currency_unit =? 
        WHERE account_id = ? AND user_id = ?""", (name, bank, currency, account_id, user_id)
    )

    connecting.commit()
    connecting.close()
    return 'Successfully updated the information.'



#delete whole account row.
def delete_account(account_id, user_id):
    connecting = sqlite3.connect('trackit.db')
    cursor = connecting.cursor()

    account = get_acc(account_id, user_id)
    if account is None:
        connecting.close()
        return 'No account is found.'
    
    cursor.execute("""
        DELETE FROM Account
        WHERE account_id = ? AND user_id = ?""", (account_id, user_id)
    )

    connecting.commit()
    connecting.close()
    return 'Successfully deleted the account.'




def total_assets(user_id, target_curr):
    target_curr = target_curr.upper().strip()

    if target_curr not in supported_currencies:
        raise ValueError(f'Unsupported target currency. Supported currencies are: {", ".join(supported_currencies)}')
    
    connecting = sqlite3.connect('trackit.db')
    cursor = connecting.cursor()

    cursor.execute("""
        SELECT currency_unit, balance
        FROM Account
        WHERE user_id = ?""", (user_id,))
    
    user_currencies = cursor.fetchall()

    total = 0.0
    for curr in user_currencies:
        converted_balance = convert_amount(curr[1], curr[0], target_curr)
        total += converted_balance

    connecting.close()
    return total