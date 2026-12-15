from budgets import budget_status

print(budget_status(1, 'CAT0000001')) #expect be over remaining be = 1500 - 3504.5 for week and month is = 1000 - 3504.5
#actually the correct ans for prediction is full budget remains as the expenses are alr from sept, now it is dec

print(budget_status(2, 'CAT0000001'))   # user 2 → expect: No category is found.