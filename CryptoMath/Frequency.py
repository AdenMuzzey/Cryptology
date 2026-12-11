
#take in a string and return a dictionary of the frequency of each character in the string
def char_frequency(string):
    """
    Calculates the frequency of each character in the given string.

    :param string: The input string.
    :return: A dictionary with characters as keys and their frequencies as values.
    """
    frequency = {}
    for char in string:
        if char in frequency:
            frequency[char] += 1
        else:
            frequency[char] = 1
    return frequency