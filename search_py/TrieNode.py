
class TrieNode:
        def __init__(self):
            self.children = {}
            self.end = False
            self.word = ""
        def insert(self, word):
            node = self
            for char in word:
                if not char in node.children:
                    node.children[char] = TrieNode()
                node = node.children[char]
            node.end = True
            node.word = word
                         
        