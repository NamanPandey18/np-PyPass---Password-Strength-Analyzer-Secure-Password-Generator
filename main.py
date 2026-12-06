import string
import secrets
import getpass

class PyPass:
    def password_strength_analyzer(self,password):
        score = 0
        uppercase = False
        lowercase = False
        digit = False
        specialchar = False

        if len(password) < 8:
            print("Password Strength : Weak")
            return
        
        if len(password) >= 8 and len(password) < 12  :
            score+=1

        if len(password)>=12:
            score+=2 

        for letter in password :
            if letter.isupper():
                uppercase = True

            if letter.islower():
                lowercase = True

            if letter.isdigit():
                digit = True
                
            if not letter.isalnum() and letter!=" ":
                specialchar = True

        if uppercase :
            score+=1
        if lowercase :
            score+=1
        if digit :
            score+=1
        if specialchar:
            score+=1

        if score <=2 :
            print("Password Strength : Weak")

        elif score>2 and score <= 4 :
            print("Password Strength : Medium")

        else :
            print("Password Strength : Strong")



    def secure_password_generator(self,length):

        special_char = "!#$%&()*+,-.<=>?@[]^_`{|}~"
        password = secrets.choice(string.ascii_uppercase)
        password += secrets.choice(string.ascii_lowercase)
        password += secrets.choice(string.digits)
        password += secrets.choice(special_char)
        combined_pool = string.ascii_uppercase + string.ascii_lowercase + string.digits + special_char

        l = 4
        while True:
            password += secrets.choice(combined_pool)
            l += 1
            if l == length :
                break

        password = list(password)
        secrets.SystemRandom().shuffle(password)
        password = "".join(password)
        print("Your Password : ",password)

    def run (self):
        while True:
            print("=======================================================================")
            print("    PyPass - Password Strength Analyzer & Secure Password Generator")
            print("=======================================================================")
            print("Enter 1 : Password Strength Analyzer")
            print("Enter 2 : Secure Password Generator")
            print("Enter 3 : Exit")
            print("=======================================================================")
            try :
                choice = int(input("Enter number according to your work : "))
                if choice == 1 :
                    print("Password Strength Analyzer")
                    
                    while True:
                        password = getpass.getpass("Enter password that has to be analyse : ")

                        if not password:
                            print("Password cann't be empty")
                            continue
                        
                        else :
                            self.password_strength_analyzer(password)
                            break

                elif choice== 2 :
                    print("Secure Password Generator")
                    while True:
                        try:
                            length = int(input("Enter password length : "))
    
                            if not length :
                                print("Password cann't be empty")
                                continue
    
                            if length < 8 :
                                print("Password length must be equals to or greater than 8")
                                print("Try Again")
                                continue
    
                            else :
                                self.secure_password_generator(length)
                                break

                        except ValueError :
                            print("Invalid Input")

                elif choice == 3 :
                    print("THANKS FOR USING PyPass ")
                    break
                else :
                    print("Invalide Number")
                    print("Try again")
                    

            except ValueError as e :
                print("Invalide Input!!!")
                print("Error : ",e)

analyzer = PyPass()
analyzer.run()
