try:
    with open("Myfile.txt","w+",encoding="utf-8")as Myfile:
        print(Myfile.write("Hello world"))
except Exception as e:
    print("the error occurred : ",e)
