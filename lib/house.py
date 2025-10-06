class House():

    def __init__(self, number, colour):
        self.floor = 2
        self.number = number 
        self.colour = colour

    def get_details(self):
        return f'House number {self.number} has {self.floor} floors and a {self.colour} door'
    
    def repaint(self, newcol):
        if newcol == self.colour:
            raise Exception('cannot repaint same colour')
        else:
            self.colour = newcol
