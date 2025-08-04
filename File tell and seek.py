try:
    with open("Myfile.txt","r")as Myfile:
        a=Myfile.read(15)
        print(a)
        print(Myfile.tell())
        print(Myfile.seek(20))
        print(Myfile.readlines())
        print(Myfile.seek(0))
        b=Myfile.read()
        print(len(b))
except Exception as e:
    print("Error occurred as : ",e)
finally:
    print("The program that excuted")