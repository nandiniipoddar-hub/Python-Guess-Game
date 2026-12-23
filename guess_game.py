import random
n=random.randint(1,100)
a=-1
guesses=0
while(a!=n):
    a=int(input("guess the number between 1 and 100:"))
    guesses+=1
    if(a>n):
        print("lower number please")

    else:
        print("higher number please")

print(f"you gussed the number {n} in {guesses} gusses")

              