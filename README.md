# CSV-Processor-Project

A project to show the data from the 2024 election by reading the data.csv file.
The data.csv file has the data for constituencies on rows and this program reads them and gives an output

# Use cases 
<h1>Choose Option: The main menu provides multiple options for the user to select from:</h1>

<li> Party Information: Allows retrieving data related to political parties. </li>

<li>Candidate Information: Provides information about MPs, including gender statistics.</li>

<li>Constituency Information: Displays information about constituencies, such as total votes and current MPs.</li>

<li>Read from Text File: Enables users to read saved results from a text file.</li>

<li>Total Votes Data: Shows overall vote statistics (valid and invalid votes).</li>

<li>Exit: Exits the program. </li>
<h2> Requirements  </h2> 
<li>Python </li>
<li> Data.csv must be in the main directory of the program.</li>
<li>If not using visual studio code: the scripts are split into multiple files so they may have to be moved together to run properly if you are using something like IDLE </li>
    
<h3> Test table</h3>
<li>See attached document called test table.</li>

<h4> Code </h4>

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





 





<ul>
  <li>WHat point do you want to make?</li>
</ul>
