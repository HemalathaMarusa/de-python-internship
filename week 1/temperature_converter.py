a=float(input("Enter a value:"))
b=input("Enter unit(C/F/K):").upper()
if b=="C":
    C=a
    F=C*9/5+32
    K=C+273.15
    print(f"C={a:.2f} | F={F:.2f} | K={K:.2f}")
elif b=="K":
    K=a
    C=K-273.15
    F=C*9/5+32
    print(f"C={a:.2f} | F={F:.2f} | K={K:.2f}")
elif b=="F":
    F=a
    C=(F-32)*5/9
    K=C+273.15
    print(f"C={a:.2f} | F={F:.2f} | K={K:.2f}")



