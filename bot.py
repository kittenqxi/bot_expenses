import sqlite3
ui=1
conn=sqlite3.connect('expenses.db')
c=conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS expenses (
id INTEGER PRIMARY KEY AUTOINCREMENT,
user INTEGER,
amount REAL,
category TEXT,
date DATE,
comment TEXT
)
''')
conn.commit()
conn.close()
def check_input(a):
    if (a.replace('.', '', 1).isdigit() and a.count('.')<=1) and (float(a)*100)%1==0 and float(a)>0:
        return float(a)
    return False
def check_index(b, user):
    if b.isdigit() and int(b) > 0:
        conn=sqlite3.connect('expenses.db')
        c=conn.cursor()
        c.execute('SELECT id FROM expenses WHERE id=? AND user=?', (int(b), user))
        row=c.fetchone()
        conn.close()
        if row is not None:
            return int(b)
    return False
def check_date(d):
    d=d.strip()
    d=d.replace('-', '.').replace('/', '.')
    parts=d.split('.')
    if len(parts)==3:
        day, month, year=parts
        if len(day)==2 and len(month)==2 and len(year)==4:
            if day.isdigit() and month.isdigit() and year.isdigit():
                day_i=int(day)
                month_i=int(month)
                year_i=int(year)
                if 1000<=year_i<=9999 and 1<=month_i<=12:
                    if month_i==2:
                        if(year_i%4==0 and year_i%100!=0) or (year_i%400==0):
                            max_days=29
                        else:
                            max_days=28
                    elif month_i in (4, 6, 9, 11):
                        max_days=30
                    else:
                        max_days=31
                    if 1<=day_i<=max_days:
                        return f'{day}.{month}.{year}'
    return False
def print_expenses(rows):
    for num, (exp_id, amount, category, comment, date) in enumerate(rows, 1):
        print(f'{num}. Amount: {amount} / Category: {category} / Comment: {comment} / Date: {date}')
def get_sum(user):
    conn=sqlite3.connect('expenses.db')
    c=conn.cursor()
    c.execute('SELECT SUM(amount) FROM expenses WHERE user=?', (user,))
    (total,)=c.fetchone()
    conn.close()
    return total
def get_max(user):
    conn=sqlite3.connect('expenses.db')
    c=conn.cursor()
    c.execute('SELECT MAX(amount) FROM expenses WHERE user=?', (user,))
    (max_val,)=c.fetchone()
    conn.close()
    return max_val
def get_min(user):
    conn=sqlite3.connect('expenses.db')
    c=conn.cursor()
    c.execute('SELECT MIN(amount) FROM expenses WHERE user=?', (user,))
    (min_val,)=c.fetchone()
    conn.close()
    return min_val
def add_expense(user, value, category, date_str, text_comment):
    if category=='':
        category='No category'
    if text_comment=='':
        text_comment='No comment'
    conn=sqlite3.connect('expenses.db')
    c=conn.cursor()
    c.execute('INSERT INTO expenses (user, amount, category, date, comment) VALUES (?, ?, ?, ?, ?)', (user, value, category, date_str, text_comment),)
    conn.commit()
    conn.close()
    print('Expense added')
def show_expenses(user):
    conn=sqlite3.connect('expenses.db')
    c=conn.cursor()
    c.execute('SELECT id, amount, category, comment, date FROM expenses WHERE user=?', (user,),)
    row=c.fetchall()
    conn.close()
    return row
def delete_expense(exp_id, user):
    conn=sqlite3.connect('expenses.db')
    c=conn.cursor()
    c.execute('DELETE FROM expenses WHERE id=? AND user=?', (exp_id, user))
    conn.commit()
    conn.close()
    print('Expense deleted')
def get_count(user):
    conn=sqlite3.connect('expenses.db')
    c=conn.cursor()
    c.execute('SELECT amount FROM expenses WHERE user=?', (user,))
    row=c.fetchall()
    conn.close()
    return len(row)
def start(user):
    while True:
        print('1 - show the amount of expenses')
        print('2 - show maximum expense')
        print('3 - show minimum expense')
        print('5 - add new expenses')
        print('7 - show all expenses')
        print('8 - delete expense')
        print('12 - count expenses')
        print('0 - exit')
        print()
        choise=input('Select an option: ')
        if choise=='1':
            total=get_sum(user)
            if total is None:
                print('List is empty')
            else:
                print('Amount of expenses:', total)
        elif choise=='2':
            max_val=get_max(user)
            if max_val is None:
                print('List is empty')
            else:
                print('Max expense:', max_val)
        elif choise=='3':
            min_val=get_min(user)
            if min_val is None:
                print('List is empty')
            else:
                print('Min expense:', min_val)        
        elif choise=='5':
            while True:
                value_raw=input('Enter new expense: ')
                value=check_input(value_raw)
                if value is not False:
                    category=input('Enter category: ')
                    while True:
                        date_raw=input('Enter date: ')
                        date_str=check_date(date_raw)
                        if date_str is not False:
                            break
                        print('Input error, enter valid date (dd.mm.yyyy)')
                    text_comment=input('Enter comment: ')
                    add_expense(user, value, category, date_str, text_comment)
                    break
                print('Input error, enter another number')
        elif choise=='7':
            row=show_expenses(user)
            if not row:
                print('List is empty')
            else:
                print_expenses(row)
        elif choise=='8':
            row=show_expenses(user)
            if not row:
                print('List is empty')
            else:
                print_expenses(row)
                while True:
                    num_raw=input('Enter number to delete: ')
                    if num_raw.isdigit() and 1<=int(num_raw)<=len(row):
                        real_id=row[int(num_raw)-1][0]
                        delete_expense(real_id, user)
                        break
                    print('Input error, enter a number from the list')
        elif choise=='12':
            print('Count:', get_count(user))
        elif choise=='0':
            print('Bye bye')
            break
        else:
            print("We don't have this choise, try again")
start(ui)
