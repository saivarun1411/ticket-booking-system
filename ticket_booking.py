capacity=350
remaining_seats=capacity
total_bookings=0
tickets_sold=0
rejected_bookings=0
 
while remaining_seats>0:
	tickets=int(input("enter number of tickets(0 to exit): "))
	
	if tickets==0:
		break
	if tickets < 1 or tickets > 15:
		rejected_bookings+=1
		print("BOOKING REJECTED - not enough seats")
		continue
	valid= True
	for i in range(tickets):
		age=int(input(f"enter age of the person{i+1}: "))
		if age < 12:
			valid=False
			break
	if not valid:
		rejected_bookings+=1
		print("BOOKING REJECTED -Age restriction")
		continue
	total_bookings += 1
	tickets_sold += tickets
	remaining_seats -= tickets
	print(f"BOOKING CONFIRMED -{tickets} tickets")
print("Final Report:")
print(f"Total Bookings: {total_bookings}")
print(f"Rejected Bookings: {rejected_bookings}")
print(f"Remaining Seats: {remaining_seats}")