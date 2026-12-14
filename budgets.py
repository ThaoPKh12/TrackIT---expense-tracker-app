import sqlite3
from categories import get_cat

period_types = ['week', 'month']

def set_budget(user_id, category_id, amount, period_type, start_date):
    period_type = period_type.lower().strip()

    if period_type not in period_types:
        return f"Unsupported period type. Supported period types are: {', '.join(period_types)}"
    
    connecting = sqlite3.connect('trackit.db')
    cursor = connecting.cursor()

    cat = get_cat(category_id, user_id)
    if cat is None:
        connecting.close()
        return 'No category is found.'

    cursor.execute("""
        SELECT budget_id FROM Budget
        WHERE category_id = ? AND period_type = ? AND end_date IS NULL""", (category_id, period_type)
    )

    output = cursor.fetchone()

    if output is not None:
        cursor.execute("""
            UPDATE Budget SET end_date = ? 
            WHERE budget_id = ?""", (start_date, output[0])
        )

#find the most recent budget_id 
    cursor.execute("""
        SELECT budget_id FROM Budget
        ORDER BY budget_id DESC
        LIMIT 1""" #keep only the first one, which is the highest as the order is desc
    )

    result = cursor.fetchone() #would look like this: result = ('BUD0000003',) for e.g

    if result is None:
        new_budget_id = 'BUD0000001' #if no budget yet, starts with this one
    else:
        current_budget_id = result[0] #separate the string out of the tuple (like list/array stuff)
        num_part = int(current_budget_id[3:]) #take the number part of the string and convert to int
        next_num = num_part + 1 #add 1
        new_budget_id = f'BUD{next_num:07d}' #format the upcoming budget_id to be BUD wiht the next number
        #:07d means 7 digits, padded with 0s if necessary
    
    try:
        cursor.execute("""
            INSERT INTO Budget(budget_id, category_id, budget_amount, period_type, start_date)
            VALUES (?, ?, ?, ?, ?)""", (new_budget_id, category_id, amount, period_type, start_date)
        )
        connecting.commit()
    except sqlite3.IntegrityError: #Integrity Error -> if it broke the constraint of the SQL
        connecting.close()
        return 'The budget could not be saved.'
    
    connecting.close()
    return 'Your new budget is created.'