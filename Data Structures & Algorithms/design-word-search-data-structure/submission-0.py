class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_EOW = False


class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_EOW = True

    def search(self, word: str) -> bool:
        
        def dfs(index, curr):
            node = curr

            for i in range(index, len(word)):
                
                if word[i] == ".":
                    
                    for child in node.children:
                        
                        if dfs(i + 1, node.children[child]):
                            return True
                    
                    return False              
                
                else:
                    
                    if word[i] not in node.children:
                        return False
                    
                    node = node.children[word[i]]
            
            return node.is_EOW
        
        return dfs(0, self.root)

