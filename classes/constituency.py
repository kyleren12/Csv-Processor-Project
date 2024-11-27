class Constituency:
    def __init__(self,name,region,country,ctype):
        self.__Name = name #2 underscores makes it private
        self.__Region = region
        self.__Country = country
        self.__Ctype = ctype
        self.description= {'Constituency name':self.__Name,'Region name':self.__Region,'Constituency type':self.__Ctype,'Country' :self.__Country}

        
    def __name__(self):         # change to have 1 which has all called __str__ and specifically name all else
        return self.__Name
    def __region__(self):
        return self.__Region
    def __country__(self):
        return self.__Country
    def __constituency__(self):
        return self.__Ctype
    def __str__(self):
        return self.__Name, self.__Region, self.__Country,  self.__Ctype