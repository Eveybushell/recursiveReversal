def reverseString(s):
    if not isinstance(s, str):
        return "Input must be a string"

    def helper (index, result):
        if index < 0:
            return result
        result.append(s[index])
        helper(index - 1, result)
    result = []
    helper(len(s) - 1, result)
    return "".join(result)