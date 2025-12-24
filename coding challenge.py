
# askpass=input("Hey,you have a problem with weak passwords? Try using our services. Enter 'yes' to continue: ")
# if askpass=="yes":
#     ask_mid_name=input("Enter your middle name:   ")
#     fav_pasta=input("Enter your favourite type of pasta:   ")
#     any_num=input("Enter any number:  ")
#     symbol=input("Enter any symbol (e.g & or $):   ")
#     import random
#     new_pass=[ask_mid_name,fav_pasta,any_num,symbol]
#     password="".join(random.sample(new_pass,k=4))
#     print("Your new stronger password option is",password)
#     print("Thank you for using our services :)")
# else:
#     print("I guessed you have a strong password,thanks for using our services :)")

#segi tiga piramid

# rows=int(input("Enter your rows:"))
# for i in range(1,rows+1):
#     print(" "*(rows-i)+"*"*(2*i-1))
# kalau input 5
# row 1(ruang kosong" " ada 4,1 bintang kalau ikut formula)
# result dia:
# (    *)
# (   ***)
# (  *****) and sambunggg setell


#chapter4
#Challenge code 1

# password = input("Enter your password: ")
#
# if len(password) < 8:
#     print("Password too short!")
#     password = "HahaHihiHuhu123"
#     print("Here is a password for you:", password)
# elif password[0].isdigit():
#     print("Password cannot start with a number!")
#     password = "HahaHihiHuhu123"
#     print("Here is a password for you:", password)
# else:
#     print("Password accepted!")
#
# confirm = input("Re-enter your password to confirm: ")
#
# if confirm == password:
#     print("Password confirmed successfully!")
# else:
#     print("Passwords do not match. Try again.")



#code challenge 2
#
# day = input("What day is it today? (Monday to Friday): ")
#
# time = float(input("Enter the time in 24-hour format (e.g. 17.30): "))
#
# if time < 12.00:
#     session = "Morning"
# else:
#     session = "Afternoon"
#
# timetable = {
#     "Monday": {"Morning": "Computer Science", "Afternoon": "None"},
#     "Tuesday": {"Morning": "Maths", "Afternoon": "Science"},
#     "Wednesday": {"Morning": "English", "Afternoon": "None"},
#     "Thursday": {"Morning": "Computer Science", "Afternoon": "Computer Science"},
#     "Friday": {"Morning": "Music", "Afternoon": "None"}
# }
#
# if day in timetable:
#     subject = timetable[day][session]
#
#     if subject == "None":
#         print("You have no subject to study now. Take a break, Sara!")
#     else:
#         print("You should be studying:", subject)
#
#         if day == "Thursday" and subject == "Computer Science":
#             print("Topic to study: Python programming and algorithms.")
# else:
#     print("That is not a valid day. Please enter Monday to Friday only.")


# Program to check if a year is a leap year or a common year
#
# year = int(input("Enter a year (Gregorian calendar started in 1582): "))
#
# while year < 1582:
#     print("The Gregorian calendar started in 1582. Please enter a valid year.")
#     year = int(input("Enter a year again: "))
#
# if year % 400 == 0:
#     print(year, "is a leap year.")
# elif year % 100 == 0:
#     print(year, "is a common year.")
# elif year % 4 == 0:
#     print(year, "is a leap year.")
# else:
#     print(year, "is a common year.")

# for x in "banaan":
#     print(x)
# word="wheels"
# for i in word:
#     if i !="e":
#         print(i,end="")

# for a in range(1,4):
#     for t in range(4):
#         print(a*t)

# numbers=[]
# num_count=int(input("how many numbers?"))
# for i in range(num_count):
#     num=int(input("Enter number:"))
#     numbers.append(num)
#     print(numbers)
#
# smallest= numbers[0]
# for num in numbers:
#     if num < smallest:
#         smallest = num
# print("The smallest number is ",smallest)

# for x in range (6):
#     print(x)
# print('Finally finished')
#
# for i in range(5):
#     if i ==3:
#         break
#     print""
# numbers=[1,3,5,7,9,11]
# for number in numbers:
#     if number ==7:
#         print("Found 7")
#         # break
#     print(f"current number: {number}")
#     print("current number:",number)




# sum=0
# n=int(input("Enter how many numbers?:"))
# for i in range (0,n+1):
#     sum+=i
# print(sum)


