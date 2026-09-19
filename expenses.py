import sqlite3 
from accounts import get_acc
from categories import get_cat

def add_expense(account_id, category_id, user_id, date, amount, detail):
    connecting = sqlite3.connect('trackit.db')
    cursor = connecting.cursor()

    account = get_acc(account_id, user_id)
    if account is None:
        connecting.close()
        return 'Invalid account chosen.'
    
    category = get_cat(category_id, user_id)
    if category is None:
        connecting.close()
        return 'Invalid category chosen.'
    
    cursor.execute("""
        INSERT INTO Expense(account_id, category_id, expense_date, expense_amount, expense_detail)
        VALUES (?, ?, ?, ?, ?)""", (account_id, category_id, date, amount, detail)
    )

    connecting.commit()
    connecting.close()
    return 'New transaction recorded.'



def list_expenses(account_id):
    connecting = sqlite3.connect('trackit.db')
    cursor = connecting.cursor()

    cursor.execute("""
        SELECT expense_id, account_id, expense_date, expense_amount, expense_detail
        FROM Expense
        WHERE account_id = ?
        ORDER BY expense_date DESC""", (account_id,)
    )

    all_expenses = cursor.fetchall()
    connecting.close()
    return all_expenses



def filter_expenses_by_category(category_id):
    connecting = sqlite3.connect('trackit.db')
    cursor = connecting.cursor()
    
    cursor.execute("""
        SELECT expense_id, category_id, expense_date, expense_amount, expense_detail 
        FROM Expense
        WHERE category_id = ?""", (category_id,)
    )

    all_filtering_expenses = cursor.fetchall()
    connecting.close()
    return all_filtering_expenses



def filter_expenses_by_date(start, end):
    connecting = sqlite3.connect('trackit.db')
    cursor = connecting.cursor()

    cursor.execute("""
        SELECT expense_id, expense_date, expense_amount, expense_detail 
        FROM Expense
        WHERE expense_date BETWEEN ? AND ?""", (start, end)
    )

    all_filtering_expenses = cursor.fetchall()
    connecting.close()
    return all_filtering_expenses



def get_expense(expense_id):
    connecting = sqlite3.connect('trackit.db')
    cursor = connecting.cursor()

    cursor.execute("""
        SELECT expense_date, expense_amount, expense_detail FROM Expense WHERE expense_id = ?""", (expense_id,)
    )

    row = cursor.fetchone()
    connecting.close()

    if row is None:
        return None
    else:
        return {'date': row[0], 'amount': row[1], 'detail': row[2]}



def edit_expense(expense_id, date = None, amount = None, detail = None):
    connecting = sqlite3.connect('trackit.db')
    cursor = connecting.cursor()

    expense = get_expense(expense_id)
    if expense is None:
        connecting.close()
        return 'Expense not found.'
    
    if date is None:
        date = expense['date']

    if amount is None:
        amount = expense['amount']

    if detail is None:
        detail = expense['detail']
    try:
        cursor.execute("""
        UPDATE Expense
        SET expense_date = ?, expense_amount = ?, expense_detail =? 
        WHERE expense_id = ?""", (date, amount, detail, expense_id)
        )
    except sqlite3.Error:
        connecting.close()
        return 'There might be errors with amount format entered.'

    connecting.commit()
    connecting.close()
    return 'Successfully updated the information.'
    

    
def delete_expense(expense_id):
    connecting = sqlite3.connect('trackit.db')
    cursor = connecting.cursor()

    expense = get_expense(expense_id)
    if expense is None:
        connecting.close()
        return 'Expense not found.'
    
    cursor.execute("""
        DELETE FROM Expense
        WHERE expense_id = ?""", (expense_id,)
    )

    connecting.commit()
    connecting.close()
    return 'Successfully deleted the expense.'
