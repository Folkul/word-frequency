from text_utils import (
    read_file,
    clean_text,
    count_words,
    get_top_words,
    format_output
)

def main():
    filepath = "sample.txt"
    top_n = 5

    text = read_file(filepath)
    if not text:
        return

    cleaned = clean_text(text)

    counter = count_words(cleaned)

    top_words = get_top_words(counter, top_n)

    output = format_output(top_words, filename=filepath, top_n=top_n)
    print(output)

if __name__ == "__main__":
    main()
