import random
import mysql.connector
from tabulate import tabulate

mycon = mysql.connector.connect(host='localhost', user='root', passwd='root', database='railway104')
cursor = mycon.cursor()
mycon.autocommit = True


def menu():
    ch = 1
    while ch == 1:
        print('\t\t--- WELCOME TO ONLINE RAILWAY RESERVATION SYSTEM ---\t\t')
        print('1. LOG IN')
        print('2. SIGN UP')
        print('3. DELETE ACCOUNT')
        print('4. EXIT')
        ch1 = int(input('ENTER YOUR CHOICE: '))
        if ch1 == 1:
            a = checking()
            if a == True:
                print('WELCOME')
                main()
            else:
                continue
        elif ch1 == 2:
            a = checking_1()
            if a == True:
                main()
            else:
                print('USERNAME OR PASSWORD ALREADY EXISTS')
                continue
        elif ch1 == 3:
            c = checking_2()
            if c == True:
                print('ACCOUNT DELETED')
                continue
            else:
                print('YOUR PASSWORD OR USER_NAME IS INCORRECT')
                continue
        elif ch1 == 4:
            print('THANK YOU FOR VISITING')
            break
        else:
            print('ERROR 404: PAGE NOT FOUND')
            break
        print('1. YES')
        print('2. NO')
        ch = int(input('DO YOU WANT TO CONTINUE OR NOT: '))


def main():
    print('1. YES')
    print('2. NO')
    c = int(input("DO YOU WANT TO CONTINUE OR NOT: "))
    while c == 1:
        print(' 1. TICKET BOOKING', "\n", '2. TICKET CHECKING', "\n", '3. TICKET CANCELLING', "\n", '4. ACCOUNT DETAILS', "\n", '5. LOG OUT')
        ch = int(input('ENTER YOUR CHOICE: '))
        if ch == 1:
            ticket_booking()
        elif ch == 2:
            ticket_checking()
        elif ch == 3:
            ticket_cancelling()
        elif ch == 4:
            checking_3()
        elif ch == 5:
            print('THANK YOU')
            break
        else:
            print('WRONG INPUT')
    else:
        print('THANK YOU FOR VISITING')


def ticket_booking():
    mycon.autocommit = True
    print("****** AVAILABLE TRAINS ******")
    g = "select * from train_details"
    cursor.execute(g)
    data = list(cursor.fetchall())
    a = ['TRAIN_NAME', 'TRAIN_NO', 'SOURCE', 'DESTINATION', 'AC1', 'AC2', 'AC3', 'SLEEPER']
    print(tabulate(data, headers=a, tablefmt="psql"))
    print("2365. DELHI EXPRESS")
    print("3425. GOA EXPRESS")
    print("1267. CHENNAI EXPRESS")
    print("2055. SABARMATI EXPRESS")
    x = input("ENTER THE TRAIN NO. FOR MORE TICKET OPTIONS: ")
    n = int(input("HOW MANY TICKETS YOU WANT?\n(YOU CAN BOOK ONLY 5 TICKETS): "))
    if n <= 5:
        if x == '2365':
            g = delhi()
            h = "JAIPUR"
            c1 = "DELHI"
            c2 = "DELHI EXPRESS"
        elif x == '3425':
            g = goa()
            h = "GOA"
            c1 = "AGRA"
            c2 = "GOA EXPRESS"
        elif x == '1267':
            g = chennai()
            h = "CHENNAI"
            c1 = "DELHI"
            c2 = "CHENNAI EXPRESS"
        elif x == '2055':
            g = sabarmati()
            h = "GUJARAT"
            c1 = "AGRA"
            c2 = "SABARMATI EXPRESS"
        else:
            print("INVALID OPTION")
            return

        pnrno = random.randint(1000, 3000)
        for i in range(n):
            b = input("ENTER THE PERSON'S NAME: ")
            c = input("ENTER THE AGE: ")
            print(' M=MALE', '\n', 'F=FEMALE', '\n', 'N=NOT TO MENTION')
            s = input("ENTER THE GENDER: ")
            s2 = "insert into railway values('{}','{}','{}','{}','{}','{}','{}','{}','{}','{}')".format(
                pnrno, b, c, x, c2, s, g[1], c1, h, g[0]
            )
            cursor.execute(s2)
        print('BOOKED SUCCESSFULLY')
        print("YOUR PNR NO. GENERATED IS :", pnrno)
    else:
        print("MAXIMUM 5 TICKETS ALLOWED AT A TIME")


