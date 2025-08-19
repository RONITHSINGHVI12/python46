class Reverse:
    def __init__(self, s=""):
        self.s = s
    def reverse_string(self):
        """Reverses the string s and returns the reversed string."""
        if not self.s:
            return ""
        return self.s[::-1]
user_input = input("Enter a word: ")
reversed_word = Reverse(user_input)
reversed_string = reversed_word.reverse_string()
print("Reversed string:", reversed_string)