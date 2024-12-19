class party:
    def __init__(self,Prow):
        self.__Mfname = Prow["Member first name"]#2 underscores makes it private
        self.__Msname = Mprow["Member surname"]
        self.__Mparty = Mprow["First party"]
        self.__Mgender =Mprow["Member gender"]
        self.__Mvotes = int(Mprow.get("Valid votes", 0) or 0)
        self.__Mconname = Mprow["Constituency name"]
        self.__Mregion = Mprow["Region name"]
        self.__Mcountry = Mprow["Country name"]
        self.__Mfullname = Mprow ["Member first name"] + " " + Mprow["Member surname"]
        self.__Mpartyvotes = int(Mprow.get(Mprow["First party"], 0) or 0)
pass
