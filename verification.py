from db import connection

con=connection()
cur=con.cursor()

def signup():
    name=input("enter the user_name:  ")
    password=input("enter the password:   ")
    role=input("enter the role(customer/admin):   ")
    cur.execute("insert into user(user_name,password,user_role) values(%s,%s,%s)",(name,password,role))
    
    cur.execute("select * from user where user_name=%s",(name,))
    data=cur.fetchone()

    account_type=input("enter the type of account(savings/current):  ")
    cur.execute('insert into account(user_id,account_type,account_bal) values(%s,%s,%s)',
                (data[0],account_type,50000))
    
    con.commit()
    con.close()

def login():
    name=input("enter the user_name:  ")
    password=input("enter the password:   ")
    cur.execute("select * from user where user_name=%s and password=%s",(name,password))
    data=cur.fetchone()
    if not data:
        return "wrong details"
    else:
        return data
    

