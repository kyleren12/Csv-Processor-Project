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
            self.__Electorate = int(row.get("Electorate", 0)) 
            self.__Vvotes = row["Valid votes"]
            self.__Ivotes = row["Invalid votes"]
            self.__Maj = row["Majority"]
            self.__Con = row["Con"]
            self.__Lab = row["Lab"]
            self.__Ld = row["LD"]
            self.__Ruk = row["RUK"]
            self.__Green = row["Green"]
            self.__Snp = row["SNP"]
            self.__Pc = row["PC"]
            self.__Dup = row["DUP"]
            self.__Sf = row["SF"]
            self.__Sdlp = row["SDLP"]
            self.__Uup = row["UUP"]
            self.__Apni = row["APNI"]
            self.__Aoc = row["All other candidates"]
            self.__Owow = row["Of which other winner"]
        except:
            print(f"Error initializing Constituency: {e}")    # error handling 

        # --- Getters ---
    '''used visual studio getter setters extension'''
                                  # Means i dont need to use brackets when calling methods
    def _Onsid(self):
        return self.__Onsid

   
    
    def _Onsrid(self):
        return self.__Onsrid

   
    def get_Conname(self):
        return self.__Conname

   
    def _Region(self):
        return self.__Region

   
    def _Country(self):
        return self.__Country


    def _Ctype(self):
        return self.__Ctype

  

    def _Fname(self):
        return self.__Fname

  

    def _Sname(self):
        return self.__Sname


    def _Mgender(self):
        return self.__Mgender

   

    def _Result(self):
        return self.__Result

   
    def _Fparty(self):
        return self.__Fparty

   
    def _Sparty(self):
        return self.__Sparty


    def get_Electorate(self) -> int:
        return self.__Electorate

   
    def _Vvotes(self):
        return self.__Vvotes

  
    def _Ivotes(self):
        return self.__Ivotes

    
    def _Maj(self):
        return self.__Maj

    

    def _Con(self):
        return self.__Con

    

    def _Lab(self):
        return self.__Lab

   

    def _Ld(self):
        return self.__Ld

    

    
    def _Ruk(self):
        return self.__Ruk

   

    
    def _Green(self):
        return self.__Green

   
    
    def _Snp(self):
        return self.__Snp

    

    def _Pc(self):
        return self.__Pc

    

    
    def _Dup(self):
        return self.__Dup

   

    
    def _Sf(self):
        return self.__Sf

    

    
    def _Sdlp(self):
        return self.__Sdlp

    
    
    def _Uup(self):
        return self.__Uup

   


    def _Apni(self):
        return self.__Apni

   
    
    def _Aoc(self):
        return self.__Aoc



    def _Owow(self):
        return self.__Owow

   
        









       # self.description= {'Constituency name':self.__Conname,'Region name':self.__Region,'Constituency type':self.__Ctype,'Country' :self.__Country} # -- Based on code seen in powerpoint 8
