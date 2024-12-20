# CSV-Processor-Project

A project to show the data from the 2024 election by reading the data.csv file.
The data.csv file has the data for constituencies on rows and this program reads them and gives an output

# Use cases 
<h1>Choose Option: The main menu provides multiple options for the user to select from:</h1>

<li> Party Information: Allows retrieving data related to political parties, also allows user to save the retrieved data to a .txt file. </li>

<li>Candidate Information: Provides information about MPs, including gender statistics.</li>

<li>Constituency Information: Displays information about constituencies, such as total votes and current MPs.Also gives the electorate for a given Constituency</li>

<li>Read from Text File: Enables users to read saved results from a text file created using the program.</li>

<li>Total Votes Data: Shows overall vote statistics (Total,valid and invalid votes).This data can also be save to a .txt file</li>

<li>Exit: Exits the program. </li>
<h1> Requirements  </h1> 
<li>Python </li>
<li> Data.csv must be in the main directory of the program.</li>
<li>If not using visual studio code: the scripts are split into multiple files so they may have to be moved together to run properly if you are using something like IDLE </li>
    
<h1> Test table</h1>
<li>See attached document called test table.</li>

<h1> Code </h1>


![CSV Processor Project](https://olympus.ntu.ac.uk/N1313484/CSV-Processor-Project/assets/2494/66f5ee42-6c1a-4f24-a001-d8fc6f7f49c3)

<li>This project relied heavily on the use of classes such as this one my constituency class.
It takes several paramaters from the CSV data on initialisation to create the constituency objects </li>
<li> I used two underscores at the start to show my values are private</li>

![User Interface Example](https://olympus.ntu.ac.uk/N1313484/CSV-Processor-Project/assets/2494/46ecbf1b-7d43-4cbf-b747-fba76517bcef)


<li>It uses getter and functions to return values whilst still keeping the data encapsulated. </li>
<li>To make some of the setters i used the visual studio codes getters and setters extension. However this used  @property for the getters and i did not fully understand how to use it so I rewrote them to not use it. If i were to do this project again in the future I would learn how to use these. </li>

![Image Description](https://olympus.ntu.ac.uk/N1313484/CSV-Processor-Project/assets/2494/68b8457a-1cba-44bb-9ce3-b833858e5531)


<li>To get the information from the csv I used the dict reader module, I iterated through and appended the information to a list so it can be accessed by the program</li>
<li>I used try excepts to prevent the program from breaking</li>

![Screenshot of Code](https://olympus.ntu.ac.uk/N1313484/CSV-Processor-Project/assets/2494/63adb270-0b7d-4574-8b48-678839792125)

<li>Here are the functions where I used Lists and iteration to create the objects and store them on lists. </li>
<li>This is efficient as it is done at the beggining of the program only but can be used at any point</li>
<li> To improve my program I could have used a class that handles the class creation. This would neaten up the code and make it more efficient. </li>

![image](https://olympus.ntu.ac.uk/N1313484/CSV-Processor-Project/assets/2494/b8b19272-7978-42a6-a08a-4147784483c2)

<li> Here are some of the functions i used in my code. I used the objects and their associated methods to retrieve the csv data and use it.</li>

![image](https://olympus.ntu.ac.uk/N1313484/CSV-Processor-Project/assets/2494/48aaf097-14bf-4a05-90aa-6a40acc25814)

<li>My main code loop is running on a while loop so the menu is brought up until the user exits deliberately.</li>
<li>You can also see that i change the colour of the text outputed, i got the idea from  https://www.studytonight.com/python-howtos/how-to-print-colored-text-in-python. It allows different information to stand out more </li>

![image](https://olympus.ntu.ac.uk/N1313484/CSV-Processor-Project/assets/2494/b7a6cdb2-a0fb-487b-aa28-982a7d503b6c)

<li>For most of my menu selection I used a match case. this worked well and allowed me to create dynamic menues, it also allows me to easily add more options. However in future i would create a better menu system.</li>

![image](https://olympus.ntu.ac.uk/N1313484/CSV-Processor-Project/assets/2494/c55c1719-5cb2-40f3-abd3-12f22b620ec0)

<li>Here i learned a better way to create if statments with multiple criteria. From: https://python-forum.io/thread-4073.html</li>

![image](https://olympus.ntu.ac.uk/N1313484/CSV-Processor-Project/assets/2494/1bdbd76e-6e16-42b4-ab71-f0fa40ba13f2)

<li>Here is one of the instances of me writing to a file. I give the user the option to save the data from their last query and name the file so its easier for them to refer back to later.</li>


![image](https://olympus.ntu.ac.uk/N1313484/CSV-Processor-Project/assets/2494/5b226de7-efe4-492f-ae93-2095683f7479)

<li>Here is my file reader. One of the extra addittions i made is a way to read the files you saved data to whilst using my program. Used:  https://www.w3schools.com/python/python_file_open.asp to help</li>



<h2>More improvements</h2>
<li>Other than what i have already discussed abover there are more improvements I would have like to make to the code</li>
<li>Neatening up the code. I would do this by creating seperate files for the functions( I did try to do this however i could not get it to work), learning to better structure my code and learn more conventions for variable names(in the begginig i used some names that go against established conventions)</li>
<li>Visual interface: If I was a more experianced programmer i would have liked to add a visual interface to make it more asthetic and also potentially show visual representations of the data. </li>
<li>More functionality: I believe my classes are quite well done and because of this I could think of many more things to add to the program such as more data comparisons between the different parties or if i had a visual interface adding graphics.</li>
<li>File handler: originally i was told to create a file handler however I was not able to implement it. It would have helped a lot though so in future I may add one.</li>

# Class Diagram and README for Constituency, Mp, and Party Classes

## Class Diagram

```mermaid
classDiagram
    class Constituency {
        +__Onsid : int
        +__Onsrid : int
        +__Conname : string
        +__Region : string
        +__Country : string
        +__Ctype : string
        +__Fname : string
        +__Sname : string
        +__Mgender : string
        +__Result : string
        +__Fparty : string
        +__Sparty : string
        +__Electorate : int
        +__Vvotes : int
        +__Ivotes : int
        +__Maj : int
        +__Con : int
        +__Lab : int
        +__Ld : int
        +__Ruk : int
        +__Green : int
        +__Snp : int
        +__Pc : int
        +__Dup : int
        +__Sf : int
        +__Sdlp : int
        +__Uup : int
        +__Apni : int
        +__Aoc : int
        +__Owow : int
        +__Onsrid()
        +get_Onsrid() : int
        +get_Conname() : string
        +get_Region() : string
        +get_Country() : string
        +get_Ctype() : string
        +get_Fname() : string
        +get_Sname() : string
        +get_Mgender() : string
        +get_Result() : string
        +get_Fparty() : string
        +get_Sparty() : string
        +get_Electorate() : int
        +get_Vvotes() : int
        +get_Ivotes() : int
        +get_Maj() : int
        +get_Con() : int
        +get_Lab() : int
        +get_Ld() : int
        +get_Ruk() : int
        +get_Green() : int
        +get_Snp() : int
        +get_Pc() : int
        +get_Dup() : int
        +get_Sf() : int
        +get_Sdlp() : int
        +get_Uup() : int
        +get_Apni() : int
        +get_Aoc() : int
        +get_Owow() : int
    }

    class Mp {
        +__Mfname : string
        +__Msname : string
        +__Mparty : string
        +__Mgender : string
        +__Mvotes : int
        +__Mconname : string
        +__Mregion : string
        +__Mcountry : string
        +__Mfullname : string
        +__Mpartyvotes : int
        +get_Mfullname() : string
        +get_Mfname() : string
        +get_Msname() : string
        +get_Mparty() : string
        +get_Mgender() : string
        +get_Mvotes() : int
        +get_Mpartyvotes() : int
        +get_Mconname() : string
        +get_Mregion() : string
        +get_Mcountry() : string
    }

    class Party {
        +__Pfname : string
        +__Psname : string
        +__Pparty : string
        +__Pgender : string
        +__Pvotes : int
        +__Pivotes : int
        +__Pconname : string
        +__Pregion : string
        +__Pcountry : string
        +__Pfullname : string
        +__Ppartyvotes : int
        +get_Pivotes() : int
        +get_Pfname() : string
        +get_Psname() : string
        +get_Pparty() : string
        +get_Pgender() : string
        +get_Pvotes() : int
        +get_Pconname() : string
        +get_Pregion() : string
        +get_Pcountry() : string
        +get_Pfullname() : string
        +get_Ppartyvotes() : int
    }
```





 





