import sqlite3
from users import get_user



#create category function.
def create_category(user_id, name):
    connecting = sqlite3.connect('trackit.db')
    cursor = connecting.cursor()

    user = get_user(user_id)
    if user is None:
        connecting.close()
        return 'Invalid User ID.'
    
    cursor.execute("""
        SELECT category_id FROM Category
        ORDER BY category_id DESC
        LIMIT 1"""
    )

    result = cursor.fetchone()

    if result is None:
        new_cat_id = 'CAT0000001'
    else:
        current_cat_id = result[0]
        num_part = int(current_cat_id[3:])
        next_num = num_part + 1
        new_cat_id = f'CAT{next_num:07d}'

#try-except to catch errors relating to overlapping cat names
#as we create constraint in the SQL.
    try:
        cursor.execute("""
        INSERT INTO Category (category_id, user_id, category_name)
        VALUES (?, ?, ?)""", (new_cat_id, user_id, name)
        )
        connecting.commit()
    except sqlite3.IntegrityError:
        connecting.close()
        return 'A category with that name already exists.'

    connecting.close()
    return 'Your new category is created.'



#simple listing func like list_accounts.
def list_categories(user_id):
    connecting = sqlite3.connect('trackit.db')
    cursor = connecting.cursor()

    cursor.execute("""
        SELECT category_id, user_id, category_name 
        FROM Category
        WHERE user_id = ?""", (user_id,)
    )

    all_categories = cursor.fetchall()
    connecting.close()
    return all_categories



def get_cat(category_id, user_id):
    connecting = sqlite3.connect('trackit.db')
    cursor = connecting.cursor()
    cursor.execute("""
        SELECT * FROM Category 
        WHERE category_id = ? AND user_id = ?""", (category_id, user_id)
    )

    row = cursor.fetchone()
    connecting.close()

    if row is None:
        return None
    else:
        return {'name': row[2]}



#update cat details -> similarly to update user, account details.
def update_cat(user_id, category_id, name = None):
    connecting = sqlite3.connect('trackit.db')
    cursor = connecting.cursor()

    category = get_cat(category_id, user_id)
    if category is None:
        connecting.close()
        return 'No category is found.'
    
    if name is None:
        name = category['name']

    try:
        cursor.execute("""
        UPDATE Category
        SET category_name = ? 
        WHERE category_id = ? AND user_id = ?""", (name, category_id, user_id)
        )
        connecting.commit()
    except sqlite3.IntegrityError:
        connecting.close()
        return 'A category with that name already exists.'

    connecting.close()
    return 'Successfully updated the information.'



#delete whole account row.
def delete_cat(category_id, user_id):
    connecting = sqlite3.connect('trackit.db')
    cursor = connecting.cursor()

    category = get_cat(category_id, user_id)
    if category is None:
        connecting.close()
        return 'No category is found.'
    
    cursor.execute("""
        DELETE FROM Category
        WHERE category_id = ? AND user_id = ?""", (category_id, user_id)
    )

    connecting.commit()
    connecting.close()
    return 'Successfully deleted the category.'