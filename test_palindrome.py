from palindrome import est_palindrome

def test_est_palindrome():
    assert est_palindrome("radar")          # devrait être True
    assert est_palindrome("Kayak")          # True aussi
    assert not est_palindrome("python")     # False
    assert not est_palindrome("bonjour")    # False