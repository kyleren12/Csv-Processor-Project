class Mp:
    def __init__(self,Mprow):
        self.__Mfname = Mprow["Member first name"]#2 underscores makes it private
        self.__Msname = Mprow["Member surname"]
        self.__Mparty = Mprow["First party"]
        self.__Mgender =Mprow["Member gender"]
        self.__Mvotes = int(Mprow.get("Valid votes", 0) or 0)
        self.__Mconname = Mprow["Constituency name"]
        self.__Mregion = Mprow["Region name"]
        self.__Mcountry = Mprow["Country name"]
        self.__Mfullname = Mprow ["Member first name"] + " " + Mprow["Member surname"]
        self.__Mpartyvotes = int(Mprow.get(Mprow["First party"], 0) or 0)


       

   


    
    #--- getters ---
    # used visual studio getters and setters extension
    def get_Mfullname(self):
        return self.__Mfullname


        
    def get_Mfname(self):
        return self.__Mfname

    

        
    def get_Msname(self):
        return self.__Msname

        
        
    def get_Mparty(self):
        return self.__Mparty

    

        
    def get_Mgender(self):
        return self.__Mgender

        


    def get_Mvotes(self):
        return self.__Mvotes
    
    def get_Mpartyvotes(self):
        return self.__Mpartyvotes

        
    def get_Mconname(self):
        return self.__Mconname

    

        
    def get_Mregion(self):
        return self.__Mregion


        
    def get_Mcountry(self):
        return self.__Mcountry
