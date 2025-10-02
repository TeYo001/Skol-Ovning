def tokenize(lines):
    words = []
    for line in lines:
        start = 0
        while start < len(line):
            ch = line[start]

            if ch.isspace():
                start += 1
                continue

            elif ch.isdigit():
                end = 0
                while start + end + 1 < len(line):
                    ch2 = line[start + end + 1]
                    if ch2.isdigit():
                        end = end + 1
                    else:
                        break
                word = line[start:start+end+1]
                lowerCaseWord = word.lower()
                words.append(lowerCaseWord)
                start += end+1

            elif ch.isalpha():
                end = 0
                while start + end + 1 < len(line):
                    ch2 = line[start + end + 1]
                    if ch2.isalpha():
                        end = end + 1
                    else:
                        break
               
                word = line[start:start+end+1]
                lowerCaseWord = word.lower()
                words.append(lowerCaseWord)
                start += end+1

            else:
                words.append(ch)
                start += 1

    return words

def countWords(words, stopWords):

    word_dict = {}

    for line in words:
        if line in stopWords:
            continue

        if line in word_dict:
            word_dict[line] += 1
        elif line not in word_dict:
            word_dict.setdefault(line, 1)

    return(word_dict)

def printTopMost(frequencies,n):

    def byFreq(pair):
        return pair[1]

    items = list(frequencies.items())
    items.sort() # alphabetical order
    items.sort(key=byFreq, reverse =True) # sorted by value 

    for i in range(min(n, len(items))):
        word, count = items[i]
        print (word.ljust(20) + str(count).rjust(5))