def delhi():
    x = input("ENTER YOUR CHOICE OF TICKET (AC1/AC2/AC3/SLEEPER): ")
    if x in ('AC1', 'ac1'):
        print("YOU HAVE CHOSEN FIRST CLASS AC TICKET")
        s = 6000
    elif x in ('AC2', 'ac2'):
        print("YOU HAVE CHOSEN SECOND CLASS AC TICKET")
        s = 5000
    elif x in ('AC3', 'ac3'):
        print("YOU HAVE CHOSEN THIRD CLASS AC TICKET")
        s = 4000
    elif x in ('SLEEPER', 'sleeper'):
        print("YOU HAVE CHOSEN SLEEPER TICKET")
        s = 3000
    else:
        print("invalid option")
        s = 0
    print("your ticket price for each is ", s, "\n")
    return s, x


def sabarmati():
    x = input("ENTER YOUR CHOICE OF TICKET (AC1/AC2/AC3/SLEEPER): ")
    if x in ('AC1', 'ac1'):
        print("YOU HAVE CHOSEN FIRST CLASS AC TICKET")
        s = 9000
    elif x in ('AC2', 'ac2'):
        print("YOU HAVE CHOSEN SECOND CLASS AC TICKET")
        s = 8000
    elif x in ('AC3', 'ac3'):
        print("YOU HAVE CHOSEN THIRD CLASS AC TICKET")
        s = 7000
    elif x in ('SLEEPER', 'sleeper'):
        print("YOU HAVE CHOSEN SLEEPER TICKET")
        s = 5000
    else:
        print("invalid option")
        s = 0
    print("YOUR TOTAL TICKET PRICE FOR EACH IS", s, "\n")
    return s, x


def goa():
    x = input("ENTER YOUR CHOICE OF TICKET (AC1/AC2/AC3/SLEEPER): ")
    if x in ('AC1', 'ac1'):
        print("YOU HAVE CHOSEN FIRST CLASS AC TICKET")
        s = 10000
    elif x in ('AC2', 'ac2'):
        print("YOU HAVE CHOSEN SECOND CLASS AC TICKET")
        s = 9000
    elif x in ('AC3', 'ac3'):
        print("YOU HAVE CHOSEN THIRD CLASS AC TICKET")
        s = 8000
    elif x in ('SLEEPER', 'sleeper'):
        print("YOU HAVE CHOSEN SLEEPER TICKET")
        s = 7000
    else:
        print("invalid option")
        s = 0
    print("YOUR TOTAL TICKET PRICE FOR EACH IS", s, "\n")
    return s, x


def chennai():
    x = input("ENTER YOUR CHOICE OF TICKET (AC1/AC2/AC3/SLEEPER): ")
    if x in ('AC1', 'ac1'):
        print("YOU HAVE CHOSEN FIRST CLASS AC TICKET")
        s = 12000
    elif x in ('AC2', 'ac2'):
        print("YOU HAVE CHOSEN SECOND CLASS AC TICKET")
        s = 10000
    elif x in ('AC3', 'ac3'):
        print("YOU HAVE CHOSEN THIRD CLASS AC TICKET")
        s = 9000
    elif x in ('SLEEPER', 'sleeper'):
        print("YOU HAVE CHOSEN SLEEPER TICKET")
        s = 7000
    else:
        print("invalid option")
        s = 0
    print("YOUR TOTAL TICKET PRICE FOR EACH IS", s, "\n")
    return s, x


def ticket_checking():
    print('1. YES')
    print('2. NO')
    ch = int(input("WANT TO CHECK A TICKET: "))
    if ch == 1:
        pnrno = int(input('ENTER YOUR GENERATED PNR NO.: '))
        try:
            s1 = "select * from railway where pnr_no='{}'".format(pnrno)
            cursor.execute(s1)
            data = list(cursor.fetchall())
            a = ['PNRNO', 'P.NAME', 'AGE', 'TRAIN NO.', 'TRAIN NAME', 'GENDER', 'CLASS', 'SOURCE', 'DESTINATION', 'FARE']
            print(tabulate(data, headers=a, tablefmt='psql'))
        except:
            print('TICKET DOES NOT EXIST')
    elif ch == 2:
        print("THANK YOU FOR VISITING")
    else:
        print("ERROR 404: PAGE NOT FOUND")


