import sqlite3
from categories import get_cat
from datetime import date, timedelta #import date and timedelta classes from the datetime module

period_types = ['week', 'month']

def set_budget(user_id, category_id, amount, period_type, start_date):
#check against the allowed type of period to be inserted to the budget
    period_type = period_type.lower().strip()
    if period_type not in period_types:
        return f"Unsupported period type. Supported period types are: {', '.join(period_types)}"
    
    connecting = sqlite3.connect('trackit.db')
    cursor = connecting.cursor()

    cat = get_cat(category_id, user_id)
    if cat is None:
        connecting.close()
        return 'No category is found.'

#check if there is an existing budget for the same category and period type that has no end date (i.e., still active)
    cursor.execute("""
        SELECT budget_id FROM Budget
        WHERE category_id = ? AND period_type = ? AND end_date IS NULL""", (category_id, period_type)
    )

    output = cursor.fetchone()

#if there is an existing budget, update its end_date to the new start_date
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

def spent_in_period(category_id, start_date, end_date):
    if start_date > end_date:
        return 'Invalid date range. Start date must be before or equal to end date.'
    
    connecting = sqlite3.connect('trackit.db')
    cursor = connecting.cursor()

    if category_id is None:
        connecting.close()
        return 'Invalid category chosen.'
    else:
        cursor.execute("""
        SELECT SUM(expense_amount) FROM Expense
        WHERE category_id = ? AND expense_date BETWEEN ? AND ?""", (category_id, start_date, end_date)
        )
    
    total_spent = cursor.fetchone()[0] #fetchone returns a tuple, so we take the first element

    connecting.close()
    return total_spent if total_spent is not None else 0.0

def budget_status(user_id, category_id):
    cat = get_cat(category_id, user_id)
    if cat is None:
        return 'No category is found.'

    connecting = sqlite3.connect('trackit.db')
    cursor = connecting.cursor()

    cursor.execute("""
        SELECT budget_amount, period_type FROM Budget
        WHERE category_id = ? AND end_date IS NULL""", (category_id,)
    )

    result = cursor.fetchall() #fetchall returns a list of tuples
    connecting.close()

    if len(result) == 0:
        return 'No active budget found for this category.'
    
    today = date.today() #get today's date

    status = []

    for amount, period_type in result:
        if period_type == 'week':
            start = today - timedelta(days=today.weekday()) #get the start of the week (Monday)
            #timedelta is a class that represents a duration, the difference between two dates or times.
            #here it would be or e.g 2026-12-15 - 1 days = 2026-12-14 (Monday)
            end = start + timedelta(days=6) #get the end of the week (Sunday)
            day_left = 7 - today.weekday()
        else:
            if today.month == 12:
                next_month = date(today.year + 1, 1, 1) 
        #calculate using minus operator between two date objects, which returns a timedelta object, 
        #and we take the days attribute to get the number of days left by using .days
            else:
                next_month = date(today.year, today.month + 1, 1)
            start = date(today.year, today.month, 1) #get the start of the month (1st day)
            end = next_month - timedelta(days=1) #get the end of the month (last day) from the first day of the next month minus 1 day
            day_left = (next_month - today).days
    
        spent = spent_in_period(category_id, start.isoformat(), end.isoformat())
        remain_budget = amount - spent

        if remain_budget >= 0:
            output = f'You have {remain_budget} left for this {period_type} budget.'
        else:
            output = f'You have exceeded your {period_type} budget by {remain_budget - amount}.'

        status.append({'period': period_type, 'budget': amount, 'spent': spent, 'day_left': day_left, 'remaining_budget': remain_budget})
    return status
    #return f'Budget: {amount} | Period: {period_type} | Spent: {spent} | Remaining: {remain_budget}. \n{output}'






    
        


        
        
        


    
    



