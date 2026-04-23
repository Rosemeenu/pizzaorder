print("Welcome to pizza deliveries")
size = input("What size do you want? .S,M,L:")
pepperoni =input("do you  need pepperoni?Y,N:")
extra_cheese = input("Do you want extra cheese?y,N:")
bill =0
if size == 'S':
    bill +=15
elif size =='M':
    bill +=20
elif size=='L':
    bill+=25
else:
    print("you typed the wrong inputs ")
if pepperoni =="Y":
    if size =="S":
        bill+=2
    else:
        bill +=3
if extra_cheese =="y":
    bill+=1
print(f"Your final bill is: ${bill}.")
