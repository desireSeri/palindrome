def est_palindrome(arg_word):
    if arg_word[::-1].lower() == arg_word.lower():
        print(f"Le mot {arg_word} est un palindrome")
        return True
    else:
        print(f"Le mot {arg_word} n'est pas un palindrome")
        return False

est_palindrome("python")
est_palindrome("bonjour")

