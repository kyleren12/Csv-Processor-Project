class Mp:
    def __init__(self,name,region,country,ctype):
        self.__MName = name #2 underscores makes it private
        self.__Region = region
        self.__Country = country
        self.__Ctype = ctype
        self.description= {'Mp name':self.__MName,'Region name':self.__Region,'Constituency type':self.__Ctype,'Country' :self.__Country}