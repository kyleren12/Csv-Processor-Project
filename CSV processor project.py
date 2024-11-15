from functions import functions
from classes import classes
import csv

# --- opening the CSV file ---
try:
    with open('Data.csv', newline='') as csvfile:      # From lecture week8 ppt Added with to the beggining as it would not open otherwise 
        reader = csv.DictReader(csvfile)
        for row in reader:       
            print(row)
except FileNotFoundError:     
    print("No file found")
else:
    print("Invalid file")

print("Hello and welcome to my CSV Processor Project.")

Choice = ["constituents","Party","MP"]
Choicenum = 0
for choices in Choice :
    print(Choicenum,":\t\t",choices)
    Choicenum +=1
print(len(Choice))
pick =int(input("Please pick a choice from the list above:\t"))
try:
    if pick >=1 or pick <= len(Choice):
        print("good choice")
except:        
    print("sorry that is not a correct choice")

#print(functions.hello()) # testing importing functions from other files