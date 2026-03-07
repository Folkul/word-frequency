import string
from collections import Counter

# 停用词集合
STOPWORDS = {
    'the', 'a', 'an', 'is', 'are', 'was', 'were', 'be', 'been', 'being',
    'in', 'on', 'at', 'to', 'for', 'with', 'by', 'from', 'of', 'and', 'or', 'but',
    'i', 'you', 'he', 'she', 'it', 'we', 'they', 'my', 'your', 'his', 'her'
}

def read_file(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f"错误：文件 '{filepath}' 未找到。")
    except PermissionError:
        print(f"错误：没有权限读取文件 '{filepath}'。")
    except Exception as e:
        print(f"读取文件时发生未知错误：{e}")
    return ""   # 返回空字符串，主程序检测到空则退出

def clean_text(text):
    text = text.lower()
    keep = "'-"  # 保留撇号和连字符
    to_remove = ''.join(ch for ch in string.punctuation if ch not in keep)
    #把每个标点符号变成空格，和直接删除标点符号相比避免单词连起来的情况
    translator = str.maketrans({ch: ' ' for ch in to_remove})
    text = text.translate(translator)
    return text

def count_words(cleaned_text):
    words = cleaned_text.split()
    # 过滤停用词
    words = [w for w in words if w not in STOPWORDS]
    #过滤掉上续两个的纯标点
    words = [w for w in words if any(c.isalpha() for c in w)]
    return Counter(words)

def get_top_words(counter, n):
    #取出出现次数最多的前 n 个词
    return counter.most_common(n)

def format_output(top_words, filename="", top_n=10):
    """将高频词列表格式化为易读的字符串"""
    lines = [f"📊 《{filename}》词频统计（Top {top_n}）:"]
    lines.append("-" * 40)
    for i, (word, count) in enumerate(top_words, 1):
        # 左对齐，单词占15个字符宽度，保证对齐
        lines.append(f"{i:2}. {word:<15} ({count})")
    return "\n".join(lines)