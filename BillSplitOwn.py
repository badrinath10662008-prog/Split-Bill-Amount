def split_bill():
    try:
        total_bill = float(input("Enter the total bill amount: "))
        if total_bill <= 0:
            print("The bill amount must be graeater then zero.")
            return
        
        total_people = int(input("Enter total number of people: "))
        if total_people <= 0:
            print("There should be at least one person.")
            return

        tip_amount = float(input("Enter the tip amount: "))
        if tip_amount < 0:
            print("Enter the valid tip amount.")
        
        tip_percentage = total_bill*(tip_amount/100)
        total_amount = total_bill + tip_percentage
        per_person = total_amount/total_people
           

        print("\n-- Bill Split Summary --")
        print(f"Total Amount:${total_amount:.2f}")
        print(f"Tip Percentage:${tip_percentage:.2f}")
        print(f"Per Person:${per_person:.2f}")

    except ValueError:
        print("Enter the proper numeric values.")

if __name__ == "__main__":
    split_bill()
        
