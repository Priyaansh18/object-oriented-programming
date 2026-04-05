class cricket:
    def __init__(self,playername,country):
        self.playername=playername
        self.country=country

    def display(self):
        print("playername",self.playername)
        print("country",self.country)

cric=cricket("Rohit sharma","India")
cric.display()