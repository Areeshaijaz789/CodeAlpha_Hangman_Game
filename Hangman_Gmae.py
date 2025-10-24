import random 
words=['python', 'java', 'kotlin', 'javascript', 'hangman', 'programming', 'developer', 'algorithm', 'function', 'variable']
word=random.choice(words)
Total_attempts=6
Guessed_word=['-']*len(word)
letter=input("Welcome to Hangman! Guess the word: \n" + ''.join(Guessed_word) + "\n")
attempts_left=Total_attempts
while attempts_left>0:
    if letter in word:
        for i in range(len(word)):
            if word[i]==letter:
                Guessed_word[i]=letter
        print("".join(Guessed_word))
        if '-' not in Guessed_word:
            print("Congratulations! You've guessed the word:", word)
            break
    else:
        attempts_left-=1
        print(f"Wrong guess. You have {attempts_left} attempts left.")
    if attempts_left==0:
        print("Sorry, you've run out of attempts. The word was:", word)
        break
    letter=input("Guess another letter: \n" + ''.join(Guessed_word) + "\n")