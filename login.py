from dbconnection import cur_obj,db_conn_obj
class login:
    def __init__(self,accountn,password):
        querytofetchdata="select * from users"
        cur_obj.execute(querytofetchdata)
        usersData=cur_obj.fetchall()
        for i in usersData:
            if i[2]==i[4]:
                from dashboard import dashboard
                dashboard(i)
                break
            else:
                print("customer not found")
                
        print("login class")
accN=input("enter acc number:--")
p=input("enter password:---")
login(accN,p)
            
