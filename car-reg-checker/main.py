##       main        ##
import math 
import requests
def main():
    print("welcome to the car registartion checker this is a purely backend application.\n\n")
    print("please enter a registration :\n\n")
    REG =str(input())

    while not REG.isalnum() or len(REG) > 7 or REG.count(" ") > 1 :
                
                print("\033[31m\n\t INVALID REGISTRATION \n\n\033[0m")
                print("please enter a registration :\n\n")  ## validating inputs
                REG = str(input())

    print("\033[32m\n\t VALID REGISTRATION \n\n\033[0m")  ## changes colour to green 



    
    




if __name__ == "__main__":
    main()