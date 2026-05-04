from dbconnection import cur_obj,db_conn_obj
from login import login 
class register:
    def __init__(self,name,acc_num,first_bal):
        tablecreation="""
        create table if not exists users(
        customerid int primary key auto_increment,
        name varchar(20) not null,
        acc_num varchar(20) unique,
        first_bal decimal(10,2) not null,
        password varchar(15) not null
        )
        """
        cur_obj.execute(tablecreation)
        p=input("enter password:--")
        c_p=input("enter confirm password")
        if p==c_p:
            query="insert into users(name,acc_num,first_bal,password)values(%s,%s,%s,%s)"
            d=(name,acc_num,first_bal,p)
            cur_obj.execute(query,d)
            db_conn_obj.commit()
            print("user registered successfully")
        if True:
            acc_number_login=input("enter account number:---")
            p_login=input("enter password to login")
            login(acc_number_login,p_login)

name=input("enter name:---")
acc_num=input("enter account number:---")
frst_bal=input("enter bal:---")
register(name,acc_num,frst_bal)





