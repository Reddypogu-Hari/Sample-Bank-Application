class Swiss_Bank():
    IFSC=123456
    Branch_Code=1
    Location='Marathahalli'
    def __init__(self,name,Acc_no,Mob_no,pin,Bal):
        self.name=name
        self.acc_no=Acc_no
        self.contact=Mob_no
        self.Bal=Bal
        self.pin=pin
    def Details(self):
        print(f'Name of the user is {self.name}')
        print(f'Account Number of the user is {self.acc_no}')
        print(f'Mobile Number of the user is {self.contact}')     
    def Check_Bal(self):
        count=3
        while count!=0:
            print(f'Number of Availble Attemps are: {count}')
            if self.Take_password()==self.pin:
                print(f'Available Balance is:{self.Bal}')
                print("Transaction Done.....")
                break
            else:
                print("Invalid pin")
                count=count-1
        else:
            print("Please Try again after 24 hours")
    def Deposite(self):
        count=3
        while count!=0:
            print(f'Number of Available Attemps are: {count}')
            if self.Take_password()==self.pin:         
                money=int(input("Enter the amount to deposite:"))
                if 100<=money<=4000:
                    if money%100==0:
                        self.Bal+=money
                        print(f'Available Balance is {self.Bal}')
                        print("Transaction Done...")
                        break
                    else:
                        print("Please check the denominations")
                else:
                    print("Invalid Money")
            else:
                print("Invalid Pin")
                count=count-1
        else:
            print("Please Try again after 24 hours")
    def WithDrawn(self):
        count=3
        while count!=0:
            if self.Take_password()==self.pin: 
                money=int(input("Enter the amount to withdrawn:"))
                if 100<=money<=20000:
                    if money%100==0:
                        self.Bal-=money
                        print(f'Available Balance is {self.Bal}')
                        print("Transaction Done...")
                        
                    else:
                        print("Please check the denominations")
                else:
                    print("Invalid money")
            else:
                print("Invalid pin")
                count=count-1
        else:
            print("Please Try again after 24 hours")
    @classmethod
    def Change(cls):
        cls.Location='Nellore'
    @staticmethod
    def Take_password():
        password=int(input("Enter the password:"))
        return password
cust1=Swiss_Bank('Poojitha',1234567,9963831794,1111,100000)
cust2=Swiss_Bank('Rohita',1256366747,9347724225,2222,5000)
cust3=Swiss_Bank('Rapunzel',56673728,7569531699,3333,45000)
cust2.WithDrawn()

