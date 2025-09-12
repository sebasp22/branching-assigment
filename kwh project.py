kwh = int(input("Enter the kilowatt hours used: "))

if kwh <= 1000:
   totalcents = kwh * 7.633
else:
   totalcents = 1000 * 7.633 + (kwh - 1000) * 9.259

total_dollars = totalcents / 100
print (total_dollars)
input ("Press Enter to exit")
print("closing...")
#Sebastian Pimentel
