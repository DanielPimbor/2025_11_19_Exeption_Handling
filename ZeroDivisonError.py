try:
    osztando = int(input('Add meg az osztandót! '))
    oszto = int(input('Add meg az osztót! '))
    print(f'A két szám hányadosa: {osztando/oszto}')

except ZeroDivisionError as e:
    print(e)
    print("ZeroDivisionError: Nullával nem oszthatunk")
