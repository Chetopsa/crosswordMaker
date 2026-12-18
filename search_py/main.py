import Search
from dataset import WordList


# import words
wordList = WordList.WordList()
wordList.consume()

# create trie
search = Search.Search()
search.createTrie(wordList.words)

print(search.search("BANANABALL"))
print(search.search("BANANA"))
print(search.search("HIKE"))
print(search.search("HIM"))

print(search.startsWith("IM", max_depth=10))


# print(search.trie.children)


