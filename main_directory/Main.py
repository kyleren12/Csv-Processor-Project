
#from functions import FilePrinter
from Constituency_creation import Constituency
from Mp_creation import Mp
from hello import *
from Vote_functions import * 
import csv



# --- Creating my objects --- 
constituency_objectlist = []    
def create_constituency_objects(row):
    constituency_object = Constituency(row)
    constituency_objectlist.append(constituency_object)

mp_objectlist = []
def create_mp_objects(row):
     mp_object = Mp(row)
     mp_objectlist.append(mp_object)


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
    create_mp_objects(row)



# --- tests ---
#for object in mp_objectlist:
   # print(object.get_Mfullname())    
    # add constituency to party
#for object in constituency_objectlist:
   # print(object.get_Conname())
  #  --- Testing the creation of my objects---



# --- Functions ---
 
def total_votes():

    '''adds together all valid and invalid votes to give total votes '''
    Tvotes = 0
    for object in constituency_objectlist:
        Tvotes += object.get_Vvotes()
        Tvotes += object.get_Ivotes()
    return Tvotes

#Tvotes = Total_votes()
#print(Tvotes)  --- testing 

def valid_votes():

    '''adds all valid votes together'''
    Vvotes = 0
    for object in constituency_objectlist:
        Vvotes += object.get_Vvotes()
    return Vvotes

def invalid_votes():

    '''adds all invalid votes together'''
    Ivotes = 0
    for object in constituency_objectlist:
        Ivotes += object.get_Ivotes()
    return Ivotes

def female_mp():
    '''adds all female MPs'''
    females = 0
    for object in mp_objectlist:
        if object.get_Mgender().lower() == "female":
            females += 1
    return females

def male_mp():
    '''adds all male MPs'''
    males = 0
    for object in mp_objectlist:
        if object.get_Mgender().lower() == "male":
            males += 1
    return males

def female_gender_percent():
    '''percentage of mps who are female '''
    fmale = female_mp()
    male = male_mp()
    total =fmale + male
    f_gender_percent = round(fmale/total*100,2)
    return f_gender_percent


def male_gender_percent():
    '''percentage of mps who are male '''
    fmale = female_mp()
    male = male_mp()
    total = fmale + male
    m_gender_percent = round(male/total*100,2)
    return m_gender_percent




# --- Welcome message ---
print("Hello and welcome to my CSV Processor Project.")

