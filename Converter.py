


def converter():
    usd_to_kzt=501.98
    eur_to_kzt=591.73
    rub_to_kzt=6.75
    print("Choose the currency:", "1. USD", "2. EUR" ,"3. RUB" ,"4. KZT",sep="\n")
    a=int(input("Your choice: "))
    if a==1:
        print("1. USD --> KZT", "2. USD --> EUR", "3. USD --> RUB", sep="\n")
        a1=int(input("Choose: "))
        if a1==1:
            a2=float(input("Enter your amount: "))
            print("------------------------")
            print(f"{a2} USD --> {a2*usd_to_kzt:.2f} KZT")
        elif a1==2:
            a2=float(input("Enter your amount: "))
            print("--------------------------")
            print(f"{a2} USD --> {a2*usd_to_kzt/eur_to_kzt:.2f} EUR")
        elif a1==3:
            a2=float(input("Enter your amount: "))
            print("--------------------------")
            print(f"{a2} USD --> {a2*usd_to_kzt/rub_to_kzt:.2f} RUB")
    elif a==2:
        print("1. EUR --> KZT", "2. EUR --> USD" , "3. EUR --> RUB", sep="\n")
        a1=int(input("Choose: "))
        if a1==1:
            a2=float(input("Enter your amount: "))
            print("------------------------")
            print(f"{a2} EUR --> {a2*eur_to_kzt:.2f} KZT")
        elif a1==2:
            a2=float(input("Enter your amount: "))
            print("--------------------------")
            print(f"{a2} EUR --> {a2*eur_to_kzt/usd_to_kzt:.2f} USD")
        elif a1==3:
            a2=float(input("Enter your amount: "))
            print("--------------------------")
            print(f"{a2} EUR --> {a2*eur_to_kzt/rub_to_kzt:.2f} RUB")
    elif a==3:
        print("1. RUB --> KZT", "2. RUB --> USD", "3. RUB --> EUR ",sep="\n")
        a1=int(input("Choose: "))
        if a1==1:
            a2=float(input("Enter your amount: "))
            print("------------------------")
            print(f"{a2} RUB --> {a2*rub_to_kzt:.2f} KZT")
        elif a1==2:
            a2=float(input("Enter your amount: "))
            print("--------------------------")
            print(f"{a2} RUB --> {a2*rub_to_kzt/usd_to_kzt:.2f} USD")
        elif a1==3:
            a2=float(input("Enter your amount: "))
            print("--------------------------")
            print(f"{a2} RUB --> {a2*eur_to_kzt/rub_to_kzt:.2f} EUR")
    elif a==4:
        print("1. KZT --> USD", "2. KZT --> EUR","3. KZT --> RUB" , sep="\n")
        a1=int(input("Choose: "))
        if a1==1:
            a2=float(input("Enter your amount: "))
            print("------------------------")
            print(f"{a2} KZT --> {a2/usd_to_kzt:.2f} USD")
        elif a1==2:
            a2=float(input("Enter your amount: "))
            print("--------------------------")
            print(f"{a2} KZT --> {a2/eur_to_kzt:.2f} EUR")
        elif a1==3:
            a2=float(input("Enter your amount: "))
            print("--------------------------")
            print(f"{a2} KZT --> {a2/rub_to_kzt:.2f} RUB")
    print("\nDo you need convertation again?", "1. YES", "2 . NO", sep="\n")
    ch=int(input())
    if ch==1:
        converter()
    elif ch==2:
            print("Stop converting")
converter()



