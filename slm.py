import random
import re
from collections import Counter


word_counts = Counter()
with open("mcbeth.txt", "r", encoding="utf-8") as file:
    for line in file:
        line = line.lower()
        words = re.findall(r'\b\w+\b', line)
        word_counts.update(words)

vocab = sorted(set(word_counts.keys()))

#rule
nouns = {"i", "you", "he", "she", "it", "we", "they", "macbeth", "banquo", "lady", "thane", "king"}
verbs_set = {"is", "am", "are", "was", "were", "have", "has", "had", "do", "does", "did", "run", "eat", "sleep", "kills", "fears"}
adjectives_set = {"big", "small", "red", "happy", "fast", "cursed", "hidden", "dangerous"}
prepositions_set = {"with", "by", "under", "on", "beneath"}

#add word from voacb to word list 
noun, verbs, adjectives, prepositions = [], [], [], []
for word in vocab:
    if word in nouns:
        noun.append(word)

for word in vocab:
    if word in verbs_set or word.endswith("s") or word.endswith("ed"):
        verbs.append(word)

for word in vocab:
    if word in adjectives_set or word.endswith("ed") or word.endswith("ous"):
        adjectives.append(word)

for word in vocab:
    if word in prepositions_set:
        prepositions.append(word)

#templete
grammar = {
    "S": ["NP VP", "NP VP Conj NP VP"],
    "NP": ["Det N", "Det Adj N", "N", "Pron"],
    "VP": ["V NP", "V Adj", "V NP PP"],
    "PP": ["P NP"],
    "Det": ["the", "a", "this", "that"],
    "Adj": adjectives or ["cursed", "bloody", "brave", "noble", "ambitious"],
    "N": noun or ["king", "witch", "thane", "sword", "ghost"],
    "Pron": ["he", "she", "it", "we", "they"],
    "V": verbs or ["kills", "fears", "haunts", "seeks", "rules"],
    "P": prepositions or ["with", "by", "under"],
    "Adv": ["quickly", "softly", "boldly", "secretly"],
    "Conj": ["and", "but", "because"],
    
}

#praser
def Sentence(symbol):
    if symbol not in grammar:
        return symbol
    rule = random.choice(grammar[symbol])
    return ' '.join(Sentence(part) for part in rule.split())


def Format(text):
    text = text.strip()
    text = re.sub(r'\s([,.!?])', r'\1', text)
    text = text[0].upper() + text[1:]
    return text


def Create():
    num = random.randint(1,10)
    for _ in range(num):
        sentence = Sentence('S')
        print(Format(sentence))

Create()
