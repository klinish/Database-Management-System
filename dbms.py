import sqlite3 as s
rollnos = []
names = []
mark = []
def inp():
	rollno = int(input("id"))
	for i in rollnos:
		if i == rollno:
			exit()
	rollnos.append(rollno)
	name = input("name")
	for i in names:
		if i == name:
			exit()
	names.append(name)
	marks = int(input("marks"))
	for i in mark:
		if i == marks:
			exit()
	mark.append(marks)

	conn = s.connect("database1.db")
	cur = conn.cursor()

	cur.execute('''create table if not exists students(
	id integer,
	name text,
	marks integer)''')
	cur.execute('''
	insert into students (id,name,marks) values (?,?,?)''',(rollno,name,marks))
	cur.execute('''select * from students''')
	conn.commit()
	rows = cur.fetchall()
	print(rows)
	option = input(" do u want to continue: y/n")
	if option == 'y':
		inp()
	if option =='n':
		exit()
	conn.close()
inp()