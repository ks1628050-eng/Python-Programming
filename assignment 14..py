day = int(input("enter a day :  "))
month = int(input("enter a month : "))
year = int(input("enter a year : "))

if month < 1 or month > 12:
    print("date is invalid")
elif day < 1:
    print("date is invalid")
elif month in (1,3,5,7,8,10,12):
    if day <=31:
        print("date is valide")
    else:
        print("not valide ")    

elif month in (4,6,9,11):
    if day <=30:
        print("date is valide")
    else:
        print("not valide")    
elif month == 2:
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        if day <=29:
            print("date is valide")
        else:
            print("not valide")    
    else:
        if day <=28:
            print("date is valide")
        else:
            print("not valide")      
    







