try:
    with open("myfile2.txt","w+")as Myfile:
        a=("HELLO PYTHON!\n"
           "WELCOME TO PYTHON\n"
           "WRITE A PROGRAM\n")
        print(Myfile.write(a))
except Exception as e:
    print("Error ocurred as : ",e)
finally:
    print("The excution completed")
