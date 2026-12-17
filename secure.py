import random 
import secrets
from cryptography.fernet  import Fernet
# =========================================================================
# LINE 1 SE YAHAN SE PASTE KAREIN (AUTO-DEBUGGED & CRASH-PROOF VERSION)
# =========================================================================
import streamlit as st
import builtins
import sys
import os
import time

# 1. Page Setup aur Clean Modern Design
st.set_page_config(page_title="My Live Project", page_icon="🔐", layout="centered")

st.markdown("""
    <style>
    .stTextInput > div > div > input {
        border-radius: 8px;
        border: 1px solid #4CAF50;
    }
    .output-box {
        background-color: #1E1E2E;
        color: #E0E0E0;
        padding: 12px 16px;
        border-radius: 8px;
        border-left: 4px solid #4CAF50;
        margin-bottom: 8px;
        font-family: monospace;
        word-wrap: break-word; /* Lamba encrypted code screen se bahar nahi jayega */
    }
    </style>
""", unsafe_allow_html=True)

st.title("🔐 My Live Project")
st.caption("Multi-Protocol Password Security & Encryption System")
st.divider()

# 2. Auto-Debugged Print System
def web_print(*args, **kwargs):
    # Agar encrypted output bytes (b'...') mein ho toh saaf text banayega
    clean_parts = []
    for item in args:
        if isinstance(item, bytes):
            clean_parts.append(item.decode('utf-8', errors='ignore'))
        else:
            clean_parts.append(str(item))
            
    text = " ".join(clean_parts)
    if text.strip():
        st.markdown(f'<div class="output-box">{text}</div>', unsafe_allow_html=True)

builtins.print = web_print

# 3. Auto-Debugged Input System (Spaces aur Loop Errors se Bachao)
_counter = 0
def web_input(prompt=""):
    global _counter
    _counter += 1
    
    # Agar ghalat input par loop 20 baar se zyada chale toh crash hone ke bajaye ruk jayega
    if _counter > 20:
        st.error("⚠️ Program ruk gaya hai. Upar wale box mein sahi jawab likh kar Enter dabayein.")
        st.stop()
        
    label = str(prompt) if str(prompt).strip() else f"Input #{_counter}:"
    is_pass = "password" in label.lower() and "yes" not in label.lower()
    
    val = st.text_input(label, type="password" if is_pass else "default", key=f"in_{_counter}")
    
    if not val:
        st.stop()
        
    # .strip() lagane se agar user ghalti se aage-peeche space daba de (jaise "yes ") toh bhi sahi chalega
    return val.strip()

builtins.input = web_input

# 4. Crash & Freeze Protection
builtins.exit = lambda *args: st.stop()
builtins.quit = lambda *args: st.stop()
sys.exit = lambda *args: st.stop()
os.system = lambda *args: 0
time.sleep = lambda *args: None  # Website par time.sleep() screen ko freeze nahi karega

# =========================================================================
# IS LINE KE BILKUL NEECHE AAP KA PURANA 928 LINES KA CODE START HOGA
# =========================================================================
password = str(input("ENTER YOUR PASSWORD:"))
for i in range( 1 , 5 , 1) :
    print("PROCESSING YOUR PASSWORD ...")
weak_password = ['123456' , 'PASSWORD' , 'ADMIN' , 'NAME' , 'admin' , 'name' , 'password' , "HI" , "HELLO" , "hi" , "hello" , "1234" , "12345" , "1234567" , "12345678" , "123456789" , "1234567890" , "qwerty" , "captain america " , "THOR" , "iron man" , "iloveyou" , "I LOVE YOU" ,"i love you" ,"ILOVEYOU", "welcome" , "monkey" , "dragon" , "sunshine" , "princess" , "football" , "baseball" , "superman" , "PRINCESS" ,'FOOTBALL' , "DRAGON" , 'BASEBALL' , 'SUNSHINE' , 'CAPTAIN AMERICA' , 'IRON MAN' , 'WELCOME' , '11223344' , 'PAKISTAN' , 'PAKISTAN123' , 'HYDERABAD' , 'QWERTYUIOP' , 'QWERTY' ]
strong_password = ['Mango#Table92!Cloud' , 'Green-cycle$53&Moon', 'Tiger!99_Lamp@Star' , 'P@k1st@n_L0v3#88']

for weak in weak_password :
    if weak in password :
        print("SORRY THIS PASSWORD IS EASY HUNT :")
        print("YOUR PASSWORD IS WEAK BECAUSE IT CONTAINS A COMMON WORD OR NUMBER :")
        print("PLEASE CHANGE YOUR PASSWORD :")
        print("THIS PASSWORD IS NOT SAFE :")
        break
if len(password) > 7  :
    print("YOUR PASSWORD IS GOOD BECAUSE LENGTH OF PASSWORD IS GREATER THEN SEVEN :")
    for word in weak_password :
            if len(password) > 7 and word in password :
                print("LENGTH IS GOOD BUT PASSWORD IS STILL WEAK :")
                break  
elif len(password) <= 7   :
    print("PASSWORD IS WEAK BECAUSE LENTGH OF PASSWORD IS NOT LONGER :")   
else:
    print("PASSWORD IS WEAK")

upper_count = 0 
lower_count = 0 
special_count = 0
number_count = 0
for char in password :
    if ord(char)  >= 48 and ord(char)  <= 57 :
        number_count += 1
    elif ord(char)  >= 65 and  ord(char)  <= 90 :
        upper_count += 1
    elif ord(char)  >= 97  and  ord(char)  <= 122 :
        lower_count += 1
    else :
        special_count += 1

