
#from functions import FilePrinter
from Constituency_creation import Constituency
from Mp_creation import Mp
from hello import *
from Vote_functions import * 
import csv



# --- Creating my objects --- 
constituency_objectlist = []    # move to sepereate file 
def create_constituency_objects(row):
    constituency_object = Constituency(row)
    constituency_objectlist.append(constituency_object)


def create_Mp_objects(row):
    pass
def create_Party_objects():
    pass


# --- list of all csv file data ---
data = []

tnum = 0   # temporary number

# --- opening the CSV file ---
try:
    with open('Data.csv', encoding="utf-8" ) as csvfile:     
        reader = csv.DictReader(csvfile)
        for raw in reader:                # used raw instead of row
            if tnum > 0:
                data.append(raw)
            tnum += 1    
  #  print(data) - testing the data

except FileNotFoundError:
    print("No file found")
except Exception as e:
    print(f"unexpected error is  {e}")

# --- Creating objects --- 
for row in data: 
    create_constituency_objects(row)
    create_Mp_objects(row)
    # add constituency to party
'''#for object in constituency_objectlist:
   # print(object.get_Conname())
  #  --- Testing the creation of my objects---
'''

# --- Functions ---
 
def Total_votes():

    '''adds together all valid and invalid votes to give total votes '''
    Tvotes = 0
    for object in constituency_objectlist:
        Tvotes += object.get_Vvotes()
        Tvotes += object.get_Ivotes()
    return Tvotes

Tvotes = Total_votes()
print(Tvotes)


'''
# --- Welcome message ---
print("Hello and welcome to my CSV Processor Project.")

# --- Main code body ---
Running = True
while Running == True:
    print(" \033[1;37;40m  Please pick an option:") #sets colour to white 
    Choice = ["Search by candidate party","Search by candidate Name","Search by parliamentary seat name (constituency)","Search by region name","Total votes data"] #Choices for main menu
    Choicenum = 1
    for choices in Choice :
        print(Choicenum,":\t\t",choices)
        Choicenum +=1
  #  print(len(Choice)) -- testing for printing choices 

  # --- menu picker ---
    try:
        pick =int(input("Please pick a choice from the list above:\t"))   #input

        match pick:
            # --- party options ---
            case 1:
                Choiceparty =[""]
                Choicepartynum = 1
                for choices in Choiceparty :
                    print(Choicepartynum,":\t\t",choices)
                    Choicepartynum +=1

                pass

            # --- candidate name options---
            case 2:
                pass
            
            # --- constituency options --- 
            case 3:


                pass
            case 4:
                pass
            

            # --- total votes options--- 
            case 5:

                pass
    except:        
        print(" \033[1;31;40m Sorry that is not a correct choice")    # sets colour to red    
           
  

#print(functions.hello()) # testing importing functions from other files
# test to see if branches merge after commits
'''