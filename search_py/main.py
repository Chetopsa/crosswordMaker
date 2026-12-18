import Search
from dataset import WordList
from heuristics import PositionalFrequency


# import words
wordList = WordList.WordList()
wordList.consume()

# create trie
search = Search.Search()
search.createTrie(wordList.words)

# print(search.search("BANANABALL"))
# print(search.search("BANANA"))
# print(search.search("HIKE"))
# print(search.search("HIM"))

# print(search.startsWith("IM", max_depth=10))


pfs = PositionalFrequency.PositionalFrequency()
pfs.populate(wordList.words)
words = ["pzazz", "jazzy", "fuzzy", "dizzy", "pizza", "quack", "quick", "zippy"]
words = [w.upper() for w in words ]
print(pfs.best_word(words))

print(pfs.score_word("H"))
# print(pfs)

# print(search.trie.children)


