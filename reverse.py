class Reverse:
    def __init__(self,s=""):
        self.s = s
    def reverse_string(self):
        return self.s[::-1]
    
word  = input("Type in a word: ")
r = Reverse(word)
print(r.reverse_string())