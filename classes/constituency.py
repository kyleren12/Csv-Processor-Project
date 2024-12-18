class Constituency:
    def __init__(self,row):
        self.__Conname = row["Constituency name"] #2 underscores makes it private
        self.__Region = row["Region name"]
        self.__Country = country
        self.__Ctype = ctype
        self.description= {'Constituency name':self.__Conname,'Region name':self.__Region,'Constituency type':self.__Ctype,'Country' :self.__Country} # -- Based on code seen in powerpoint 8

# --- Functions for class ---        
    def get_name (self):    
        return self.__Conname 
    def get_region(self):
        return self.__Region
    def get_country(self):
        return self.__Country
    def get_constituency(self):
        return self.__Ctype
    def get_str(self):
        return self.__Conname, self.__Region, self.__Country,  self.__Ctype