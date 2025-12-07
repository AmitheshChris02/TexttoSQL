import sqlite3


connection  = sqlite3.connect("pr_report.db")

cursor = connection.cursor()

tabel_info = """

create table prreport(pr_id int(20), requested_by varchar(25), location varchar(25), 
product_name varchar(25), product_id int(10), 
approved_by varchar(25), vendor varchar(25), approval_status int(1))


"""

cursor.execute(tabel_info)

cursor.execute(''' Insert into prreport values(001,'Amithesh','Mylapore','apple',01,'Adhib','insfusion',1)''')
cursor.execute(''' Insert into prreport values(002,'Hari','Perambur','orange',02,'Giri','ffservices',1)''')
cursor.execute(''' Insert into prreport values(003,'Amithesh','Alwarpet','pineapple',03,'Chris','amazon',1)''')
cursor.execute(''' Insert into prreport values(004,'Aditya','Mylapore','watermelon',04,'Geena','devalt',1)''')
cursor.execute(''' Insert into prreport values(005,'Caren','Porur','grapes',05,'Maria','zepto',1)''')
cursor.execute(''' Insert into prreport values(006,'Amithesh','Ramapuram','grapes',05,'Ami','gssprojects',1)''')
cursor.execute(''' Insert into prreport values(007,'Caren','Kolapakkam','apple',06,'Novena','insfusion',1)''')


print("Records are inserted!!")

data = cursor.execute('''select * from prreport where approval_status = 1''')

for row in data:
    print(row)

connection.commit()
connection.close()