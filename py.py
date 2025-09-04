import csv
import os

FILENAME= "expenses.csv"

#Function to initialize file if it doesn't exist
def init_file():
    if not os.path.existsF(FILENAME):
        with open(FILENAME, "w", newline="") as file:
         Writer = csv.writer (file)
         Writer.writerow(["Description", "Amount"])  #header row
            
#Function to add an expense
def add_expense(description, amount):
    with open(FILENAME, "a", newline="") as file:
        writer=csv.writer(file)
        writer.writerow([description, amount])
    print("Expense added successfully!")

#Function to view all expenses
def view_expenses():
    with open(FILENAME, "r") as file:
        reader = csv.reader(file)
        next(reader)  #skip header
        print("\n---All Expenses---")
        for row in reader :
            print(f"{row[0]} :${row[1]}")
#Function to calculate total expenses
def total_expenses():
    total =0
    with open(FILENAME, "r") as file:
        reader = csv,reader(file)
        next(reader)   #skip header
        for row in reader :
            total += float (row[1])
        print(f"\nTotal Expenses :  ${total}")

#Main program
def main():
    while True:
        print("\n---Expense Tracker---")
        print("1) Add Expense ")
        print("2) View Expense ")
        print("3) Total Expense ")
        print("4) Exit ")

        choice = input("Choose an option:")

        if choice=="1":
            desc = input("Enter description:")
            amt = input ("Enter amount:")
            add_expense(desc, amt)
        elif choice=="2":
            view_expenses()
        elif choice=="3":
            total_expenses()
        elif choice=="4":
            print("Exiting Program...")
            break
        else:
             print("Invalid choice, tey again!")
             
if__name__=="__main__": # type: ignore
main()
   
            





    