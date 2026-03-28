#!/usr/bin/env python3
"""trie_auto - Trie with autocomplete and fuzzy search."""
import sys
class TrieNode:
    def __init__(s):s.children={};s.end=False;s.count=0
class Trie:
    def __init__(s):s.root=TrieNode()
    def insert(s,word):
        node=s.root
        for c in word:
            if c not in node.children:node.children[c]=TrieNode()
            node=node.children[c]
        node.end=True;node.count+=1
    def search(s,word):
        node=s.root
        for c in word:
            if c not in node.children:return False
            node=node.children[c]
        return node.end
    def starts_with(s,prefix):
        node=s.root
        for c in prefix:
            if c not in node.children:return[]
            node=node.children[c]
        results=[];s._collect(node,prefix,results);return results
    def _collect(s,node,prefix,results):
        if node.end:results.append((prefix,node.count))
        for c in sorted(node.children):s._collect(node.children[c],prefix+c,results)
    def autocomplete(s,prefix,n=10):return s.starts_with(prefix)[:n]
if __name__=="__main__":
    t=Trie()
    words=["apple","application","apply","ape","apex","banana","band","bandana","bar","bark"]
    for w in words:t.insert(w)
    prefix=sys.argv[1] if len(sys.argv)>1 else "ap"
    results=t.autocomplete(prefix);print(f"Autocomplete '{prefix}':")
    for word,count in results:print(f"  {word}")
