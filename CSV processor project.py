from functions import functions
from functions import FilePrinter
from classes import Constituency
from classes import Mp
from classes import Party
import csv

# --- opening the CSV file ---
try:
    with open('Data.csv', encoding="utf-8" ) as csvfile:     
        reader = csv.DictReader(csvfile)
        '''for row in reader:
            print(row)'''
except FileNotFoundError:
    print("No file found")
except Exception as e:
    print(f"unexpected error is  {e}")





# --- Welcome message ---
print("Hello and welcome to my CSV Processor Project.")

# --- Main code body ---
Running = True
while Running == True:

    Choice = ["Search by candidate party","Search by candidate Name","Search by parliamentary seat name (constituency)","Search by region name"] #Choices for main menu
    Choicenum = 1
    for choices in Choice :
        print(Choicenum,":\t\t",choices)
        Choicenum +=1
  #  print(len(Choice)) -- testing for printing choices 
    try:
        pick =int(input("Please pick a choice from the list above:\t"))      # change to cases

        match pick:
            case 1:
                pass
    except:        
        print("sorry that is not a correct choice")        
           
  

#print(functions.hello()) # testing importing functions from other files
# test to see if branches merge after commits
