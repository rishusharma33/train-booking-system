import random

class Train:
    def __init__(self,train_name,start,end,fare,seats):
        self.train_name=train_name
        self.start=start
        self.end=end
        self.fare=fare
        self.seats=seats

    def update_seats_from_file(self):
        booked_count = 0
        try:
            chart="chart.txt"
            with open(chart,"r") as f:
                lines = f.readlines()
                for line in lines:
                    if self.train_name in line:
                        booked_count += 1
        except FileNotFoundError:
            booked_count = 0


        self.seats= max(0,self.seats - booked_count)

    
    def getstatus(self):
            print(f'\nTrain Name : {self.train_name}')
            print(f'Fare       : Rs {self.fare}')
            print(f'Seats Left : {self.seats}\n')
            choice=input("Do you want to book the ticket for this journey? Yes/No :")
            return choice.lower()=='yes'
    
    
    def Check_ticket_status(self, c_pnr):
        file_path = "chart.txt"
        c_pnr = c_pnr.strip().upper()   # normalize input

        found = False

        try:
            with open(file_path, "r") as f:
                data = f.read()

            tickets = data.split("------------------------------")

            for ticket in tickets:
                if f"PNR Number     : {c_pnr}" in ticket:
                    print("\n--- Ticket Found ---")
                    print(ticket)
                    found = True
                    break

            if not found:
                print("❌ PNR not found")

        except FileNotFoundError:
            print("No bookings found")


        


    def book(self,passenger_name,age,sex,seat_preference):
        if self.seats<=0:
            print("Sorry, no seats available, Try Tatkal")
            return
        
        print('Fill Your Details')
        self.passenger_name = passenger_name
        self.age = age
        self.sex = sex
        self.seat_preference = seat_preference
        self.pnr=random.randint(1000000,9999999)
        self.seats-=1

        print('\n--- Ticket Confirmed ---')
        print(f'Passenger Name : {self.passenger_name}')
        print(f'From → TO      : {self.start} to {self.end}')
        print(f'Train Name     : {self.train_name}')
        print(f'Seat Pref      : {self.seat_preference}')
        print(f'PNR Number     : IR{self.pnr}')
    
        file_path=r"E:\practice\Projects\chart.txt"
        with open(file_path,'a') as f:
            f.write(f"""
Passenger Name : {self.passenger_name}
From -> TO     : {self.start} to {self.end}
Train Name     : {self.train_name}
PNR Number     : IR{self.pnr}

------------------------------
""")

        

# Main Program---------------------------------------------
# intercity=Train("Intercity Express",start,end,85,195)
# intercity.update_seats_from_file()

print('''\n-----Welcome to Indian Railways------ 
        (Apki Yatra Subh Ho)

\n1.Book Ticket
2.Check Status
3.Exit''')

# help=int(input("\nHum Apki kya sahayta kar skte hai ?\n"))
# if help==1:
#     s_pnr=input("Enter your PNR: ")
#     Train()
#     Train.Check_ticket_status(s_pnr)

menu_choice = input("\nEnter your choice: ")
if menu_choice == "1":
    start=input("\nEnter the Starting station:").lower()
    end=input("Enter the Ending Station:").lower()

    trains=[Train("Intercity Express",'Delhi','Jaipur',85,150),
    Train("Delhi Express",'Delhi','Jaipur',90,140),
    Train("Rajdhani Express",'Kamakhya','Delhi',250,95),
    Train("Gareebrath Express",'Udhampur','Durg',290,101),
    Train("Ltt Express",'Lokmanyatilak','New Jalpaiguri',180,127)]

    matching_trains=[]

    for train in trains:
        train.update_seats_from_file()
        if train.start.lower()==start and train.end.lower()==end:
            matching_trains.append(train)
        
    if not matching_trains:
        print("No train available for this route")
        exit()

    print('\nAvailable Trains:')
    for idx,i in enumerate(matching_trains,start=1):
        print(f"{idx}. {i.train_name} | Fare: Rs {i.fare} | Seats Left: {i.seats}")

    choice = int(input("\nEnter train number to book: "))
    selected_train = matching_trains[choice-1]

    if selected_train.getstatus():
        print("---Enter the Details---")
        name=input('\nEnter your name: ')
        age=input('Enter your age: ')
        sex=input('Enter your sex: ')
        seat_prefer=input('Enter your seat preference: ')
        selected_train.book(name,age,sex,seat_prefer)
elif menu_choice=="2":
    pnr = input("Enter your PNR (example IR1234567): ")

    temp_train = Train("Temp", "", "", 0, 0)
    temp_train.Check_ticket_status(pnr)
else:
    exit

