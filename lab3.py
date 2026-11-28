import sys 

def insurance(name,age,amount):
 if float(age)<30:
    premium=2*float(amount)/100
 elif float(age)<50 and float(age)>30:
    premium=3*float(amount)/100
 elif float(age)>50:
    premium=5*float(amount)/100
 return f"name={name}\nage={age}\namount={amount}\npremium={premium}\n"
if __name__=="__main__":
    name=sys.argv[1]
    age=sys.argv[2]
    amount=sys.argv[3]
    print(insurance(name,age,amount))


 
    

