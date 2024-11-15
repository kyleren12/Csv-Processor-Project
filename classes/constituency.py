class Constituency:
    def __init__(self,name,region,country,constituency):
        self.Name = name
        self.Region = region
        self.Country = country
        self.Constituency = constituency
        
    def __str__(self):
        return self.Name
    def __str__(self):
        return self.Region
    def __str__(self):
        return self.Country
    def __str__(self):
        return self.Constituency