def ticket_cancelling():
    print('1. YES')
    print('2. NO')
    ch = int(input("WANT TO CANCEL A TICKET: "))
    if ch == 1:
        pnrno = input('ENTER THE PNR NO: ')
        s1 = "delete from railway where pnr_no='{}'".format(pnrno)
        cursor.execute(s1)
        print("TICKET HAS BEEN CANCELLED")
    elif ch == 2:
        print("THANK YOU FOR VISITING")
    else:
        print('error 404: PAGE NOT FOUND')


def checking_2():
    a = input('USERNAME: ')
    b = input('PASSWORD: ')
    try:
        s1 = "select user_name from user_accounts where password='{}'".format(b)
        cursor.execute(s1)
        data = list(cursor.fetchall()[0])
        if data[0] == a:
            print('IS THIS YOUR ACCOUNT')
            x = ['FIRST NAME', 'LAST NAME', 'PHONE NUMBER', 'GENDER', 'DATE OF BIRTH', 'AGE']
            s1 = "select fname, iname, phno, gender, dob, age from user_accounts where password='{}'".format(b)
            cursor.execute(s1)
            data = list(cursor.fetchall()[0])
            for i in range(0, 6):
                print(x[i], '::', data[i])
            print('1. YES')
            print('2. NO')
            vi = int(input('ENTER YOUR CHOICE: '))
            if vi == 1:
                b1 = "delete from user_accounts where password='{}'".format(b)
                cursor.execute(b1)
                return True
            elif vi == 2:
                print('Sorry, retry')
            else:
                print('error 404: page not found')
        else:
            return False
    except:
        print('ACCOUNT DOES NOT EXIST')


def checking_1():
    f = input("FIRST NAME \t\t: ")
    l = input("LAST NAME \t\t: ")
    a = input('USER NAME \t\t: ')
    b = input('PASSWORD \t\t: ')
    c = input('RE-ENTER YOUR PASSWORD  : ')
    ph = input("PHONE NUMBER \t\t: ")
    print(' M=MALE', '\n', 'F=FEMALE', '\n', 'N=NOT TO MENTION')
    gen = input("ENTER YOUR GENDER \t: ")
    print("ENTER YOUR DATE OF BIRTH")
    d = input("DATE(DD): ")
    o = input("MONTH(MM): ")
    p = input("YEAR(YYYY): ")
    dob = d + '/' + o + '/' + p
    age = input('YOUR AGE \t\t: ')
    v = {'m': 'MALE', 'f': 'FEMALE', 'n': 'NOT TO MENTION', 'M': 'MALE', 'F': 'FEMALE', 'N': 'NOT TO MENTION'}
    if b == c:
        try:
            c1 = "insert into user_accounts values('{}','{}','{}','{}','{}','{}','{}','{}')".format(
                f, l, a, b, ph, v[gen], dob, age
            )
            cursor.execute(c1)
            print('WELCOME', f, '', l)
            return True
        except:
            print('USERNAME ALREADY EXISTS')
            return False
    else:
        print('BOTH PASSWORDS ARE NOT MATCHING')


def checking():
    a = input('USERNAME: ')
    b = input('PASSWORD: ')
    try:
        s1 = "select user_name from user_accounts where password='{}'".format(b)
        c1 = "select fname, iname from user_accounts where password='{}'".format(b)
        cursor.execute(c1)
        data1 = list(cursor.fetchall()[0])
        data1 = data1[0] + ' ' + data1[1]
        cursor.execute(s1)
        data = list(cursor.fetchall()[0])[0]
        if data == a:
            print('HII', data1)
            return True
        else:
            return False
    except:
        print('ACCOUNT DOES NOT EXIST')


def checking_3():
    a = input('USERNAME: ')
    b = input('PASSWORD: ')
    try:
        s1 = "select user_name from user_accounts where password='{}'".format(b)
        cursor.execute(s1)
        data = list(cursor.fetchall()[0])
        if data[0] == a:
            x = ['FIRST NAME', 'LAST NAME', 'PHONE NUMBER', 'GENDER', 'DATE OF BIRTH', 'AGE']
            s1 = "select fname, iname, phno, gender, dob, age from user_accounts where password='{}'".format(b)
            cursor.execute(s1)
            data = list(cursor.fetchall())
            print(tabulate(data, headers=x, tablefmt="psql"))
        else:
            return False
    except:
        print('ACCOUNT DOES NOT EXIST')


menu()