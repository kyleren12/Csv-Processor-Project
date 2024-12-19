class Constituency:
    def __init__(self,row):
        try:
            #self.__Onsid = row["ONS ID"] - removed as it gave a method error
            self.__Onsrid = row["ONS region ID"]
            self.__Conname = row["Constituency name"] #2 underscores makes it private
            self.__Region = row["Region name"]
            self.__Country = row["Country name"]
            self.__Ctype = row["Constituency type"]
            self.__Fname = row["Member first name"]
            self.__Sname = row["Member surname"]
            self.__Mgender = row["Member gender"]
            self.__Result = row["Result"]
            self.__Fparty = row["First party"]
            self.__Sparty = row["Second party"]
            self.__Electorate = int(row.get("Electorate", 0) or 0)
            self.__Vvotes = int(row.get("Valid votes", 0) or 0)
            self.__Ivotes = int(row.get("Invalid votes", 0) or 0)
            self.__Maj = int(row.get("Majority", 0) or 0)
            self.__Con = int(row.get("Con", 0) or 0)
            self.__Lab = int(row.get("Lab", 0) or 0)
            self.__Ld = int(row.get("LD", 0) or 0)
            self.__Ruk = int(row.get("RUK", 0) or 0)
            self.__Green = int(row.get("Green", 0) or 0)
            self.__Snp = int(row.get("SNP", 0) or 0)
            self.__Pc = int(row.get("PC", 0) or 0)
            self.__Dup = int(row.get("DUP", 0) or 0)
            self.__Sf = int(row.get("SF", 0) or 0)
            self.__Sdlp = int(row.get("SDLP", 0) or 0)
            self.__Uup = int(row.get("UUP", 0) or 0)
            self.__Apni = int(row.get("APNI", 0) or 0)
            self.__Aoc = int(row.get("All other candidates", 0) or 0)
            self.__Owow = int(row.get("Of which other winner", 0) or 0)
        except:
            print(f"Error initializing Constituency: {e}")    # error handling 

        # --- Getters ---
    '''used visual studio getter setters extension'''
                                  # Means i dont need to use brackets when calling methods
    def _Onsid(self):
        return self.__Onsid

   
    
    def get_Onsrid(self):
        return self.__Onsrid

   
    def get_Conname(self):
        return self.__Conname

   
    def get_Region(self):
        return self.__Region

   
    def get_Country(self):
        return self.__Country


    def get_Ctype(self):
        return self.__Ctype

  

    def get_Fname(self):
        return self.__Fname

  

    def get_Sname(self):
        return self.__Sname


    def get_Mgender(self):
        return self.__Mgender

   

    def get_Result(self):
        return self.__Result

   
    def get_Fparty(self):
        return self.__Fparty

   
    def get_Sparty(self):
        return self.__Sparty


    def get_Electorate(self) -> int:
        return self.__Electorate

   
    def get_Vvotes(self):
        return self.__Vvotes

  
    def get_Ivotes(self):
        return self.__Ivotes

    
    def get_Maj(self):
        return self.__Maj

    

    def get_Con(self):
        return self.__Con

    

    def get_Lab(self):
        return self.__Lab

   

    def get_Ld(self):
        return self.__Ld

    

    
    def get_Ruk(self):
        return self.__Ruk

   

    
    def get_Green(self):
        return self.__Green

   
    
    def get_Snp(self):
        return self.__Snp

    

    def get_Pc(self):
        return self.__Pc

    

    
    def get_Dup(self):
        return self.__Dup

   

    
    def get_Sf(self):
        return self.__Sf

    

    
    def get_Sdlp(self):
        return self.__Sdlp

    
    
    def get_Uup(self):
        return self.__Uup

   


    def get_Apni(self):
        return self.__Apni

   
    
    def get_Aoc(self):
        return self.__Aoc



    def get_Owow(self):
        return self.__Owow

   
        









       # self.description= {'Constituency name':self.__Conname,'Region name':self.__Region,'Constituency type':self.__Ctype,'Country' :self.__Country} # -- Based on code seen in powerpoint 8