if weak not in password or strong_password in password :
    print(f"YOUR PASSWORD HAVE \n {number_count} NUMBERS AND \n {upper_count} UPPERCASE LETTER  AND YOUR PASSOWRD HAVE \n {lower_count} LOWERCASE LETTER \n AND {special_count} SPECIAL CHARACTERS :") 
    print("WE HAVE A LAYER OF SECURITY FOR YOUR PASSWORD :")
    print("WE HAVE TOTAL THREE LAYERS OF SECURITY FOR YOUR PASSWORD :")
    choice = input("DOES YOU WANT TO ENCRYPT YOUR PASSWORD ? (Y/N) :")
    if choice == "Y" or choice == "y" or choice == "YES" or choice == "yes" or choice == "SURE" or choice == "sure" or choice == "Sure" or choice == "Yes" or choice == "Do it" or choice == "do it" or choice == "DO IT" or choice == "please do it" or choice == "Please do it" or choice == "PLEASE DO IT" :
        for i in password :
            print('PASSOWRD IS ENCRYPTED ...')
        print("YOUR PASSWORD ENCRYPTED LAYAR ")
        for convert in password :
            a = bin(ord(convert))
            print(a, end = " " )
        print("\n WE HAVE ONE MORE LAYER OF SECURITY FOR YOUR PASSWORD :")
        choice2 = input("DOES YOU WANT TO ENCRYPT YOUR PASSWORD AGAIN ? (Y/N) :")
        if choice2 == "Y" or choice2 == "y" or choice2 == "YES" or choice2 == "yes" or choice2 == "SURE" or choice2 == "sure" or choice2 == "Sure" or choice2 == "Yes" or choice2 == "Do it" or choice2 == "do it" or choice2 == "DO IT" or choice2 == "please do it" or choice2 == "Please do it" or choice2 == "PLEASE DO IT" :
            for i in range(1 , 5 , 1) :
                print("PLEASE WAIT YOUR PASSWORD IS ENCRYPTING ...")
            for convert2 in password :
                convert = ord(convert2) 
                rand = random.randint(convert , convert + 26 ) 
                print(rand , end = " ")
            print("\nYOUR PASSWORD SECRET LAYAR  :")   
            choice3 = input("DOES YOU WANT TO ENCRYPT YOUR PASSWORD AGAIN I HAVE THIRD ONE LAST LAYER ? (Y/N) :")
            if choice3 == "Y" or choice3 == "y" or choice3 == "YES" or choice3 == "yes" or choice3 == "SURE" or choice3 == "sure" or choice3 == "Sure" or choice3 == "Yes" or choice3 == "Do it" or choice3 == "do it" or choice3 == "DO IT" or choice3 == "please do it" or choice3 == "Please do it" or choice3 == "PLEASE DO IT" :
                word = random.choice("0123456789") + random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ") + random.choice("abcdefghijklmnopqrstuvwxyz") + random.choice("!@#$%^&*()_+-=~`") + secrets.choice("0123456789") + secrets.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ") + secrets.choice("abcdefghijklmnopqrstuvwxyz") + secrets.choice("!@#$%^&*()_+-=~`")
                mix = list(word + password)
                random.shuffle(mix)
                shuffle = "".join(mix)
                key= Fernet.generate_key()
                lock = Fernet(key)
                message = lock.encrypt(str(shuffle).encode())
                for i in password :
                    print("PLEASE WAIT YOUR PASSWORD IS ENCRYPTING ...")
                print("YOUR PASSWORD IS ENCRYPTED AGAIN :")
                ask = input("DOES YOU WANT TO SEE YOUR ENCRYPTED PASSWORD ? (Y/N) :")
                if ask == "Y" or ask == "y" or ask == "YES" or ask == "yes" or ask == "SURE" or ask == "sure" or ask == "Sure" or ask == "Yes" or ask == "Do it" or ask == "do it" or ask == "DO IT" or ask == "please do it" or ask == "Please do it" or ask == "PLEASE DO IT" :
                    for i in password :
                        print("PLEASE WAIT...")
                    print("THIS IS YOUR ENCRYPTED PASSWORD :" , message)
                    n = 0
                    while n <= 3 :
                        n += 1
                        enter = input("ENTER YOUR PASSWORD FOR CHECK AND TESTING  :")
                        if enter == password :
                            for r in range(1 , 5 , 1) :
                                print("PLEASE WAIT YOUR PASSWORD IS CHECKING ...")
                            print("YOUR PASSWORD IS CORRECT :")
                            print("THIS IS YOUR PASSWORD KEY FOR DECRYPTING YOUR PASSWORD :" , key)
                            enter_again = input("ENTER YOUR PASSWORD KEY :")
                            if enter_again == str(key):
                                print("YOUR PASSWORD IS DECRYPTED :")
                                print("YOUR PASSWORD PROTECTED  LAYER :" , lock.decrypt(message).decode())
                                if secrets.compare_digest(lock.decrypt(message).decode() , lock.decrypt(message).decode()) and shuffle == shuffle :
                                    print("THIS IS YOUR PASWORD :" , password)
                                    break
                        else :
                            for r in range(1 , 5 , 1) :
                                print("PLEASE WAIT YOUR PASSWORD IS CHECKING ...")
                            print("YOUR PASSWORD IS INCORRECT :")
                            print("PLEASE ENTER YOUR PASSWORD AGAIN :")
                            if n == 3 :
                                print("SORRY YOU HAVE ENTERED YOUR PASSWORD INCORRECTLY 3 TIMES :")
                                print("PLEASE TRY AGAIN LATER :")
                                break
                elif ask == "N" or ask == "n" or ask == "NO" or ask == "no" or ask == "No" or ask == "NOT NOW" or ask == "not now" or ask == "Not now" or ask == "STOP" or ask == "STOP IT" or ask == "LEAVE" or ask == "LEAVE IT" or ask == "leave" or ask == "leave it" or ask == "leave it now" or ask == "LEAVE IT NOW" or ask == 'stop' or ask == 'stop it'  or ask == "STOP IT NOW" or ask == "Stop it now" :
                    for i in range(1 , 5 , 1) :
                        print("PLEASE WAIT ...")
                    print("AS YOUR WISH ")
                    print("YOUR PASSWORD IS ENCRYPTED :")
                    n = 0
                    while n <= 3 :
                        n += 1
                        enter = input("ENTER YOUR PASSWORD FOR CHECK AND TESTING  :")
                        if enter == password :
                            for r in range(1 , 5 , 1) :
                                print("PLEASE WAIT YOUR PASSWORD IS CHECKING ...")
                            print("YOUR PASSWORD IS CORRECT :")
                            print("THIS IS YOUR PASSWORD KEY FOR DECRYPTING YOUR PASSWORD :" , key) 
                            enter_again = input("ENTER YOUR PASSWORD KEY :")
                            if enter_again == str(key):
                                print("YOUR PASSWORD IS DECRYPTED :")
                                print("THIS IS THE PASSWORD PROTECTED  LAYER  :" , lock.decrypt(message).decode())
                                if secrets.compare_digest(lock.decrypt(message).decode() , lock.decrypt(message).decode()) :
                                    print("AND THIS IS YOUR PASSWORD :" , password)
                                    break
                                    
                            elif enter_again != str(key) :
                                print("YOUR PASSWORD KEY IS INCORRECT :")
                                print("PLEASE ENTER YOUR PASSWORD KEY AGAIN :")
                        else :
                            for r in range(1 , 5 , 1) :
                                print("PLEASE WAIT YOUR PASSWORD IS CHECKING ...")
                            print("YOUR PASSWORD IS INCORRECT :")
                            print("PLEASE ENTER YOUR PASSWORD AGAIN :")
                            if n == 3 :
                                print("SORRY YOU HAVE ENTERED YOUR PASSWORD INCORRECTLY 3 TIMES :")
                                print("PLEASE TRY AGAIN LATER :")
                                break
                else :
                    print("SORRY YOUR CHOICE IS INVALID :")
                    print("PLEASE TRY AGAIN :")

            elif choice3 == "N" or  choice3 == "n" or choice3 == "NO" or choice3 == "no" or choice3 == "No" or choice3 == "NOT NOW" or choice3 == "not now" or choice3 == "Not now" or choice3 == "STOP" or choice3 == "STOP IT" or choice3 == "LEAVE" or choice3 == "LEAVE IT" or choice3 == "leave" or choice3 == "leave it" or choice3 == "leave it now" or choice3 == "LEAVE IT NOW" or choice3 == 'stop' or choice3 == 'stop it'  or choice3 == "STOP IT NOW" or choice3 == "Stop it now" :
                print("AS YOUR WISH ")
                print("YOUR PASSWORD IS ENCRYPTED :")
                key = Fernet.generate_key()
                lock = Fernet(key)
                number = str(rand)
                n = number.split()
                transform = secrets.choice(n)
                message = lock.encrypt(transform.encode())
                ask = input("DOES YOU WANT TO SEE YOUR ENCRYPTED PASSWORD ? (Y/N) :")
                if ask == "Y" or ask == "y" or ask == "YES" or ask == "yes" or ask == "SURE" or ask == "sure" or ask == "Sure" or ask == "Yes" or ask == "Do it" or ask == "do it" or ask == "DO IT" or ask == " please do it" or ask == " Please do it" or ask == " PLEASE DO IT" :
                    for i in password :
                        print("PLEASE WAIT...")
                    print("THIS IS YOUR ENCRYPTED PASSWORD :" , message)
                    n = 0
                    while n <= 3 :
                        n += 1
                        enter = input("ENTER YOUR PASSWORD FOR CHECK AND TESTING  :")
                        if enter == password :
                            for r in range(1 , 5 , 1) :
                                print("PLEASE WAIT YOUR PASSWORD IS CHECKING ...")
                            print("YOUR PASSWORD IS CORRECT :")
                            print("THIS IS YOUR PASSWORD KEY FOR DECRYPTING YOUR PASSWORD :" , key) 
                            enter_again = input("ENTER YOUR PASSWORD KEY :")
                            if enter_again == str(key):
                                print("YOUR PASSWORD IS DECRYPTED :")
                                print("YOUR PASSWORD  PROTECTED LAYER :" , lock.decrypt(message).decode())
                                if secrets.compare_digest(lock.decrypt(message).decode() , lock.decrypt(message).decode()) and n is n :
                                    print("THIS IS YOUR PASSWORD :" , password)
                                    break
                            elif enter_again != str(key) :
                                print("YOUR PASSWORD KEY IS INCORRECT :")
                                print("PLEASE ENTER YOUR PASSWORD KEY AGAIN :")
                        else :
                            for r in range(1 , 5 , 1) :
                                print("PLEASE WAIT YOUR PASSWORD IS CHECKING ...")

                            print("YOUR PASSWORD IS INCORRECT :")
                            print("PLEASE ENTER YOUR PASSWORD AGAIN :")
                            if n == 3 :
                                print("SORRY YOU HAVE ENTERED YOUR PASSWORD INCORRECTLY 3 TIMES :")
                                print("PLEASE TRY AGAIN LATER :")
                                break
                elif ask == "N" or ask == "n" or ask == "NO" or ask == "no" or ask == "No" or ask == "NOT NOW" or ask == "not now" or ask == "Not now" or ask == "STOP" or ask == "STOP IT" or ask == "LEAVE" or ask == "LEAVE IT" or ask == "leave" or ask == "leave it" or ask == "leave it now" or ask == "LEAVE IT NOW" or ask == 'stop' or ask == 'stop it'  or ask == "STOP IT NOW" or ask == "Stop it now" :
                    for i in range(1 , 5 , 1) :
                        print("PLEASE WAIT ...")
                    print("AS YOUR WISH ")
                    print("YOUR PASSWORD IS ENCRYPTED NOW:")
                    n = 0
                    while n <= 3 :
                        n += 1
                        enter = input("ENTER YOUR PASSWORD FOR CHECK AND TESTING  :")
                        if enter == password :
                            for r in range(1 , 5 , 1) :
                                print("PLEASE WAIT YOUR PASSWORD IS CHECKING ...")
                            print("YOUR PASSWORD IS CORRECT :")
                            print("THIS IS YOUR PASSWORD KEY FOR DECRYPTING YOUR PASSWORD :" , key) 
                            enter_again = input("ENTER YOUR PASSWORD KEY :")
                            if enter_again == str(key):
                                print("YOUR PASSWORD IS DECRYPTED :")
                                print("THIS YOUR PASSWORD PROTECTED LAYER  :" , lock.decrypt(message).decode())
                                if secrets.compare_digest(lock.decrypt(message).decode() , lock.decrypt(message).decode())  and n is n  :
                                    print("AND THIS IS YOUR MAIN PASSWORD :" , password)
                                    break
                        else :
                            for r in range(1 , 5 , 1) :
                                print("PLEASE WAIT YOUR PASSWORD IS CHECKING ...")
                            print("YOUR PASSWORD IS INCORRECT :")
                            print("PLEASE ENTER YOUR PASSWORD AGAIN :")
                            if n == 3 :
                                print("SORRY YOU HAVE ENTERED YOUR PASSWORD INCORRECTLY 3 TIMES :")
                                print("PLEASE TRY AGAIN LATER :")
                                break
                else :
                    print("SORRY YOUR CHOICE IS INVALID :")
                    print("PLEASE TRY AGAIN :")
            else :
                print("SORRY YOU  ENTER INVALID  COMMAND :")
                print("PLEASE TRY AGAIN :")
                enter_again = str(input("ENTER COMMAND AGAIN : "))
                if  enter_again == "Y" or enter_again == "YES" or  enter_again == "yes" or enter_again == "y" or enter_again == "why not" or enter_again == "WHY NOT" or enter_again == "sure" or enter_again == "SURE" or enter_again == "do it" or enter_again == "DO IT" or enter_again == "please do it" or enter_again == "PLEASE DO IT" :
                    for i in range( 1 , 5 , 1) :
                        print("PLEASE WAIT....")
                    word = random.choice("0123456789") + random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ") + random.choice("abcdefghijklmnopqrstuvwxyz") + random.choice("!@#$%^&*()_+-=~`") + secrets.choice("0123456789") + secrets.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ") + secrets.choice("abcdefghijklmnopqrstuvwxyz") + secrets.choice("!@#$%^&*()_+-=~`")
                    mix = list(word + password)
                    random.shuffle(mix)
                    shuffle = "".join(mix)
                    key= Fernet.generate_key()
                    lock = Fernet(key)
                    message = lock.encrypt(str(shuffle).encode())
                    ask = input("DOES YOU WANT TO SEE YOUR ENCRYPTED PASSWORD ? (Y/N) :")
                    if ask == "Y" or ask == "y" or ask == "YES" or ask == "yes" or ask == "SURE" or ask == "sure" or ask == "Sure" or ask == "Yes" or ask == "Do it" or ask == "do it" or ask == "DO IT" or ask == " please do it" or ask == " Please do it" or ask == " PLEASE DO IT" :
                        for i in password :
                            print("PLEASE WAIT...")
                        print("THIS IS YOUR ENCRYPTED PASSWORD :" , message)
                        n = 0
                        while n <= 3 :
                            enter_password = str(input(" NOW A TESTING PHASE ENTER YOUR PASSWORD FOR TEST:"))
                            for i in range( 1 , 5 , 1) :
                                print("PLEASE WAIT FOR CHECKING PASSWORD...")
                            if enter_password == password :
                                print("PASSWORD IS CORRECT ")
                                print("THIS THE KEY FOR UNLOCK PASSWORD :" , key)
                                enter_key = str(input("ENTER KEY FOR UNLOCK PASSWORD  :"))
                                if enter_key == str(key) :
                                     print("YOUR PASSWORD IS DECRYPTED :")
                                     print("YOUR PASSWORD  PROTECTED LAYER :" , lock.decrypt(message).decode())
                                     if secrets.compare_digest(lock.decrypt(message).decode() , lock.decrypt(message).decode()) :
                                        print("THIS IS YOUR PASSWORD :" , password)
                                        break
                                elif enter_key != str(key) :
                                    print("YOUR PASSWORD IS INCORRECT :")
                                    print("PLEASE ENTER YOUR PASSWORD AGAIN :")
                                    
                            else :
                                if n == 3 :
                                    print("YOU ENTER YOUR PASSWORD ALMOST THREE TIMES AND THEY ARE INCORRECT \nTRY AGAIN BY RESET PROGRAM ")
                                    break
                    elif ask == "N" or ask == "n" or ask == "NO" or ask == "no" or ask == "No" or ask == "NOT NOW" or ask == "not now" or ask == "Not now" or ask == "STOP" or ask == "STOP IT" or ask == "LEAVE" or ask == "LEAVE IT" or ask == "leave" or ask == "leave it" or ask == "leave it now" or ask == "LEAVE IT NOW" or ask == 'stop' or ask == 'stop it'  or ask == "STOP IT NOW" or ask == "Stop it now" :
                        for i in password :
                            print("PLEASE WAIT...")
                        print("AS YOUR WISH ")
                        print("YOU PASSWORD ENCRYPTED NOW .")
                        n = 0
                        while n <= 3 :
                            enter_password = str(input(" NOW A TESTING PHASE ENTER YOUR PASSWORD FOR TEST:"))
                            for i in range( 1 , 5 , 1) :
                                print("PLEASE WAIT FOR CHECKING PASSWORD...")
                            if enter_password == password :
                                print("PASSWORD IS CORRECT ")
                                print("THIS THE KEY FOR UNLOCK PASSWORD :" , key)
                                enter_key = str(input("ENTER YOUR KEY FOR UNLOCK PASSWORD  :"))
                                if enter_key == str(key) :
                                     print("YOUR PASSWORD IS DECRYPTED :")
                                     print("THIS IS YOUR PASSWORD  PROTECTED LAYER :" , lock.decrypt(message).decode())
                                     if secrets.compare_digest(lock.decrypt(message).decode() , lock.decrypt(message).decode()) :
                                        print("THIS IS YOUR PASSWORD :" , password)
                                        break
                                elif enter_key != str(key) :
                                    print("YOUR PASSWORD IS INCORRECT :")
                                    print("PLEASE ENTER YOUR PASSWORD AGAIN :")
                                    
                            else :
                                print("TRY AGAIN ")
                                if n == 3 :
                                    print("YOU ENTER YOUR PASSWORD ALMOST THREE TIMES AND THEY ARE INCORRECT \nTRY AGAIN BY RESET PROGRAM ")
                                    break
                    else :
                        print("YOU ENTER WRONG COMMAND :") 
                        print("RESET THE PROGRAM")
                
                elif  enter_again == "N" or enter_again == "NO" or  enter_again == "no" or enter_again == "n" or enter_again == "not now" or enter_again == "NOT NOW" or enter_again == "stop" or enter_again == "STOP" or enter_again == "LEAVE" or enter_again == "leave" or enter_again == "LEAVE IT" or enter_again == "leave it" or enter_again == "STOP IT"  or enter_again == "stop it" or enter_again == "STOP IT NOW" or enter_again == 'stop it now':
                    print("AS YOUR WISH ")
                    print("YOUR PASSWORD IS ENCRYPTED :")
                    key = Fernet.generate_key()
                    lock = Fernet(key)
                    number = str(rand)
                    n = number.split()
                    transform = secrets.choice(n)
                    message = lock.encrypt(transform.encode())
                    ask = str(input("DOES YOU WANT TO SEE YOUR ENCRYPTED PASSWORD :"))
                    if ask == "Y" or ask == "y" or ask == "YES" or ask == "yes" or ask == "SURE" or ask == "sure" or ask == "Sure" or ask == "Yes" or ask == "Do it" or ask == "do it" or ask == "DO IT" or ask == " please do it" or ask == " Please do it" or ask == " PLEASE DO IT" :
                        for i in range(1 , 5 , 1) :
                            print("PLEASE WAIT....")
                        print("THIS IS YOUR ENCRYPTED PASSWORD :" , message)
                        n = 0
                        while n <= 3 :
                            n += 1
                            enter = input("ENTER YOUR PASSWORD FOR CHECK AND TESTING  :")
                            if enter == password :
                                for r in range(1 , 5 , 1) :
                                    print("PLEASE WAIT YOUR PASSWORD IS CHECKING ...")
                                print("YOUR PASSWORD IS CORRECT :")
                                print("THIS IS YOUR PASSWORD KEY FOR DECRYPTING YOUR PASSWORD :" , key) 
                                enter_again = input("ENTER YOUR PASSWORD KEY :")
                                if enter_again == str(key):
                                    print("YOUR PASSWORD IS DECRYPTED :")
                                    print("YOUR PASSWORD  PROTECTED LAYER :" , lock.decrypt(message).decode())
                                    if secrets.compare_digest(lock.decrypt(message).decode() , lock.decrypt(message).decode()) and n is n :
                                        print("THIS IS YOUR PASSWORD :" , password)
                                        break
                                elif enter_again != str(key) :
                                    print("YOUR PASSWORD KEY IS INCORRECT :")
                                    print("PLEASE ENTER YOUR PASSWORD KEY AGAIN :")
                            else :
                                for r in range(1 , 5 , 1) :
                                    print("PLEASE WAIT YOUR PASSWORD IS CHECKING ...")
                                    print("YOUR PASSWORD IS INCORRECT :")
                                print("PLEASE ENTER YOUR PASSWORD AGAIN :")
                                if n == 3 :
                                    print("SORRY YOU HAVE ENTERED YOUR PASSWORD INCORRECTLY 3 TIMES :")
                                    print("PLEASE TRY AGAIN LATER :")
                                    break
                    elif ask == "N" or ask == "n" or ask == "NO" or ask == "no" or ask == "No" or ask == "NOT NOW" or ask == "not now" or ask == "Not now" or ask == "STOP" or ask == "STOP IT" or ask == "LEAVE" or ask == "LEAVE IT" or ask == "leave" or ask == "leave it" or ask == "leave it now" or ask == "LEAVE IT NOW" or ask == 'stop' or ask == 'stop it'  or ask == "STOP IT NOW" or ask == "Stop it now" :
                        for i in range(1 , 5 , 1) :
                            print("PLEASE WAIT....")
                        print("AS YOUR WISH")
                        print("YOUR PASSWORD IS ENCRYPTED NOW .")
                        n = 0
                        while n <= 3 :
                            enter = input("ENTER YOUR PASSWORD FOR CHECK AND TESTING  :")
                            if enter == password :
                                for r in range(1 , 5 , 1) :
                                    print("PLEASE WAIT YOUR PASSWORD IS CHECKING ...")
                                print("YOUR PASSWORD IS CORRECT :")
                                print("THIS IS YOUR PASSWORD KEY FOR DECRYPTING YOUR PASSWORD :" , key) 
                                enter_again = input("ENTER YOUR PASSWORD KEY :")
                                if enter_again == str(key):
                                    print("YOUR PASSWORD IS DECRYPTED :")
                                    print("YOUR PASSWORD  PROTECTED LAYER :" , lock.decrypt(message).decode())
                                    if secrets.compare_digest(lock.decrypt(message).decode() , lock.decrypt(message).decode()) and n is n :
                                        print("THIS IS YOUR PASSWORD :" , password)
                                        break
                                elif enter_again != str(key) :
                                    print("YOUR PASSWORD KEY IS INCORRECT :")
                                    print("PLEASE ENTER YOUR PASSWORD KEY AGAIN :")
                            else :
                                for r in range(1 , 5 , 1) :
                                    print("PLEASE WAIT YOUR PASSWORD IS CHECKING ...")
                                print("YOUR PASSWORD IS INCORRECT :")
                                print("PLEASE ENTER YOUR PASSWORD AGAIN :")
                                if n == 3 :
                                    print("SORRY YOU HAVE ENTERED YOUR PASSWORD INCORRECTLY 3 TIMES :")
                                    print("PLEASE TRY AGAIN LATER :")
                                    break
                    else :
                        print("YOU ENTER INVALID COMMAND RESET PROGRAM\n FOR CHECK PASSWORD ")
                else :
                    print("SORRY YOU ENTER INVALID COMMMAND RESET THE PROGRAM")

        elif choice2 == "N" or  choice2 == "n" or choice2 == "NO" or choice2 == "no" or choice2 == "No" or choice2 == "NOT NOW" or choice2 == "not now" or choice2 == "Not now" or choice2 == "STOP" or choice2 == "STOP IT" or choice2 == "LEAVE" or choice2 == "LEAVE IT" or choice2 == "leave" or choice2 == "leave it" or choice2 == "leave it now" or choice2 == "LEAVE IT NOW" or choice2 == 'stop' or choice2 == 'stop it'  or choice2 == "STOP IT NOW" or choice2 == "Stop it now" :
            print("AS YOUR WISH ")
            print("YOUR PASSWORD IS ENCRYPTED :")
            key = Fernet.generate_key()
            lock = Fernet(key)
            binary = secrets.choice(a)
            message = lock.encrypt(binary.encode())
            ask = input("DOES YOU WANT TO SEE YOUR ENCRYPTED PASSWORD ? (Y/N) :")
            if ask == "Y" or ask == "y" or ask == "YES" or ask == "yes" or ask == "SURE" or ask == "sure" or ask == "Sure" or ask == "Yes" or ask == "Do it" or ask == "do it" or ask == "DO IT" or ask == " please do it" or ask == " Please do it" or ask == " PLEASE DO IT" :
                for i in password :
                    print("PLEASE WAIT...")
                print("THIS IS YOUR ENCRYPTED PASSWORD :" , message)
                n = 0
                while n <= 3 :
                    n += 1
                    enter = input("ENTER YOUR PASSWORD FOR CHECK AND TESTING  :")
                    if enter == password :
                        for r in range(1 , 5 , 1) :
                            print("PLEASE WAIT YOUR PASSWORD IS CHECKING ...")
                        print("YOUR PASSWORD IS CORRECT :")
                        print("THIS IS YOUR PASSWORD KEY FOR DECRYPTING YOUR PASSWORD :" , key) 
                        enter_again = input("ENTER YOUR PASSWORD KEY :")
                        if enter_again == str(key):
                            print("YOUR PASSWORD IS DECRYPTED :")
                            print("YOUR PASSWORD PROTECTED LAYER :" , lock.decrypt(message).decode())
                            if secrets.compare_digest(lock.decrypt(message).decode() , lock.decrypt(message).decode()) :
                                print("THIS IS YOUR PASSWORD :" , password)
                                break
                        elif enter_again != str(key) :
                            print("YOUR PASSWORD KEY IS INCORRECT :")
                            print("PLEASE ENTER YOUR PASSWORD KEY AGAIN :")
                    else :
                        for r in range(1 , 5 , 1) :
                            print("PLEASE WAIT YOUR PASSWORD IS CHECKING ...")
                        print("YOUR PASSWORD IS INCORRECT :")
                        print("PLEASE ENTER YOUR PASSWORD AGAIN :")
                        if n == 3 :
                            print("SORRY YOU HAVE ENTERED YOUR PASSWORD INCORRECTLY 3 TIMES :")
                            print("PLEASE TRY AGAIN LATER :")
                            break
            elif ask == "N" or ask == "n" or ask == "NO" or ask == "no" or ask == "No" or ask == "NOT NOW" or ask == "not now" or ask == "Not now" or ask == "STOP" or ask == "STOP IT" or ask == "LEAVE" or ask == "LEAVE IT" or ask == "leave" or ask == "leave it" or ask == "leave it now" or ask == "LEAVE IT NOW" or ask == 'stop' or ask == 'stop it'  or ask == "STOP IT NOW" or ask == "Stop it now" :
                for i in range(1 , 5 , 1) :
                    print("PLEASE WAIT ...")
                print("AS YOUR WISH ")
                print("YOUR PASSWORD IS ENCRYPTED :")
                n = 0
                while n <= 3 :
                    n += 1
                    enter = input("ENTER YOUR PASSWORD FOR CHECK AND TESTING  :")
                    if enter == password :
                        for r in range(1 , 5 , 1) :
                            print("PLEASE WAIT YOUR PASSWORD IS CHECKING ...")
                        print("YOUR PASSWORD IS CORRECT :")
                        print("THIS IS YOUR PASSWORD KEY FOR DECRYPTING YOUR PASSWORD :" , key) 
                        enter_again = input("ENTER YOUR PASSWORD KEY :")
                        if enter_again == str(key):
                            print("YOUR PASSWORD IS DECRYPTED :")
                            print("THIS YOUR PASSWORD PROTECTED LAYER  :" , lock.decrypt(message).decode())
                            if secrets.compare_digest(lock.decrypt(message).decode() , lock.decrypt(message).decode())  and str(key) == str(key) :
                                print("THIS IS YOUR PASSWORD :" , password)
                                break
                        elif enter_again != str(key) :
                            print("YOUR PASSWORD KEY IS INCORRECT :")
                            print("PLEASE ENTER YOUR PASSWORD KEY AGAIN :")
                    else :
                        for r in range(1 , 5 , 1) :
                            print("PLEASE WAIT YOUR PASSWORD IS CHECKING ...")
                        print("YOUR PASSWORD IS INCORRECT :")
                        print("PLEASE ENTER YOUR PASSWORD AGAIN :")
                        if n == 3 :
                            print("SORRY YOU HAVE ENTERED YOUR PASSWORD INCORRECTLY 3 TIMES :")
                            print("PLEASE TRY AGAIN LATER :")
                            break
            else :
                print("SORRY YOUR CHOICE IS INVALID :")
                print("PLEASE TRY AGAIN :")
        
        else :
            print("SORRY YOU ENTER INVALID COMMAND :")
            print("PLEASE TRY AGAIN :")
            enter_again = str(input("ENTER YOUR COMMMAND :"))
            if  enter_again == "Y" or enter_again == "YES" or  enter_again == "yes" or enter_again == "y" or enter_again == "why not" or enter_again == "WHY NOT" or enter_again == "sure" or enter_again == "SURE" or enter_again == "do it" or enter_again == "DO IT" or enter_again == "please do it" or enter_again == "PLEASE DO IT" :
                for i in range(1 , 5 , 1) :
                    print("PASSWORD ENCRYPTING...")
                for convert2 in password :
                    convert = ord(convert2) 
                    rand = random.randint(convert , convert + 15) 
                    print(rand , end = " ")
                print("\nYOUR PASSWORD SECRET LAYAR  :")   
                choice3 = input("DOES YOU WANT TO ENCRYPT YOUR PASSWORD AGAIN I HAVE THIRD ONE LAST LAYER ? (Y/N) :")
                if choice3 == "Y" or choice3 == "y" or choice3 == "YES" or choice3 == "yes" or choice3 == "SURE" or choice3 == "sure" or choice3 == "Sure" or choice3 == "Yes" or choice3 == "Do it" or choice3 == "do it" or choice3 == "DO IT" or choice3 == " please do it" or choice3 == " Please do it" or choice3 == " PLEASE DO IT" :
                    for i in range(1 , 5 ,1) :
                        print("PASSWORD ENCRYPTING...")
                    word = random.choice("0123456789") + random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ") + random.choice("abcdefghijklmnopqrstuvwxyz") + random.choice("!@#$%^&*()_+-=~`") + secrets.choice("0123456789") + secrets.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ") + secrets.choice("abcdefghijklmnopqrstuvwxyz") + secrets.choice("!@#$%^&*()_+-=~`")
                    mix = list(word + password)
                    random.shuffle(mix)
                    shuffle = "".join(mix)
                    key = Fernet.generate_key()
                    lock = Fernet(key)
                    message = lock.encrypt(str(shuffle).encode())
                    ask = input("DOES YOU WANT TO SEE YOUR ENCRYPTED PASSWORD ? (Y/N) :")
                    if ask == "Y" or ask == "y" or ask == "YES" or ask == "yes" or ask == "SURE" or ask == "sure" or ask == "Sure" or ask == "Yes" or ask == "Do it" or ask == "do it" or ask == "DO IT" or ask == " please do it" or ask == " Please do it" or ask == " PLEASE DO IT" :
                        for i in range( 1 , 5 , 1 ) :
                            print("PLEASE WAIT...")
                        print("THIS IS YOUR ENCRYPTED PASSWORD :" , message)
                        n = 0 
                        while n <= 3 :
                            n += 1
                            enter = input("ENTER YOUR PASSWORD FOR CHECK AND TESTING  :")
                            if enter == password :
                                print("YOUR PASSWORD IS CORRECT :")
                                print("THIS IS YOUR PASSWORD KEY FOR UNLOCK THE MAIN PASSWORD :" , key)
                                enter_back = str(input("ENTER YOUR PASSOWRD KEY :"))
                                if enter_back == str(key):
                                    print("YOUR PASSWORD IS DECRYPTED :")
                                    print("THIS YOUR PASSWORD PROTECTED LAYER  :" , lock.decrypt(message).decode())
                                    if secrets.compare_digest(lock.decrypt(message).decode() , lock.decrypt(message).decode())  and str(key) == str(key) :
                                        print("THIS IS YOUR PASSWORD :" , password)
                                        break
                                elif enter_back != str(key) :
                                    print("YOUR PASSWORD KEY IS INCORRECT :")
                                    print("PLEASE ENTER YOUR PASSWORD KEY AGAIN :")
                            else :
                                print("YOU ENTER INCORRECT PASSWORD :")
                                print("PLEASE TRY AGAIN.")
                                if n ==  3 :
                                    print("SORRY YOU ENTER PASSWORD THREE TIMES INCORRECTLY .")
                                    break
                    elif ask == "N" or ask == "n" or ask == "NO" or ask == "no" or ask == "No" or ask == "NOT NOW" or ask == "not now" or ask == "Not now" or ask == "STOP" or ask == "STOP IT" or ask == "LEAVE" or ask == "LEAVE IT" or ask == "leave" or ask == "leave it" or ask == "leave it now" or ask == "LEAVE IT NOW" or ask == 'stop' or ask == 'stop it'  or ask == "STOP IT NOW" or ask == "Stop it now" :
                        for i in range( 1 , 5 , 1 ) :
                            print("PLEASE WAIT...")
                        print("AS YOUR WISH")
                        print("YOUR PASSWORD IS ENCRYPTED")
                        n = 0 
                        while n <= 3 :
                            n += 1
                            enter = input("ENTER YOUR PASSWORD FOR CHECK AND TESTING  :")
                            if enter == password :
                                print("YOUR PASSWORD IS CORRECT :")
                                print("THIS IS YOUR PASSWORD KEY FOR UNLOCK THE MAIN PASSWORD :" , key)
                                enter_back = str(input("ENTER YOUR PASSWORD KEY :"))
                                if enter_back == str(key):
                                    print("YOUR PASSWORD IS DECRYPTED :")
                                    print("THIS YOUR PASSWORD PROTECTED LAYER  :" , lock.decrypt(message).decode())
                                    if secrets.compare_digest(lock.decrypt(message).decode() , lock.decrypt(message).decode())  and str(key) == str(key) :
                                        print("THIS IS YOUR PASSWORD :" , password)
                                        break
                                elif enter_back != str(key) :
                                    print("YOUR PASSWORD KEY IS INCORRECT :")
                                    print("PLEASE ENTER YOUR PASSWORD KEY AGAIN :")
                            else :
                                print("YOU ENTER INCORRECT PASSWORD :")
                                print("PLEASE TRY AGAIN.")
                                if n ==  3 :
                                    print("SORRY YOU ENTER PASSWORD THREE TIMES INCORRECTLY .")
                                    print("TRY AGAIN.")
                                    break
                    else :
                        print("SORRY YOU ENTER INVALID COMMAND.")
                        print("RESET PROGRAM AND TRY AGAIN ")
                elif choice3 == "N" or  choice  == "n" or choice3 == "NO" or choice3 == "no" or choice3 == "No" or choice3 == "NOT NOW" or choice3 == "not now" or choice3 == "Not now" or choice3 == "STOP" or choice3 == "STOP IT" or choice3 == "LEAVE" or choice3 == "LEAVE IT" or choice3 == "leave" or choice3 == "leave it" or choice3 == "leave it now" or choice3 == "LEAVE IT NOW" or choice3 == 'stop' or choice3 == 'stop it'  or choice3 == "STOP IT NOW" or choice3 == "Stop it now" :
                        for i in range(1 , 5 ,1) :
                            print("PLEASE WAIT....")
                        key = Fernet.generate_key()
                        lock = Fernet(key)
                        number = str(rand)
                        n = number.split()
                        transform = secrets.choice(n)
                        message = lock.encrypt(transform.encode())
                        print("AS YOUR WISH\nYOUR PASSWORD IS ENCRYPTED.")
                        ask = input("DOES YOU WANT TO SEE YOUR ENCRYPTED PASSWORD ? (Y/N) :")
                        if ask == "Y" or ask == "y" or ask == "YES" or ask == "yes" or ask == "SURE" or ask == "sure" or ask == "Sure" or ask == "Yes" or ask == "Do it" or ask == "do it" or ask == "DO IT" or ask == " please do it" or ask == " Please do it" or ask == " PLEASE DO IT" :
                            n = 0
                            while n <= 3 : 
                                n += 1
                                enter = input("ENTER YOUR PASSWORD FOR CHECK AND TESTING  :")
                                if enter == password :
                                    print("YOUR PASSWORD IS CORRECT :")
                                    print("THIS IS YOUR PASSWORD KEY FOR UNLOCK THE MAIN PASSWORD :" , key)
                                    enter_back = str(input("ENTER YOUR PASSWORD KEY :"))
                                    if enter_back == str(key) : 
                                        print("YOUR PASSWORD IS DECRYPTED :")
                                        print("THIS YOUR PASSWORD PROTECTED LAYER  :" , lock.decrypt(message).decode())
                                        if secrets.compare_digest(lock.decrypt(message).decode() , lock.decrypt(message).decode())  and str(key) == str(key) :
                                            print("THIS IS YOUR PASSWORD :" , password)
                                            break
                                    elif enter_back != str(key) :
                                        print("YOUR PASSWORD KEY IS INCORRECT :")
                                        print("PLEASE ENTER YOUR PASSWORD KEY AGAIN :")
                                else :
                                    print("YOU ENTER INCORRECT PASSWORD :")
                                    print("PLEASE TRY AGAIN.")
                                    if n ==  3 :
                                        print("SORRY YOU ENTER PASSWORD THREE TIMES INCORRECTLY .")
                                        print("TRY AGAIN.")
                                        break
                        elif ask == "N" or ask == "n" or ask == "NO" or ask == "no" or ask == "No" or ask == "NOT NOW" or ask == "not now" or ask == "Not now" or ask == "STOP" or ask == "STOP IT" or ask == "LEAVE" or ask == "LEAVE IT" or ask == "leave" or ask == "leave it" or ask == "leave it now" or ask == "LEAVE IT NOW" or ask == 'stop' or ask == 'stop it'  or ask == "STOP IT NOW" or ask == "Stop it now" :
                            n = 0
                            while n <= 3 : 
                                n += 1
                                enter = input("ENTER YOUR PASSWORD FOR CHECK AND TESTING  :")
                                if enter == password :
                                    print("YOUR PASSWORD IS CORRECT :")
                                    print("THIS IS YOUR PASSWORD KEY FOR UNLOCK THE MAIN PASSWORD :" , key)
                                    enter_back = str(input("ENTER YOUR PASSWORD KEY :"))
                                    if enter_back == str(key) : 
                                        print("YOUR PASSWORD IS DECRYPTED :")
                                        print("THIS YOUR PASSWORD PROTECTED LAYER  :" , lock.decrypt(message).decode())
                                        if secrets.compare_digest(lock.decrypt(message).decode() , lock.decrypt(message).decode())  and str(key) == str(key) :
                                            print("THIS IS YOUR PASSWORD :" , password)
                                            break
                                    elif enter_back != str(key) :
                                        print("YOUR PASSWORD KEY IS INCORRECT :")
                                        print("PLEASE ENTER YOUR PASSWORD KEY AGAIN :")
                                else :
                                    print("YOU ENTER INCORRECT PASSWORD :")
                                    print("PLEASE TRY AGAIN.")
                                    if n ==  3 :
                                        print("SORRY YOU ENTER PASSWORD THREE TIMES INCORRECTLY .")
                                        print("TRY AGAIN.")
                                        break
                        else :
                            print("YOU ENTER INVALID COMMAND")
                else :
                    print("SORRY YOU ENTER AGAIN A WRONG COMMAND.")
                    print("RESET THE PROGRAM.")
            else :
                print("SORRY FOR SOME REASON I CAN'T ACCEPT YOUR COMMAND")
                print("TRY AGAIN FOR COMMAND.")

                
    elif choice == "N" or  choice  == "n" or choice == "NO" or choice == "no" or choice == "No" or choice == "NOT NOW" or choice == "not now" or choice == "Not now" or choice == "STOP" or choice == "STOP IT" or choice == "LEAVE" or choice == "LEAVE IT" or choice == "leave" or choice == "leave it" or choice == "leave it now" or choice == "LEAVE IT NOW" or choice == 'stop' or choice == 'stop it'  or choice == "STOP IT NOW" or choice == "Stop it now" :
        for i in range(1 , 5 ,1) :
            print("PLEASE WAIT....")
        print("OK AS YOUR WISH")
        key = Fernet.generate_key()
        lock = Fernet(key)
        protect = lock.encrypt(password.encode())
        ask = str(input("DOES YOU WANT TO LOOK AT YOUR ENCRYPTED PASSWORD :"))
        for i in range(1 ,  4 , 1 ) :
            print("PLEAS WAIT....")
        if ask == "Y" or ask == "y" or ask == "YES" or ask == "yes" or ask == "SURE" or ask == "sure" or ask == "Sure" or ask == "Yes" or ask == "Do it" or ask == "do it" or ask == "DO IT" or ask == " please do it" or ask == " Please do it" or ask == " PLEASE DO IT" :
             print("HERE IS YOUR ENCRYPTED PASSWORD :" , protect)
             n = 0 
             while n <= 3 :
                n += 1
                enter_password = str(input("ENTER YOUR PASSWORD FOR TESTING :"))
                for i in password :
                    print("CHECKING PASSWORD....")
                if enter_password == password and protect is protect :
                    print("YOUR DON'T HAVE ANY PROTECT KEY SO  YOU HAVE JUST PASSWORD :")
                    print("THIS IS YOUR PASSWORD PROTECTED LAYER:" , lock.decrypt(protect).decode())
                    if secrets.compare_digest(lock.decrypt(protect).decode() , lock.decrypt(protect).decode()) :
                        print("AND THIS IS YOUR PASSWORD :" , password)
                        break 
                else :
                    print("PASSWORD IS INCORRECT :")
                    print("TRY AGAIN ")
                    if n == 3 :
                        print("YOU ALREADY APPY THREE TIMES NOW TIME UP .")
                        break
        elif ask == "N" or ask == "n" or ask == "NO" or ask == "no" or ask == "No" or ask == "NOT NOW" or ask == "not now" or ask == "Not now" or ask == "STOP" or ask == "STOP IT" or ask == "LEAVE" or ask == "LEAVE IT" or ask == "leave" or ask == "leave it" or ask == "leave it now" or ask == "LEAVE IT NOW" or ask == 'stop' or ask == 'stop it'  or ask == "STOP IT NOW" or ask == "Stop it now" :
            print("AS YOUR WISH .")  
            print("YOUR PASSWORD ENCRYPTED NOW")
            n = 0 
            while n <= 3 :
                n += 1
                enter_password = str(input("ENTER YOUR PASSWORD FOR TESTING :"))
                for i in password :
                    print("CHECKING PASSWORD....")
                if enter_password == password and protect is protect :
                    print("YOUR DON'T HAVE ANY PROTECT KEY SO  YOU HAVE JUST PASSWORD :")
                    print("THIS IS YOUR PASSWORD :" , lock.decrypt(protect).decode())
                    break 
                else :
                    print("PASSWORD IS INCORRECT :")
                    print("TRY AGAIN ")
                    if n == 3 :
                        print("YOU ALREADY APPY THREE TIMES NOW TIME UP .")
                        break 
        else :
            print("SORRY YOU ENTER INVALID COMMAND :") 
        
    else:
        print('SIR/MADAM SORRY YOU ENTER WRONG COMMAND ')
        enter_again = str(input("ENTER AGAIN PLEASE :"))
        if enter_again == "Y" or enter_again == "YES" or  enter_again == "yes" or enter_again == "y" or enter_again == "why not" or enter_again == "WHY NOT" or enter_again == "sure" or enter_again == "SURE" or enter_again == "do it" or enter_again == "DO IT" or enter_again == "please do it" or enter_again == "PLEASE DO IT" :
            for i in password :
                print('PASSOWRD IS ENCRYPTED ...')
            print("YOUR PASSWORD ENCRYPTED LAYAR ")
            for convert in password :
                a = bin(ord(convert))
                print(a, end = " " )
            print("\n WE HAVE ONE MORE LAYER OF SECURITY FOR YOUR PASSWORD :")
            choice2 = input("DOES YOU WANT TO ENCRYPT YOUR PASSWORD AGAIN ? (Y/N) :")
            if choice2 == "Y" or choice2 == "y" or choice2 == "YES" or choice2 == "yes" or choice2 == "SURE" or choice2 == "sure" or choice2 == "Sure" or choice2 == "Yes" or choice2 == "Do it" or choice2 == "do it" or choice2 == "DO IT" or choice2 == " please do it" or choice2 == " Please do it" or choice2 == " PLEASE DO IT" :
                for i in range(1 , 5 , 1) :
                    print("PLEASE WAIT YOUR PASSWORD IS ENCRYPTING ...")
                for convert2 in password :
                    convert = ord(convert2) 
                    rand = random.randint(convert , convert + 20 ) 
                    print(rand , end = " ")
                print("\nYOUR PASSWORD SECRET LAYAR  :")
                choice3 = input("DOES YOU WANT TO ENCRYPT YOUR PASSWORD AGAIN I HAVE THIRD ONE LAST LAYER ? (Y/N) :")
                if choice3 == "Y" or choice3 == "y" or choice3 == "YES" or choice3 == "yes" or choice3 == "SURE" or choice3 == "sure" or choice3 == "Sure" or choice3 == "Yes" or choice3 == "Do it" or choice3 == "do it" or choice3 == "DO IT" or choice3 == " please do it" or choice3 == " Please do it" or choice3 == " PLEASE DO IT" :
                    word = random.choice("0123456789") + random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ") + random.choice("abcdefghijklmnopqrstuvwxyz") + random.choice("!@#$%^&*()_+-=~`") + secrets.choice("0123456789") + secrets.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ") + secrets.choice("abcdefghijklmnopqrstuvwxyz") + secrets.choice("!@#$%^&*()_+-=~`")
                    mix = list(word + password)
                    random.shuffle(mix)
                    shuffle = "".join(mix)
                    key= Fernet.generate_key()
                    lock = Fernet(key)
                    message = lock.encrypt(str(shuffle).encode())
                    for i in password :
                        print("PLEASE WAIT YOUR PASSWORD IS ENCRYPTING ...")
                    print("YOUR PASSWORD IS ENCRYPTED AGAIN :")
                    ask = input("DOES YOU WANT TO SEE YOUR ENCRYPTED PASSWORD ? (Y/N) :")
                    for i in password :
                        print("PLEASE WAIT...")
                    if ask == "Y" or ask == "y" or ask == "YES" or ask == "yes" or ask == "SURE" or ask == "sure" or ask == "Sure" or ask == "Yes" or ask == "Do it" or ask == "do it" or ask == "DO IT" or ask == " please do it" or ask == " Please do it" or ask == " PLEASE DO IT" :
                        print("THIS IS YOUR ENCRYPTED PASSWORD :" , message)
                        print("YOUR PASSWORD IS ENCRYPTED :")
                        n = 0
                        while n <= 3 :
                            n += 1
                            enter = input("ENTER YOUR PASSWORD FOR CHECK AND TESTING  :")
                            for r in range(1 , 5 , 1) :
                                print("PLEASE WAIT YOUR PASSWORD IS CHECKING ...")
                            if enter == password :
                                print("YOUR PASSWORD IS CORRECT :")
                                print("THIS IS YOUR PASSWORD KEY FOR DECRYPTING YOUR PASSWORD :" , key) 
                                enter_again = input("ENTER YOUR PASSWORD KEY :")
                                if enter_again == str(key) :
                                    print("YOUR PASSWORD IS DECRYPTED :")
                                    print("THIS IS THE PASSWORD PROTECTED  LAYER  :" , lock.decrypt(message).decode())
                                    if secrets.compare_digest(lock.decrypt(message).decode() , lock.decrypt(message).decode()) :
                                        print("AND THIS IS YOUR PASSWORD :" , password)
                                        break
                                elif enter_again != str(key) :
                                    print("YOUR PASSWORD KEY IS INCORRECT :")
                                    print("PLEASE ENTER YOUR PASSWORD KEY AGAIN :")
                            else :
                                print("YOUR PASSWORD IS INCORRECT :")
                                print("PLEASE ENTER YOUR PASSWORD AGAIN :")
                                if n == 3 :
                                    print("SORRY YOU HAVE ENTERED YOUR PASSWORD INCORRECTLY 3 TIMES :")
                                    print("PLEASE TRY AGAIN LATER :")
                                    break
                    elif ask == "N" or ask == "n" or ask == "NO" or ask == "no" or ask == "No" or ask == "NOT NOW" or ask == "not now" or ask == "Not now" or ask == "STOP" or ask == "STOP IT" or ask == "LEAVE" or ask == "LEAVE IT" or ask == "leave" or ask == "leave it" or ask == "leave it now" or ask == "LEAVE IT NOW" or ask == 'stop' or ask == 'stop it'  or ask == "STOP IT NOW" or ask == "Stop it now" :
                        print("AS YOUR WISH .")
                        print("YOUR PASSWORD IS ENCRYPTED :")
                        n = 0
                        while n <= 3 :
                            n += 1
                            enter = input("ENTER YOUR PASSWORD FOR CHECK AND TESTING  :")
                            for r in range(1 , 5 , 1) :
                                print("PLEASE WAIT YOUR PASSWORD IS CHECKING ...")
                                if enter == password :
                                    print("YOUR PASSWORD IS CORRECT :")
                                    print("THIS IS YOUR PASSWORD KEY FOR DECRYPTING YOUR PASSWORD :" , key) 
                                    enter_again = input("ENTER YOUR PASSWORD KEY :")
                                    if enter_again == str(key) :
                                        print("YOUR PASSWORD IS DECRYPTED :")
                                        print("THIS IS THE PASSWORD PROTECTED  LAYER  :" , lock.decrypt(message).decode())
                                        if secrets.compare_digest(lock.decrypt(message).decode() , lock.decrypt(message).decode()) :
                                            print("AND THIS IS YOUR PASSWORD :" , password)
                                            break
                                    elif enter_again != str(key) :
                                        print("YOUR PASSWORD KEY IS INCORRECT :")
                                        print("PLEASE ENTER YOUR PASSWORD KEY AGAIN :")
                                else :
                                    print("YOUR PASSWORD IS INCORRECT :")
                                    print("PLEASE ENTER YOUR PASSWORD AGAIN :")
                                    if n == 3 :
                                        print("SORRY YOU HAVE ENTERED YOUR PASSWORD INCORRECTLY 3 TIMES :")
                                        print("PLEASE TRY AGAIN LATER :")
                                        break
                    else :
                        print("YOU HAVE IN VALID COMMAND")
                        print("RESTART THE PROGRAM.")
                elif choice3 == "N" or  choice3 == "n" or choice3 == "NO" or choice3 == "no" or choice3 == "No" or choice3 == "NOT NOW" or choice3 == "not now" or choice3 == "Not now" or choice3 == "STOP" or choice3 == "STOP IT" or choice3 == "LEAVE" or choice3 == "LEAVE IT" or choice3 == "leave" or choice3 == "leave it" or choice3 == "leave it now" or choice3 == "LEAVE IT NOW" or choice3 == 'stop' or choice3 == 'stop it'  or choice3 == "STOP IT NOW" or choice3 == "Stop it now" :
                    print("OK AS YOUR WISH ")
                    print("YOUR PASSWORD IS ENCRYPTED :")
                    key = Fernet.generate_key()
                    lock = Fernet(key)
                    number = str(rand)
                    n = number.split()
                    transform = secrets.choice(n)
                    message = lock.encrypt(transform.encode())
                    ask = input("DOES YOU WANT TO SEE YOUR ENCRYPTED PASSWORD ? (Y/N) :")
                    if ask == "Y" or ask == "y" or ask == "YES" or ask == "yes" or ask == "SURE" or ask == "sure" or ask == "Sure" or ask == "Yes" or ask == "Do it" or ask == "do it" or ask == "DO IT" or ask == " please do it" or ask == " Please do it" or ask == " PLEASE DO IT" :
                        for i in password :
                            print("PLEASE WAIT...")
                        print("THIS IS YOUR ENCRYPTED PASSWORD :" , message)
                        n = 0
                        while n <= 3 :
                            n += 1
                            enter = input("ENTER YOUR PASSWORD FOR CHECK AND TESTING  :")
                            for r in range(1 , 5 , 1) :
                                print("PLEASE WAIT YOUR PASSWORD IS CHECKING ...")
                            if enter == password :
                                print("YOUR PASSWORD IS CORRECT :")
                                print("THIS IS YOUR PASSWORD KEY FOR DECRYPTING YOUR PASSWORD :" , key) 
                                enter_again = input("ENTER YOUR PASSWORD KEY :")
                                if enter_again == str(key) :
                                    print("YOUR PASSWORD IS DECRYPTED :")
                                    print("THIS IS THE PASSWORD PROTECTED  LAYER  :" , lock.decrypt(message).decode())
                                    if secrets.compare_digest(lock.decrypt(message).decode() , lock.decrypt(message).decode()) :
                                        print("AND THIS IS YOUR PASSWORD :" , password)
                                        break
                                elif enter_again != str(key) :
                                    print("YOUR PASSWORD KEY IS INCORRECT :")
                                    print("PLEASE ENTER YOUR PASSWORD KEY AGAIN :")
                            else :
                                print("YOUR PASSWORD IS INCORRECT :")
                                print("PLEASE ENTER YOUR PASSWORD AGAIN :")
                                if n == 3 :
                                    print("SORRY YOU HAVE ENTERED YOUR PASSWORD INCORRECTLY 3 TIMES :")
                                    print("PLEASE TRY AGAIN LATER :")
                                    break
                    elif ask == "N" or ask == "n" or ask == "NO" or ask == "no" or ask == "No" or ask == "NOT NOW" or ask == "not now" or ask == "Not now" or ask == "STOP" or ask == "STOP IT" or ask == "LEAVE" or ask == "LEAVE IT" or ask == "leave" or ask == "leave it" or ask == "leave it now" or ask == "LEAVE IT NOW" or ask == 'stop' or ask == 'stop it'  or ask == "STOP IT NOW" or ask == "Stop it now" :
                        print("AS YOUR WISH .")
                        print("YOUR PASSWORD IS ENCRYPTED :")
                        n = 0
                        while n <= 3 :
                            n += 1
                            enter = input("ENTER YOUR PASSWORD FOR CHECK AND TESTING  :")
                            for r in range(1 , 5 , 1) :
                                print("PLEASE WAIT YOUR PASSWORD IS CHECKING ...")
                            if enter == password :
                                print("YOUR PASSWORD IS CORRECT :")
                                print("THIS IS YOUR PASSWORD KEY FOR DECRYPTING YOUR PASSWORD :" , key) 
                                enter_again = input("ENTER YOUR PASSWORD KEY :")
                                if enter_again == str(key) :
                                    print("YOUR PASSWORD IS DECRYPTED :")
                                    print("THIS IS THE PASSWORD PROTECTED  LAYER  :" , lock.decrypt(message).decode())
                                    if secrets.compare_digest(lock.decrypt(message).decode() , lock.decrypt(message).decode()) :
                                        print("AND THIS IS YOUR PASSWORD :" , password)
                                        break
                                elif enter_again != str(key) :
                                    print("YOUR PASSWORD KEY IS INCORRECT :")
                                    print("PLEASE ENTER YOUR PASSWORD KEY AGAIN :")
                            else :
                                print("YOUR PASSWORD IS INCORRECT :")
                                print("PLEASE ENTER YOUR PASSWORD AGAIN :")
                                if n == 3 :
                                    print("SORRY YOU HAVE ENTERED YOUR PASSWORD INCORRECTLY 3 TIMES :")
                                    print("PLEASE TRY AGAIN LATER :")
                                    break
                    else :
                        print("YOU HAVE IN VALID COMMAND")
                        print("RESTART THE PROGRAM.")
                else :
                    print("YOU GET AN INVALID COMMAND ")    
                    print("RESET THE PROGRAM .")
            elif choice2 == "N" or  choice2 == "n" or choice2 == "NO" or choice2 == "no" or choice2 == "No" or choice2 == "NOT NOW" or choice2 == "not now" or choice2 == "Not now" or choice2 == "STOP" or choice2 == "STOP IT" or choice2 == "LEAVE" or choice2 == "LEAVE IT" or choice2 == "leave" or choice2 == "leave it" or choice2 == "leave it now" or choice2 == "LEAVE IT NOW" or choice2 == 'stop' or choice2 == 'stop it'  or choice2 == "STOP IT NOW" or choice2 == "Stop it now" :
                print("AS YOUR WISH ")
                print("YOUR PASSWORD IS ENCRYPTED :")
                key = Fernet.generate_key()
                lock = Fernet(key)
                binary = secrets.choice(a)
                message = lock.encrypt(binary.encode())
                ask = input("DOES YOU WANT TO SEE YOUR ENCRYPTED PASSWORD ? (Y/N) :")
                if ask == "Y" or ask == "y" or ask == "YES" or ask == "yes" or ask == "SURE" or ask == "sure" or ask == "Sure" or ask == "Yes" or ask == "Do it" or ask == "do it" or ask == "DO IT" or ask == " please do it" or ask == " Please do it" or ask == " PLEASE DO IT" :
                    for i in password :
                        print("PLEASE WAIT...")
                    print("THIS IS YOUR ENCRYPTED PASSWORD :" , message)
                    n = 0
                    while n <= 3 :
                        n += 1
                        enter = input("ENTER YOUR PASSWORD FOR CHECK AND TESTING  :")
                        for r in range(1 , 5 , 1) :
                            print("PLEASE WAIT YOUR PASSWORD IS CHECKING ...")
                        if enter == password :
                            print("YOUR PASSWORD IS CORRECT :")
                            print("THIS IS YOUR PASSWORD KEY FOR DECRYPTING YOUR PASSWORD :" , key) 
                            enter_again = input("ENTER YOUR PASSWORD KEY :")
                            if enter_again == str(key) :
                                print("YOUR PASSWORD IS DECRYPTED :")
                                print("THIS IS THE PASSWORD PROTECTED  LAYER  :" , lock.decrypt(message).decode())
                                if secrets.compare_digest(lock.decrypt(message).decode() , lock.decrypt(message).decode()) :
                                    print("AND THIS IS YOUR PASSWORD :" , password)
                                    break
                            elif enter_again != str(key) :
                                print("YOUR PASSWORD KEY IS INCORRECT :")
                                print("PLEASE ENTER YOUR PASSWORD KEY AGAIN :")
                        else :
                            print("YOUR PASSWORD IS INCORRECT :")
                            print("PLEASE ENTER YOUR PASSWORD AGAIN :")
                            if n == 3 :
                                print("SORRY YOU HAVE ENTERED YOUR PASSWORD INCORRECTLY 3 TIMES :")
                                print("PLEASE TRY AGAIN LATER :")
                                break
                elif ask == "N" or ask == "n" or ask == "NO" or ask == "no" or ask == "No" or ask == "NOT NOW" or ask == "not now" or ask == "Not now" or ask == "STOP" or ask == "STOP IT" or ask == "LEAVE" or ask == "LEAVE IT" or ask == "leave" or ask == "leave it" or ask == "leave it now" or ask == "LEAVE IT NOW" or ask == 'stop' or ask == 'stop it'  or ask == "STOP IT NOW" or ask == "Stop it now" :
                    print("AS YOUR WISH ")
                    print("YOUR PASSWORD IS ENCRYPTED.")
                    n = 0 
                    while n <= 3 :
                        n += 1
                        enter = input("ENTER YOUR PASSWORD FOR CHECK AND TESTING  :")
                        for r in range(1 , 5 , 1) :
                            print("PLEASE WAIT YOUR PASSWORD IS CHECKING ...")
                        if enter == password :
                            print("YOUR PASSWORD IS CORRECT :")
                            print("THIS IS YOUR PASSWORD KEY FOR DECRYPTING YOUR PASSWORD :" , key) 
                            enter_again = input("ENTER YOUR PASSWORD KEY :")
                            if enter_again == str(key) :
                                print("YOUR PASSWORD IS DECRYPTED :")
                                print("THIS IS THE PASSWORD PROTECTED  LAYER  :" , lock.decrypt(message).decode())
                                if secrets.compare_digest(lock.decrypt(message).decode() , lock.decrypt(message).decode()) :
                                    print("AND THIS IS YOUR PASSWORD :" , password)
                                    break
                            elif enter_again != str(key) :
                                print("YOUR PASSWORD KEY IS INCORRECT :")
                                print("PLEASE ENTER YOUR PASSWORD KEY AGAIN :")
                        else :
                            print("YOUR PASSWORD IS INCORRECT :")
                            print("PLEASE ENTER YOUR PASSWORD AGAIN :")
                            if n == 3 :
                                print("SORRY YOU HAVE ENTERED YOUR PASSWORD INCORRECTLY 3 TIMES :")
                                print("PLEASE TRY AGAIN LATER :")
                                break
                else :
                    print("RESET THE PROGRAM YOU ENTER WRONG COMMAND.")
            else :
                print("RESET THE PROGRAM YOU ENTER WRONG COMMAND.")
        elif enter_again == "n" or enter_again == "NO" or  enter_again == "no" or enter_again == "N" or enter_again == "not now" or enter_again == "NOT NOW" or enter_again == "STOP" or enter_again == "stop" or enter_again == "LEAVE" or enter_again == "leave" or enter_again == "LEAVE IT" or enter_again == "leave it" :
            print("AS YOU WISH")
            for i in range(1 , 5 ,1) :
                print("PLEASE WAIT....")
            print("OK AS YOUR WISH")
            key = Fernet.generate_key()
            lock = Fernet(key)
            protect = lock.encrypt(password.encode())
            n = 0
            while n <= 3 :
                n += 1
                enter = input("ENTER YOUR PASSWORD FOR CHECK AND TESTING  :")
                for r in range(1 , 5 , 1) :
                    print("PLEASE WAIT FOR CHECKING PASSWORD :")
                if enter == password and protect is protect :
                    print("YOUR DON'T HAVE ANY PROTECT KEY SO  YOU HAVE JUST PASSWORD :")
                    print("THIS IS YOUR PASSWORD :" , lock.decrypt(protect).decode())
                    break
                else :
                    print("PASSWORD IS INCORRECT :")
                    print("TRY AGAIN ")
                    if n == 3 :
                        print("YOU ALREADY APPY THREE TIMES NOW TIME UP .")
                        break
        else :
            print("YOU AGAIN ENTER WRONG COMMAND \n RESET THE PROGRAM FOR TRY AGAIN .")

elif weak in password :
    print("SORRY YOUR PASSWORD IS WEAK :")
    print("PLEASE CHANGE YOUR PASSWORD :") 
