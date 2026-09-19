import sqlite3
connecting = sqlite3.connect('trackit.db')
cursor = connecting.cursor()
cursor.execute("DELETE FROM Expense;")
connecting.commit()
connecting.close()

from expenses import add_expense, list_expenses, filter_expenses_by_category, filter_expenses_by_date

print(add_expense('A000000001', 'CAT0000001', 1, '2026-09-15', 3500, 'Buying new Macbook'))
print(add_expense('A000000001', 'CAT0000002', 1, '2026-09-14', 100, 'Dinner for 4'))
print(add_expense('A000000001', 'CAT0000001', 1, '2026-09-13', 4.5, 'Cafe'))
print(add_expense('A000000001', 'CAT0000002', 1, '2026-09-12', 770, 'Electricity bill'))

print(add_expense('A000000002', 'CAT0000001', 1, '2026-09-11', 20, 'Wrong account'))
      
print(add_expense('A000000001', 'CAT0000003', 1, '2026-09-11', 15, 'Wrong account'))

print(list_expenses('A000000001'))

print(filter_expenses_by_category('CAT0000001'))
print(filter_expenses_by_category('CAT0000002'))

print(filter_expenses_by_date('2026-09-10', '2026-09-14'))