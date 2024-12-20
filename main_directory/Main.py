
#from functions import FilePrinter
from Constituency_creation import Constituency
from Mp_creation import Mp
from Party_creation import Party
from hello import * # used to test importing all and wildcards
from Vote_functions import * 
import csv



# --- functions for Creating my objects --- 
constituency_objectlist = []    
def create_constituency_objects(row):
    constituency_object = Constituency(row)
    constituency_objectlist.append(constituency_object)

mp_objectlist = []
def create_mp_objects(row):
     mp_object = Mp(row)
     mp_objectlist.append(mp_object)

party_objectlist = []
def create_Party_objects(row):
    party_object = Party(row)
    party_objectlist.append(party_object)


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
    create_Party_objects(row)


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

#--- party functions --- 

def valid_votes_for_party(party_search):
    'returns the amount of valid votes a party gets'
    party_votes = 0
    party_search = party_search.lower()
    for object in party_objectlist:
        if object.get_Pparty().lower() == party_search:
            party_votes += object.get_Pvotes()
    return party_votes         

def invalid_votes_for_party(party_search):
    'returns the amount of invalid votes a party gets'
    party_votes = 0
    party_search = party_search.lower()
    for object in party_objectlist:
        if object.get_Pparty().lower() == party_search:
            party_votes += object.get_Pivotes()
    return party_votes            


def total_votes_for_party(party_search):
    'generates the amount of votes a party has recieved in total'
    valid = valid_votes_for_party(party_search)
    invalid = invalid_votes_for_party(party_search)
    total_party_votes = valid + invalid
    return total_party_votes

def total_amount_mp(party_search):
    amount_mp = 0 
    for object in party_objectlist:
        if object.get_Pparty().lower() == party_search:
            amount_mp += 1
    return amount_mp



# --- Welcome message ---
print("Hello and welcome to my CSV Processor Project.")

