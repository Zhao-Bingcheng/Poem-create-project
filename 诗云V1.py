with open('常用字.txt',encoding='utf-8') as f:
    word_lib = list(f.read())
import random
random_numbers = [random.randint(0,3501) for g in range(32)]
poem_words=[word_lib[g] for g in random_numbers]
print(' '.join(''.join(poem_words[t:t+4]) for t in range(0,32,4)))