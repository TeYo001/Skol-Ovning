from functools import *
from enum import Enum

class CharType(Enum):
    ALPHA = 0
    NUMERIC = 1
    SPECIAL = 2
    SPACE = 3

def get_char_type(ch: str) -> CharType:
    if ch.isalpha():
        return CharType.ALPHA
    elif ch.isnumeric():
        return CharType.NUMERIC
    elif ch == ' ':
        return CharType.SPACE
    else:
        return CharType.SPECIAL

def tokenize(lines: list[str]) -> list[str]:
    if len(lines) == 0:
        return []
    text = lines[0].lower()
    if len(text) == 0:
        return []
    words = []
    last_char_type = get_char_type(text[0])
    last_idx = 0
    for idx, ch in enumerate(text):
        char_type = get_char_type(ch)
        if last_char_type == CharType.SPECIAL:
            words.append(text[last_idx:idx])
            last_idx = idx
            last_char_type = char_type
        elif char_type != last_char_type:
            if last_char_type != CharType.SPACE:
                words.append(text[last_idx:idx])
            last_idx = idx
            last_char_type = char_type
    if last_char_type != CharType.SPACE:
        words.append(text[last_idx:])
    return words

def countWords(words: list, stopWords: list) -> dict:
    ret_dict = {}
    for word in words:
        ret_dict[word] = 0
    for word in words:
        ret_dict[word] += 1
    for word in stopWords:
        if not word in words:
            continue
        del ret_dict[word]
    return ret_dict

def printTopMost(frequencies: dict, count: int):
    sorted_frequencies = sorted(frequencies.items(), key=lambda x: -x[1])
    current_count = 0
    for word, freq in sorted_frequencies:
        if not current_count < count:
            break
        current_count += 1
        print(f"{word.ljust(20)}{str(freq).rjust(5)}")
