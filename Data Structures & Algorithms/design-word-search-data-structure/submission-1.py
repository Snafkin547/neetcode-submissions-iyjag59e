class Trie:
    def __init__(self):
        self.child = {}
        self.isLast = False

class WordDictionary:

    def __init__(self):
        self.root = Trie()

    def addWord(self, word: str) -> None:
        node = self.root
        for c in word:
            if c not in node.child:
                node.child[c] = Trie()
            node = node.child[c]
        node.isLast = True

    def helper(self, idx, word, node):
        n = len(word)

        for i in range(idx, n):
            c = word[i]
            if c == ".":
                for nxt in node.child.values():
                    if self.helper(i + 1, word, nxt):
                        return True
                return False
            else:
                if c in node.child:
                    node = node.child[c]
                else:
                    return False
        return node.isLast

    def search(self, word: str) -> bool:
        return self.helper(0, word, self.root)
        