class Constituency:
    def __init__(self,name,region,country,constituency):
        self.__Name = name #2 underscores makes it private
        self.__Region = region
        self.__Country = country
        self.__Constituency = constituency
        
    def __str__(self):         # change to have 1 which has all called __str__ and specifically name all else
        return self.__Name
    def __str__(self):
        return self.__Region
    def __str__(self):
        return self.__Country
    def __str__(self):
        return self.__Constituency