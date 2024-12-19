class Constituency:
    def __init__(self,row):
        #self.__Onsid = row["ONS ID"]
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
        self.__Electorate = row["Electorate"]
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

    # --- Getters ---
    '''used visual studio getter setters extension'''
    @property                               # Means i dont need to use brackets when calling methods
    def _Onsid(self):
        return self.__Onsid

   
    @property
    def _Onsrid(self):
        return self.__Onsrid

   

    @property
    def get_Conname(self):
        return self.__Conname

   
    @property
    def _Region(self):
        return self.__Region

   

    @property
    def _Country(self):
        return self.__Country

   
    @property
    def _Ctype(self):
        return self.__Ctype

  

    @property
    def _Fname(self):
        return self.__Fname

  

    @property
    def _Sname(self):
        return self.__Sname

    
    @property
    def _Mgender(self):
        return self.__Mgender

   

    @property
    def _Result(self):
        return self.__Result

    @_Result.setter
    def _Result(self, value):
        self.__Result = value

    @property
    def _Fparty(self):
        return self.__Fparty

   
    @property
    def _Sparty(self):
        return self.__Sparty

    

    @property
    def _Electorate(self):
        return self.__Electorate

   
    @property
    def _Vvotes(self):
        return self.__Vvotes

  
    @property
    def _Ivotes(self):
        return self.__Ivotes

    
    @property
    def _Maj(self):
        return self.__Maj

    

    @property
    def _Con(self):
        return self.__Con

    

    @property
    def _Lab(self):
        return self.__Lab

   
    @property
    def _Ld(self):
        return self.__Ld

    

    @property
    def _Ruk(self):
        return self.__Ruk

   

    @property
    def _Green(self):
        return self.__Green

   
    @property
    def _Snp(self):
        return self.__Snp

    
    @property
    def _Pc(self):
        return self.__Pc

    

    @property
    def _Dup(self):
        return self.__Dup

   

    @property
    def _Sf(self):
        return self.__Sf

    

    @property
    def _Sdlp(self):
        return self.__Sdlp

    
    @property
    def _Uup(self):
        return self.__Uup

   

    @property
    def _Apni(self):
        return self.__Apni

   
    @property
    def _Aoc(self):
        return self.__Aoc


    @property
    def _Owow(self):
        return self.__Owow

   
        











       # self.description= {'Constituency name':self.__Conname,'Region name':self.__Region,'Constituency type':self.__Ctype,'Country' :self.__Country} # -- Based on code seen in powerpoint 8
