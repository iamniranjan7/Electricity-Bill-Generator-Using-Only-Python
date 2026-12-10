

def take_name():
    while True:
        name = " ".join(input("Enter customer name: ").split())   # trim + collapse spaces
        letters_only = name.replace(" ", "").replace(".", "").replace("'", "")

        if not name:
            print("Name cannot be empty.")
        elif not letters_only.isalpha():
            print("Name must contain letters only (spaces, '.' and ' allowed).")
        elif not 2 <= len(name) <= 50:
            print("Name must be 2 to 50 characters long.")
        else:
            return name.title()



def take_units():
        
        units = float(input("Enter no of units you consumed:"))
        
        # try:
        #     units = float(units)
        # except ValueError:
        #     print("Invalid input. Please enter a number")
            
        
        if units in (float("inf"), float("-inf")):
            print("Units seems high. Please Check")
            
        elif units < 0:
            print("units cannot be negative")
        else:
            return units
        return units



def calculate_energy_charge(units):
    rate1 = 3.0
    rate2 = 4.5
    rate3 = 6.0
    rate4 = 7.5
    rate5 = 9.0

    if units < 0:
        print("Units cannot be negative")
        # return 0
    elif units <= 100:
        bill = units * rate1 
    elif units <= 200:
        bill =  (100 * rate1) + ((units - 100) * rate2)
    elif units <= 300:
        bill = (100 * rate1) + (100 * rate2) + ((units - 200) * rate3)
    elif units <= 500:
        bill = (100 * rate1) + (100 * rate2) + (100 * rate3) + ((units - 300) * rate4)
    else:
        bill = (100 * rate1) + (100 * rate2) + (100 * rate3) + (200 * rate4) + ((units - 500) * rate5)
    # print(f"before charges {bill}")
    return bill


def Fixed_charge(bill):
    charges = 50
    if bill >= 0:
        bill = bill + charges
    # print(f"After fixed charges{bill}")
    return round(bill,2)
    


def Meter_charge(bill):
    print(bill)
    charges = 25
    if bill >= 0:
        bill = bill + charges
    # print(f"After meter charges{bill}")
    return round(bill)


def subtotal(bill):
    # print(f"subtotal is {bill}")
    return bill


def calculate_duty(bill):
    duty_rate = 0.05
    aftr_d_rate = (bill * duty_rate) + bill
    # print(f"After duty rate{aftr_d_rate}")
    return aftr_d_rate
    

# take_name()
# t_units = take_units()
# calculated_energy = calculate_energy_charge(600)

# fxd_chrg = Fixed_charge(calculated_energy)
# mtr_chrg = Meter_charge(fxd_chrg)
# sb_total = subtotal(mtr_chrg)
# calculate_duty(sb_total)


#Everything All At Once

def Electricity_Bill():
    print("\n------ Electricity Bill Generator ------\n")

    # Step 1: Get customer details
    name = take_name()
    units = take_units()

    # Step 2: Calculate energy charges
    calculated_energy = calculate_energy_charge(units)

    # Step 3: Add fixed charges
    fxd_chrg = Fixed_charge(calculated_energy)

    # Step 4: Add meter charges
    mtr_chrg = Meter_charge(fxd_chrg)

    # Step 5: Calculate subtotal
    sb_total = subtotal(mtr_chrg)

    # Step 6: Calculate electricity duty
    final_bill = calculate_duty(sb_total)

    # Step 7: Display final bill
    print("\n========== ELECTRICITY BILL ==========")
    print(f"Customer Name       : {name}")
    print(f"Units Consumed      : {units}")
    print(f"Energy Charges      : ₹{calculated_energy:.2f}")
    print(f"Fixed Charges       : ₹50.00")
    print(f"Meter Charges       : ₹25.00")
    print(f"Subtotal            : ₹{sb_total:.2f}")
    print(f"Electricity Duty    : ₹{sb_total * 0.05:.2f}")
    print("--------------------------------------")
    print(f"Total Bill          : ₹{final_bill:.2f}")
    print("======================================")
    

# Main program execution
Electricity_Bill()
