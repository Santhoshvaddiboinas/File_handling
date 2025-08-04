try:
    with open("myfile2.txt","r+")as Myfile:
        with open("Myfile.txt","a")as Myfile1:
            a=Myfile.read()
            print(Myfile1.write("\n"+a))
except Exception as e:
    print("Error occurred as : ",e)
finally:
    print("The program excuted ")