class reverse:
    def __init__(self, s=""):
        self.s = s

    def reverse_string(self):
        return self.s[::-1]


# Take input from the user
user_word = input("Enter a word: ")

# Create an object of the reverse class
rev_obj = reverse(user_word)

# Call the method and print the reversed string
print("Reversed string:", rev_obj.reverse_string())