#
# word=(input("Enter a word: "))
# word_count=0
# for i in word:
#     if i in "aeiouAEIOU":
#         word_count+=1
# print(word_count)

#
# number=int(input("Enter a number: "))
#
# for i in range(1,11):
#     sum=number*i
#     print(i,"x",number,"=",sum)

#coding challenge 4 chapter 5
#
# for i in range(1000000,-1,-100000):
#     print(i)
# print("\nBonus score point loss")

#coding challenge 4 (b)

# p=input("\nEnter your password:  ")
# while p!="python123":
#     print("\nYour password is incorrect")
#     print('(Hint:python***)')
#     p = input("\nEnter your password again:  ")
# print("\nCongrats,your password is correct")

#coding challenge 5(a)

# row=0
# while row<4:
#     column=0
#     while column<4:
#         print("*",end="")
#         column+=1
#     row+=1
#     print()



#coding challenge 5b

# for i in range(5,0,-1):
#     for j in range(i):
#         print("*",end="")
#     print()

#coding challenge

# mid_name=input("Enter your middle name: ")
# num=(input("Enter any number: "))
# fav_pasta=input("What is your favourite pasta? :")
# symbol=input("Enter any symbol(e.g. & or $) :")
# print(mid_name+num+symbol+fav_pasta)

#letak","= ada space,letak "+" xde jarak,maha lip mahal

# money_pocket=int(input("Enter money pocket per week"))
# spend=int(input("Enter spend per week"))
# a=money_pocket*4*12
# b=spend*12*4
# c=a-b
# print("The money remaining after a year","RM",c)

# pass=input("Enter password: ")
# if len(pass)<8 or pass[0].isdigit():
#     print("your password has been rejected\n Your pasword is hahahahah")
# else:
#     print("your password is accepted")
#
# match=False
# while match==False:
#     pass2=input("re-Enter password: ")
#     if pass2==pass:
#         print("try again")
#         match=True
#     else:
#         print("your pass accepted")
# odd_num=(1,3,5)
# even_num=(2,4,6)
# a=odd_num+even_num
# print(a*3)
# my_list=["dog","cat","bird"]
# my_tuple=tuple(my_list)
# print(my_tuple)
#
# my_list=list(my_tuple)
# my_list.append("fish")
# my_list.insert(1,"rabbit")
# print(my_list)
#
# nested_tuple=((1,2),(3,4))
# print(nested_tuple[1])
#
# num={1,2,3,4,5,"haha"}
# print(len(num))
# print(num)
# num.clear()
# print(num)

#
# sentence= "this is a test sentence, and this is a test"
# a=sentence.split()
# unique=set(a)
# print(unique)
# print(len(unique))
#
# list1=[1,2,3,4,5,6]
# list2=[4,5,6,7,8,9]
# set1,set2=set(list1),set(list2)
# print(set1&set2)

#set_a - set_b
# set_a={1,2,3,4,5}
# set_b={3,4,5,6,7}
# set_a.difference_update(set_b)
# print(set_a)
# a= set_a-set_b
# print(a)
# fruit={"haha":2}
# print(fruit.get("not","haha"))

# nama=input("Masukkan nama anda: ")
# umur=int(input("Masukkan umur anda:"))
# if umur>17:
#     print("Selamat datang",nama,"!")
#     print("Anda boleh memohon universiti")

# print("Harga Parking\n "
#       "1.Kereta(Kadar:RM2.00 sejam)\n "
#       "2.Motosikal(Kadar:RM1.00 sejam)\n"
#       " 3.Lori(Kadar:RM3.50 sejam)\n")
# a=int(input("Masukkan pilihan jenis kenderaan(1,2 atau 3): "))
# b=float(input("Masukkan bilangan jam kenderaan parking: "))
# if a==2:
#     c=(a*b)*(0.9)
#     print("\nHarga parking anda ialah RM",f"{c:.2f}")
# elif a==1 or a==3:
#     c=(a*b)
#     print("\nHarga parking anda ialah RM",f"{c:.2f}")
# else:
#     print("Maaf Ralat")

# bil_elemen=int(input("Masukkan bilangan elemen Fibonacci yang ingin dilihat"))
# listFibonacci=[0,1]
# for i in range(bil_elemen):


