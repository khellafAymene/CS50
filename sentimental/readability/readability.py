from cs50 import get_string


def main():
    text = get_string("Text: ").strip()
    L = 100 * cout_Letters(text) / cout_Words(text)
    S = 100 * cout_Sentences(text) / cout_Words(text)
    X = round(0.0588 * L - 0.296 * S - 15.8)
    print(f"cout_Letters = {cout_Letters(text)}")
    print(f"cout_Words = {cout_Words(text)}")
    print(f"cout_Sentences = {cout_Sentences(text)}")
    if X <= 1:
        print("Before Grade 1")
    elif X >= 16:
        print("Grade 16+")
    else:
        print(f"Grade {X}")


def cout_Letters(text):
    count = 0
    for i in range(len(text)):
        if text[i].isalpha():
            count += 1
    return count


def cout_Words(text):
    count = 1
    for i in range(len(text)):
        if text[i].isspace():
            count += 1
    return count


def cout_Sentences(text):
    count = 0
    for i in range(len(text)):
        if text[i] in [".", "!", "?"]:
            count += 1
    return count


main()
