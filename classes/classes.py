class Constituency:
    def __init__(self,name,region,country,ctype):
        self.cName = name
        self.cRegion = region
        self.cCountry = country
        self.cType = ctype
        self.description= {'Country name':self.cName,'Region name':self.cRegion,'Constituency type':self.cType}
    def __str__(self):
        return self.cName
    def GetDescription():
        return description
