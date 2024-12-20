class Party:
    def __init__(self,Prow):
        self.__Pfname = Prow["Member first name"]#2 underscores makes it private
        self.__Psname = Prow["Member surname"]
        self.__Pparty = Prow["First party"]
        self.__Pgender =Prow["Member gender"]
        self.__Pvotes = int(Prow.get("Valid votes", 0) or 0)
        self.__Pivotes = int(Prow.get("Invalid votes", 0) or 0)
        self.__Pconname = Prow["Constituency name"]
        self.__Pregion = Prow["Region name"]
        self.__Pcountry = Prow["Country name"]
        self.__Pfullname = Prow ["Member first name"] + " " + Prow["Member surname"] # gives the full name 
        self.__Ppartyvotes = int(Prow.get(Prow["First party"], 0) or 0)


    
    

    def get_Pivotes(self):
        return self.__Pivotes


    def get_Pfname(self):
        return self.__Pfname

    

    def get_Psname(self):
        return self.__Psname

   

    def get_Pparty(self):
        return self.__Pparty



    def get_Pgender(self):
        return self.__Pgender

    

    def get_Pvotes(self):
        return self.__Pvotes

    
 
    def get_Pconname(self):
        return self.__Pconname

    

  
    def get_Pregion(self):
        return self.__Pregion




    def get_Pcountry(self):
        return self.__Pcountry

    

  
    def get_Pfullname(self):
        return self.__Pfullname

   

    def get_Ppartyvotes(self):
        return self.__Ppartyvotes

    
