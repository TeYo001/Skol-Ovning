import sys
import urllib.request
import teo.wordfreq as wordfreq

def my_strip(line: str) -> str:
    return line.replace('\n', ' ').replace('\t', ' ').replace('\r', ' ')


def main():
    words_str = ""
    stop_words_str = ""
    top_list_count = 0

    inp_file = open(sys.argv[1], encoding="utf-8")
    for line in inp_file:
        stop_words_str += my_strip(line)
    inp_file.close()

    if sys.argv[2].startswith("http://") or sys.argv[2].startswith("https://"):
        response = urllib.request.urlopen(sys.argv[2])
        lines = response.read().decode("utf8").splitlines()
        for line in lines:
            words_str += my_strip(line)
    else:
        inp_file = open(sys.argv[2], encoding="utf-8")
        for line in inp_file:
            words_str += my_strip(line)
        inp_file.close()
    
    top_list_count = int(sys.argv[3])

    words = wordfreq.tokenize([words_str])
    stop_words = wordfreq.tokenize([stop_words_str])
    word_count_dict = wordfreq.countWords(words, stop_words)
    wordfreq.printTopMost(word_count_dict, top_list_count)

main()