# --- Main code body ---
Running = True
while Running == True:
    print(" \033[1;37;40m  Please pick an option:") #sets colour to white    from https://www.studytonight.com/python-howtos/how-to-print-colored-text-in-python 
    Choice = [" Candidate party information"," Candidate information"," Parliamentary seat name (constituency) information","Search by region name","Total votes data","Read from a text file","Exit"] #Choices for main menu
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
                print("What would you like to enquire about?")
                choiceconstituency =["Display data for a MP","Display Mp gender statistics"]
                choiceconnum = 1
                for choices in choiceconstituency :
                    print(choiceconnum,":\t\t",choices)
                    choiceconnum +=1
                try:
                    cpick = int(input("Please choose: "))
                    match cpick:
                            
                        case 1:
                            conchoice = input("What MP would you like to display the data for? ").strip().lower()
                            try:
                                for object in mp_objectlist: 
                                    # Check if the full name, first name, or surname matches
                                    if (
                                        object.get_Mfullname().lower() == conchoice or
                                        object.get_Mfname().lower() == conchoice or
                                        object.get_Msname().lower() == conchoice
                                    ):
                                        # print out the 
                                        print("MP Full Name:", object.get_Mfullname())
                                        print("Party:", object.get_Mparty())
                                        print("Votes Received:", object.get_Mvotes())
                                        print("Constituency:", object.get_Mconname())
                                        print("Region:", object.get_Mregion())
                                        print("Country:", object.get_Mcountry())
                                    

                            except:  # If no MP matches the input
                                print("No matching MP found. Please try again.")
                        

                        # --- Gender statistics ---
                        case 2:
                            fmp = female_mp()
                            mmp = male_mp()
                            fgp =female_gender_percent()
                            mgp =male_gender_percent()
                            output = (
                            "\Male MP's:  ", mmp, "\n" # changes colour to magenta
                            " Female MP's:  ", fmp,"\n"
                            " Percent of male MP's:  ", mgp,"%","\n"
                            " Percent of female MP's:  ", fgp,"%" )        
                            print("\033[1;35;40m",output)
                            
                            save = input("\033[1;34;40m Would you like to save this to a file? Y/N: ")
                            try:
                                if save.strip().lower() == "y":
                                    name = input("What would you like the file to be called? (Please add .txt to the end): ")
                                    with open(name, "a", encoding="utf-8") as f:
                                        f.write(output)  # Writing the output to the file
                                    print(f"Data successfully saved to {name}.")
                                elif save.strip().lower() == "n":
                                    print("Data not saved.")
                            except Exception as e:
                                print(f"Unexpected error: {e}")
                                                        

                          




                except  Exception as e:
                    print(f"unexpected error is  {e}")
            
            # --- constituency options --- 
            case 3:
                try:
                    print("What would you like to enquire about?")
                    choiceconstituency =["Display data for a constituency",]
                    choiceconnum = 1
                    for choices in choiceconstituency :
                        print(choiceconnum,":\t\t",choices)
                        choiceconnum +=1
                    try:
                        cpick = int(input("Please choose: "))
                        match cpick:
                            # --- General constituency data ---
                            case 1:
                                # tested with ashfield
                                conchoice = input("what constituency would you like to display the data for")
                                conchoice = conchoice.lower()
                                for object in constituency_objectlist:
                                    
                                    if object.get_Conname().lower() == conchoice:
                                        Tcon = object.get_Vvotes() + object.get_Ivotes()
                                        print("\033[1;36;40m For the constituency", object.get_Conname(), "\n", Tcon, "people cast a vote. Of which", object.get_Vvotes(),"were valid and", object.get_Ivotes(), "were invalid")
                                        print("The current MP is", object.get_Fname(),object.get_Sname(),"They belong to the",object.get_Fparty(),"party.")
                                        print("It is located in the region",object.get_Region(), "which is in the country", object.get_Country())

                    except  Exception as e:
                        print(f"unexpected error is  {e}")
                       
                except  Exception as e:
                    print(f"unexpected error is  {e}")
                    pass
                pass


            case 4:
                pass
            

            # --- total votes options--- 
            case 5:
                #uses functions to return values that are used to make a percentage

                T = total_votes()
                V =  valid_votes()
                I = invalid_votes()
                # Purposely used capitals for readability

                percent = float(I/T)*100
               # percent = round(percent,2) 
                 # --- printing the results ---
                print("\033[1;32;40m The total amount of votes was",T,"of these",V,"were valid and",I,"were invalid")
                print("This means that only",percent,"%""of the votes were invalid.")
                #--- options to save the inputs --- 
                save = input("\033[1;34;40m Would you like to save this to a file? Y/N")
                try:
                    if save.strip().lower() == "y":
                        name = input("What would you like the file to be called? (Please add .txt to the end):  ")
                        f = open(name,"a")
                        f.write("only ")
                        f.write(str(percent))
                        f.write("%""of the votes were invalid.")
                        f.close()
                    elif save.strip().lower() == "n":  
                        pass 
                except Exception as e:
                    print(f"unexpected error is  {e}")

                pass



    except Exception as e:
                print(f" \033[1;31;40m unexpected error is  {e}")        
    #except:        
       # print(" \033[1;31;40m Sorry that is not a correct choice")    # sets colour to red    
           
  

#print(functions.hello()) # testing importing functions from other files
# test to see if branches merge after commits
