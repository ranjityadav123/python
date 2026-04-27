import random

while True:
    random_num=random.randint(0,20)
    print(random_num)
    count=0
    while True:
        count +=1
        user_num=int(input("Guess the number:"))
        if user_num==random_num:
            print("Number guess sucessfully, you guessed in{count} trials")
            x= input("Do you want to continue?(y/n):")
            if x.lower()=='y':
                random_num=random.randint(0,20)
                print(random_num)
                count=0
                
                                        
