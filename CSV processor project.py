from functions import functions
from functions import FilePrinter
from classes import Constituency
from classes import Mp
from classes import Party
import csv
constituency_objectlist = []    # move to sepereate file 
def create_constituency_objects(row):
    constituency_object = Constituency(row)
    constituency_objectlist.append(constituency_object)

def create_Mp_objects(row):
    pass
def create_Party_objects():
    pass

data = []

tnum = 0   # temporary number

# --- opening the CSV file ---
try:
    with open('Data.csv', encoding="utf-8" ) as csvfile:     
        reader = csv.DictReader(csvfile)
        for row in reader:
            if tnum > 0:
                data.append(row)
            tnum += 1    
  #  print(data) - testing the data

except FileNotFoundError:
    print("No file found")
except Exception as e:
    print(f"unexpected error is  {e}")

for row in data: 
    create_constituency_objects(row)
    create_Mp_objects(row)
    # add constituency to party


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

  # --- menu picker ---
    try:
        pick =int(input("Please pick a choice from the list above:\t"))   #input

        match pick:
            case 1:
                Choiceparty =[""]
                Choicepartynum = 1
                for choices in Choiceparty :
                    print(Choicepartynum,":\t\t",choices)
                    Choicepartynum +=1

                pass


            case 2:
                pass

            case 3:
                pass
    except:        
        print("sorry that is not a correct choice")        
           
  

#print(functions.hello()) # testing importing functions from other files
# test to see if branches merge after commits
