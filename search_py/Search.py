from typing import List
from collections import deque

import TrieNode

class Search:
    def __init__(self):
            self.trie = TrieNode.TrieNode()

    def createTrie(self, words):
        # create trie data structure with words
        trie = self.trie
        for word in words:
            trie.insert(word)
        # print(trie)
        print("SUCCESS")
        return True
    
    def search_helper(self, word, trie):
        for i in range(len(word)):
            char = word[i]
            if char in trie.children:
                trie = trie.children[char]

            elif char == "#":
                for key in list(trie.children):
                    if self.search_helper(word[i+1:], trie.children[key]):
                        return True
                return False
            else:
                return False
        if trie.end:
            return True
        return False

    def search(self, word: str) -> bool:
        cur = self.trie
        return self.search_helper(word, cur)

    
    def startsWith(self, word, max_depth=3):
        '''
        returns a list of all words that start with the input word and are less than than the input depth
        @input word: string # starting letters of words you want to find
        @input max_depth: int # maximum search depth of words
        @return wordl_list: List(string) # list of words with the input starting letters
        '''
        word_list = []
        # traverse tri until word ends
        ptr = self.trie
        
        for char in word:
            if char not in ptr.children:
                return word_list
            ptr = ptr.children[char]

        queue = deque([(ptr, 0)])
        while queue:
            node, depth = queue.popleft()
            if depth > max_depth:
                continue
            if node.end:
                word_list.append(node.word)
            for k, v in node.children.items():
                queue.append((v, depth + 1))
        return word_list 

    def find_matches(self, pattern):
        pass


    def backtrack(self, trie, visited, r, c, board):
        visited.add((r,c))
        # print(trie.children)
        if trie.end:
            self.words.add(trie.word)
        # print(trie.children)
        # look all directions that aren't visited
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r+dr, c + dc
            if nr < len(board) and nr >= 0 and nc < len(board[0]) and nc >= 0 and not (nr, nc) in visited:
                char = board[nr][nc]
                # if board[r][c] == 't':
                #     print(char)

                # print(char)
                if char in trie.children:
                    # move trie pointer look again
                    self.backtrack(trie.children[char], visited, nr, nc, board)   
        visited.remove((r, c))