def get_num_words(text):
    splitText = text.split()
    
    return len(splitText)

def get_chars_dict(text):
    chars = {}
    for c in text:
        lowered = c.lower()
        if lowered in chars:
            chars[lowered] += 1
        else:
            chars[lowered] = 1
    return chars

def sorted_chars_list(chars):
    items = []

    for key in chars:
        items.append({
            "char": key,
            "num": chars[key]
        })

    items.sort(reverse=True, key=lambda x: x["num"])  # sort in place
    return items