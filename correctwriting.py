import pymorphy3

morph = pymorphy3.MorphAnalyzer()

def clean_word(word):
    return "".join(c for c in word if c.isalpha() or c == "-")

def analysis_word(word):
    word = clean_word(word)
    if not word:
        return True # избавляемся от ""
    return morph.parse(word)[0].is_known

def correct_writing(text_file = 'recorded'):
    text_file += '.txt'
    with open(text_file, 'r', encoding='utf-8') as f:
        text = f.read().splitlines()
    text = [x for x in text if x.strip()]


    with open(text_file, 'w', encoding='utf-8') as f:
        f.write(text[0] + '\n')
        full_uncorrect = set()
        for line in text[1:]:
            words = line.split()[3:]

            uncorrect = [
                clean_word(word)
                for word in words
                if not analysis_word(word)
            ]

            for u in uncorrect:
                full_uncorrect.add(u)

            f.write(line)
            if uncorrect:
                f.write(" | " + " ".join(uncorrect))
            f.write('\n')
            
        if full_uncorrect:
            f.write("---Неправильные слова---\n")
            f.write(', '.join(full_uncorrect))