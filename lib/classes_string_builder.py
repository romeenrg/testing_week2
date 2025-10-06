
class StringBuilder:
    def __init__(self):
        self.word = ""

    def add(self, word):
        
        self.word += str(word)

    def size(self):
        return len(self.word)

    def output(self):
        return self.word
