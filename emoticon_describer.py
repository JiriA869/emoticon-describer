# This function takes over the result of the check and describes an inputted emoticon

def describes_inputted_emoticon(emoticon):
    if emoticon in [":-)", ":)"]:
        return "Your emoticon is happy"
    elif emoticon in [":-(", ":("]:
        return "Your emoticon is sad"
    elif emoticon in [":-*", ":*"]:
        return "Your emoticon is in love"
    else:
        return "Your emoticon is sticking its tongue out"