class Mp:
    def __init__(self,name,party,gender,votes):
        self.__MName = name #2 underscores makes it private
        self.__MParty = party
        self.__MGender = gender
        self.__MVotes = votes
        self.description= {'Mp name':self.__MName,'Mp party':self.__MParty,'Mp gender':self.__MGender,'Mp votes' :self.__MVotes}