try:
    #Risky code
    no1 = int(input('Enter number 1'))
    no2 = int(input('Enter number 2'))
    print(no1 // no2)
except ZeroDivisionError as z:
    print('i am in zero div',z)
except ValueError as e :
    print('print i am in value error',e)
except Exception as E:
    print('print i am in exception as ',E)
