try:
    with open("Myfile.txt","r")as Myfile:
        print(Myfile.readline())
        print(Myfile.read())
        print(Myfile.read(10))
except Exception as e:
    print("Invalid error :",e)