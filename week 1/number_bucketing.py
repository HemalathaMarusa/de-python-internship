a={
    "FizzBuzz":0,
    "Fizz":0,
    "Buzz":0,
    "Number":0
}
b={
    "Even":0,
    "Odd":0
}
for i in range(1,101):
    if i%15==0:
        a["FizzBuzz"]+=1
    elif i%3==0:
        a["Fizz"]+=1
    elif i%5==0:
        a["Buzz"]+=1
    else:
        a["Number"]+=1
    if i%2==0:
        b["Even"]+=1
    else:
        b["Odd"]+=1
for key,value in sorted(a.items(),key=lambda x:x[1],reverse=True):
    print(f"{key}:{value}",end=",")
for key,value in sorted(b.items(),key=lambda x:x[1],reverse=True):
    print(f"{key}:{value}")