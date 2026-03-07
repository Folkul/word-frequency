import argparse
from text_utils import (
    read_file,
    clean_text,
    count_words,
    get_top_words,
    format_output
)

def main():
    parser = argparse.ArgumentParser(description="词频统计工具")
    parser.add_argument('file', help='要分析的文本文件路径')
    parser.add_argument('--top', type=int, default=5, help='显示前N个高频词（默认5）')
    args = parser.parse_args()

    filepath = args.file
    top_n = args.top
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
