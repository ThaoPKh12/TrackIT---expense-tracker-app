#import necessary library
import sqlite3
import hashlib #this library encodes password from normal reading letters to byte ranges.



#NOTICE: ERROR HANDLING WITH ALR REGISTERED EMAIL LATER.
def create_user(name, email, dob, password):
    connecting = sqlite3.connect("trackit.db")
    cursor = connecting.cursor()
    #input the methods into a hashed object for the password -> hashed replace password position from now.
    hashed = hashlib.sha256(password.encode('utf-8')).hexdigest()
#2. hashlibrary, sha256 -> the hasing algorithm (256-bit output - fixed 64 hex-char).
#1. encode the password into byte using the UTF-8 char encoding standard.
#3. hash object from step 2 is not human-readable -> converts into a hexadecimal string -> actual value stored in password column.

#call the cursor to execute the insert command from py to sqlite 3 file.
    try:
        cursor.execute("""
        INSERT INTO User (user_fname, user_email, user_dob, user_password)
        VALUES (?, ?, ?, ?)""", (name, email, dob, hashed)
        )
        connecting.commit()
        return 'Successfully created new account!'
    except sqlite3.IntegrityError:
        return 'That email is already registered.'
    finally:
        connecting.close()

#testing for create_user function
#create_user('Eddy', 'eddy@test.com', '2006-06-12', 'Hanoi123@')



def log_in(email, password):
    connecting = sqlite3.connect('trackit.db')
    cursor = connecting.cursor()
    hashed = hashlib.sha256(password.encode('utf-8')).hexdigest()

#similar cursor pulling command as text and parameter in py file -> call for data from sql file.
    cursor.execute("""
        SELECT * FROM User WHERE user_email = ?;""", (email,) 
    )

#fetchone() method to fetch 1 matching row (got fetchall(), fetchmany())
#store it into row object.
    row = cursor.fetchone()
    connecting.close()

#cases where row is found or not and password matches or not.    
    if row is None:
        return 'Sorry, email account not found.'
    elif hashed != row[4]:
        return 'Wrong password.'
    else: 
        return row[0]

#testing for log_in function 
#print(log_in('eddy@test.com', 'Hanoi123@'))
#print(log_in('eddy@test.com', 'wrongpassword'))
#print(log_in('eddy@gmail.com', 'Hanoi123@'))



#function mostly for computer and system to read, user won't interact with this.
def get_user(user_id):
    connecting = sqlite3.connect('trackit.db')
    cursor = connecting.cursor()
    cursor.execute("""
        SELECT * FROM User WHERE user_id = ?""", (user_id,)
    )

    row = cursor.fetchone()
    connecting.close()

    if row is None:
        return None
    else:
        return {'name': row[1], 'email': row[2], 'dob': row[3]}



#to update details of user if they want.
def update_user(user_id, name = None, email = None, dob = None):
    #these are set to None so that we retrieve data from get_user method
    #if any range is None -> auto set alr.
    connecting = sqlite3.connect('trackit.db')
    cursor = connecting.cursor()
    
    user = get_user(user_id)
    if user is None:
        connecting.close()
        return 'Invalid User ID.'
    
    if name is None:
        name = user['name']
    
    if email is None: 
        email = user['email']
    
    if dob is None:
        dob = user['dob']

    #update statement from SQL
    cursor.execute("""
        UPDATE User 
        SET user_fname = ?, user_email = ?, user_dob = ?
        WHERE user_id = ?;""", (name, email, dob, user_id)
    )

    connecting.commit()
    connecting.close()
    return 'Successfully updated the information.'
