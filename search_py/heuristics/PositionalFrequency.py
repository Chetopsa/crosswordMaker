



class PositionalFrequency:
    '''
    Takes in word corpus and keeps track of how frequently each letter occurs
    '''
    def __init__(self):
        self.positions = {}
        self.longest_word = None

    def populate(self, words):
        '''
        Given a list of words calculate for each position how frequently a letter appears
        '''
        for word in words:
            for i, char in enumerate(word):
                if i in self.positions:
                    if char in self.positions[i]:
                        self.positions[i][char] += 1
                    else:
                        self.positions[i][char] = 1
                else:
                    self.positions[i] = {}
                    self.positions[i][char] = 1
            

    def score_word(self, word):
        '''
        returns an int corresponding to the words letters frequencuies
        '''
        score = 0
        for i, char in enumerate(word):
            score += self.positions[i][char]
        return score

    def compare_words(self, word1,word2):
        '''
        returns the word which has the greater score
        '''
        if self.score_word(word1) > self.score_word(word2):
            return word1
        return word2


    def best_word(self, words):
        '''
        returns the best word for a list of words
        '''
        best_word = None
        best_score = -1
        for word in words:
            score = self.score_word(word)
            if  score > best_score:
                best_word = word
                best_score = score
        return best_word



    def __str__(self):
        return str(self.positions)


