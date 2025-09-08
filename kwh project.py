while True:

 kwh = int(input("Enter the kilowatt hours used: "))

 if kwh <= 1000:
    total_cents = kwh * 7.633
 else:
    total_cents = 1000 * 7.633 + (kwh - 1000) * 9.259

 total_dollars = total_cents / 100
 print (total_dollars)
 again = input("you wanna calculate another price? (y/n): ").strip().lower()
 if again == "n":
     print("closing...")
     break