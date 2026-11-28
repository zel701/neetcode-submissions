
class tree_node:
    def __init__(self):
        self.child = {}
        self.end = False

class PrefixTree:

    def __init__(self,value=None):
        self.root = tree_node()
    def insert(self, word: str) -> None:

        cur = self.root
        for i in range(len(word)):
            if word[i] in cur.child:
                pass
            else:
                cur.child[word[i]] = tree_node()
            cur = cur.child[word[i]]
        cur.end  = True

    def search(self, word: str) -> bool:
        cur = self.root
        for i in word:
            if i not in cur.child:
                return False
            else:
                cur = cur.child[i]
        return cur.end == True

    def startsWith(self, prefix: str) -> bool:
        cur = self.root
        for i in prefix:
            if i not in cur.child:
                return False
            else:
                cur = cur.child[i]
        return True
        