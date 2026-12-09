import mysql.connector

db = mysql.connector.connect(host='localhost', user='root', password='root')
c = db.cursor()

c.execute("create database if not exists railway104")
c.execute("use railway104")

c.execute("""
create table if not exists railway(
    PNR_No varchar(10),
    pname varchar(30),
    Age integer,
    Train_No varchar(10),
    train_name varchar(30),
    gender varchar(10),
    class varchar(10),
    source varchar(20),
    destination varchar(30),
    fare integer
)
""")

c.execute("""
create table if not exists user_accounts(
    fname varchar(20),
    iname varchar(20),
    user_name varchar(10) unique,
    password varchar(10),
    phno varchar(11),
    gender varchar(1),
    dob varchar(15),
    age varchar(3)
)
""")

c.execute("""
create table if not exists train_details(
    Train_Name varchar(30),
    Train_No varchar(20) primary key,
    Source varchar(30),
    Destination varchar(30),
    Ac1 varchar(20),
    Ac2 varchar(20),
    Ac3 varchar(20),
    sleeper varchar(10)
)
""")

try:
    c.execute("insert into train_details values ('Delhi express','2365','Delhi','Jaipur','6000','5000','4000','4000')")
    c.execute("insert into train_details values ('Goa express','3425','Agra','Goa','10000','9000','8000','7000')")
    c.execute("insert into train_details values ('Chennai express','1267','Delhi','Chennai','12000','10000','9000','7000')")
    c.execute("insert into train_details values ('Sabarmati express','2055','Agra','Gujarat','9000','8000','7000','5000')")
    db.commit()
    print("Database and tables created successfully!")
except:
    print("~~~ WELCOME TO RAILWAY RESERVATION PROJECT ~~~")