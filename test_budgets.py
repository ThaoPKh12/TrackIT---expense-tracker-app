from budgets import set_budget

print(set_budget(1, 'CAT0000001', 1000, 'week', '2026-09-15'))
print(set_budget(1, 'CAT0000001', 1500, 'week', '2026-09-30')) #probably error raised
print(set_budget(1, 'CAT0000001', None, 'week', '2026-09-15')) #cannot create
print(set_budget(1, 'CAT9999999', 1000, 'week', '2026-09-15')) #no cat is found
print(set_budget(1, 'CAT0000001', 1000, 'month', '2026-09-15')) #fine