# --- Main code body ---
Running = True
while Running == True:
    print("\n \033[1;37;40m  Please pick an option:") #sets colour to white    from https://www.studytonight.com/python-howtos/how-to-print-colored-text-in-python 
    Choice = [" Candidate party information"," Candidate information"," Parliamentary seat name (constituency) information","Read from a text file","Total votes data","Exit"] #Choices for main menu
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
                
                
                choiceparty =["Display data for a Party"]
                choicepartynum = 1
                for choices in choiceparty :
                    print(choicepartynum,":\t\t",choices)
                    choicepartynum +=1
                
                ppick = int(input("Please choose:   "))

                try: # error handling
                     match ppick:
                         case 1:
                            party_search = input(""" Which party would you like information about: 
                                                Con, Lab, LD, RUK, Green, SNP, PC, DUP, SF, SDLP, UUP, APNI """)
                            
                            v_votes_party = valid_votes_for_party(party_search)
                            i_votes_party = invalid_votes_for_party(party_search)
                            t_votes_party = total_votes_for_party(party_search)
                            t_votes = total_votes()
                            party_percent_of_total_votes = round(t_votes_party/t_votes*100,2)
                            a_mp = total_amount_mp(party_search)
                            print("\033[1;31;40m Total votes for the",party_search,"party:  ",t_votes_party,"Valid votes: ",v_votes_party, "Invalid votes:  ",i_votes_party)
                            print("The total amount of votes cast overall was ",t_votes, "this means that the", party_search,"party, won",party_percent_of_total_votes,"%, of the total votes")
                            print("The",party_search," party had",a_mp,"members voted in. This means they won ",a_mp,"constituencies.")
                            
                            
                            
                            save_choice = input("\033[1;34;40m would you like to save this result? y/n      ")
                            try:
                                if save_choice.lower() == "y":
                                    name_choice = input("What would you like the file to be called? (Please add .txt to the end): ")
                                    f = open(name_choice,"a")
                                    f.write("Party name: ")  
                                    f.write(party_search)
                                    f.write("\n Total votes for the party:")
                                    f.write(str(t_votes_party))
                                    f.write("\n Valid votes for the party:")
                                    f.write(str(v_votes_party))
                                    f.write("\n invalid votes for the party:")
                                    f.write(str(i_votes_party))
                                    f.write("\n Total votes overall:")
                                    f.write(str(t_votes))
                                    f.write("\n Percentage that party won: ")
                                    f.write(str(party_percent_of_total_votes))
                                    f.write("%")
                                    f.write("\n Members voted in: ")
                                    f.write(str(a_mp))
                                    f.write("\n Constituencies won: ")
                                    f.write(str(a_mp))
                                    f.close()
                                    pass

                            except Exception as e:
                                print(f"unexpected error is  {e}")    

                except Exception as e:
                    print(f"unexpected error is  {e}")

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
                                    # https://python-forum.io/thread-4073.html used as inspiration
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
                             # changes colour to magenta
                            output = (
                            "Male MP's:  ", mmp, "\n"
                            " Female MP's:  ", fmp,"\n"
                            " Percent of male MP's:  ", mgp,"%","\n"
                            " Percent of female MP's:  ", fgp,"%" )        
                            print("\033[1;35;40m",output)
                            
                            
                                                        
                except  Exception as e:
                    print(f"unexpected error is  {e}")
            
            # --- constituency options --- 
            case 3:
                try:
                    print("What would you like to enquire about?")
                    choiceconstituency =["Display data for a constituency","Total registered voters in the seat (electorate)"]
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
                                        print("There are",object.get_Electorate(),"registered voters for this seat")

                            case 2:
                                constituency_choice = input("WHich constituency would you like to know the electorate for:  ")
                                constituency_choice = constituency_choice.lower()
                                for object in constituency_objectlist:
                                    if object.get_Conname().lower() == constituency_choice:
                                        print("\033[1;34;40m Total electorate for constituency ",object.get_Electorate())

                    except  Exception as e:
                        print(f"unexpected error is  {e}")
                       
                except  Exception as e:
                    print(f"unexpected error is  {e}")
                    pass
                pass

            # --- File reader --- 
            case 4:
                # https://www.w3schools.com/python/python_file_open.asp used to help remind me 
                file_ask = input("Have you created a file with this program already? y/n    ")
                if file_ask.lower() == "y":
                    file_name = input("What was the file called exactly:    ")
                    try:
                        f = open(file_name + ".txt","r")
                        print("\033[1;33;40m",f.read())
                    except FileNotFoundError:
                        print("There is no file with this name.")

            # --- total votes options--- 
            case 5:
                #uses functions to return values that are used to make a percentage

                to_vote = total_votes()
                va_vote =  valid_votes()
                in_vote = invalid_votes()
                # Purposely used capitals for readability

                percent = float(in_vote/to_vote)*100
               # percent = round(percent,2) 
                 # --- printing the results ---
                print("\033[1;32;40m The total amount of votes was",to_vote,"of these",va_vote,"were valid and",in_vote,"were invalid")
                print("This means that only",percent,"%""of the votes were invalid.")
                #--- options to save the inputs --- 
                save = input("\033[1;34;40m Would you like to save this to a file? Y/N")
                try:
                    if save.strip().lower() == "y":
                        name = input("What would you like the file to be called? (Please add .txt to the end):  ")
                        f = open(name,"a")
                        f.write("only ")
                        f.write(str(percent))
                        f.write(" %" " of the votes were invalid.")
                        f.close()
                    elif save.strip().lower() == "n":  
                        pass 
                except Exception as e:
                    print(f"unexpected error is  {e}")

            case 6:
                exit = input("Do you wish to exit the program? y/n ")
                if exit.lower() == "y":
                    print("Thank you for using this program, Goodbye.")
                    Running = False   
                else:
                    pass

    except Exception as e:
                print(f" \033[1;31;40m unexpected error is  {e}")        
    #except:        
       # print(" \033[1;31;40m Sorry that is not a correct choice")    # sets colour to red    
           
  

#print(functions.hello()) # testing importing functions from other files
# test to see if branches merge after commits
