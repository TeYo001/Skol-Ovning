import wordfreq
import sys
import urllib.request as url

def main():
    stop_words_filename = sys.argv[1]
    stop_words_str = None
    words_address_or_filename = sys.argv[2]
    words_str = None
    top_list_count = int(sys.argv[3])

    with open(stop_words_filename, "r") as file:
        stop_words_str = file.read().replace('\n', ' ').replace('\t', ' ')
    if words_address_or_filename.startswith("http://") or words_address_or_filename.startswith("https://"):
        words_str = url.urlopen(words_address_or_filename).read().decode("utf8").replace('\n', ' ').replace('\t', ' ')
    else:
        with open(words_address_or_filename, "r") as file:
            words_str = file.read().replace('\n', ' ').replace('\t', ' ')
    words = wordfreq.tokenize([words_str])
    stop_words = wordfreq.tokenize([stop_words_str])
    word_count_dict = wordfreq.countWords(words, stop_words)
    wordfreq.printTopMost(word_count_dict, top_list_count)

if __name__ == "__main__":
    main()
