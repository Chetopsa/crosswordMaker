
class WordList:
    def __init__(self, source="/Users/co086398/Documents/crosswordMaker/search_py/dataset/wordlist.txt"):
        self.words = []
        self.source = source

    def consume(self):
        with open(self.source, 'r') as f:
            for line in f:
                word = line.strip()
                if word[0] != "#":
                    self.words.append(word)
    
                


