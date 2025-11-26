crawfish_pie_slice=3.65
crawfish_pie=22.00
king_cake_slice=4.95
croissant=3.95
catfish_poboy=14.95
roast_beef_poboy=13.95
sausage_poboy=12.95
gumbo=5.95
total=0.0
ordering=True
print("Boudreaux & Thibodeaux's Restaurant")
print("-------------------------------")
while ordering:

    print("\n Menu:")
    print("1. Gumbo: $5.95")
    print("2. King Cake Slice: $4.95")
    print("3. Croissant: $3.95")
    print("4. Crawfish Pie (By the Slice): $3.65")
    print("5. Catfish Poboy: $14.95")
    print("6. Roast Beef Poboy: $13.95")
    print("7. Sausage Poboy: $12.95")
    choice=input("What would you like to order? Please enter an appropiate number.")
    if choice == "1":
        quantity=int(input("how many Gumbo would you like?"))
        total+=5.95*quantity
        print(f"Added {quantity} Gumbo(s) to your order.")
    elif choice == "2":
         quantity=int(input("how many King Cake Slices would you like?"))
         total+=4.95*quantity
         print(f"Added {quantity} Slice(s) to your order.")
    elif choice == "3":
        quantity=int(input("how many Croissants would you like?"))
        total+=3.95*quantity
        print(f"Added {quantity} Croissant(s) to your order.")
    elif choice == "4":
        quantity=int(input("how many Slices would you like?"))
        total+=3.65*quantity
        print(f"Added {quantity} Slices(s) to your order.")
    elif choice == "5":
        quantity=int(input("how many Orders would you like?"))
        total+=14.95*quantity
    elif choice == "6":
        quantity=int(input("how many Orders would you like?"))
        total+=13.95*quantity
    elif choice == "7":
        quantity=int(input("how many Orders would you like?"))
        total+=12.95*quantity
    else:
        print("Invalid input. Please select an appropiate number.")
    again=input("Would you like anything else today?(yes/no):").lower()
    if again == "no":
        ordering=False


#calculate tax 
tax_rate=0.0945
tax=total*tax_rate
final_price=total+tax
print("\n---- Your Order ----")
print(f"Your Total is: ${final_price:.2f}")