import random as rn
import linecache

print("---------------start---------------")
print()
print("welcome to wardle")
print("Guess the secret 5-letter word in a limited number of tries!")
print("Clues: 🟩 = right spot | 🟨 = wrong spot | 🟥 = not in word")
print()
words_count = 12972
word_number = rn.randint(1,words_count)

#get the word form the file
random_word = linecache.getline("words.txt",word_number)
random_word = random_word[0:len(random_word)-1]

def verif_in_list(word):
    with open("words.txt", "r") as file:
        lines = [line.strip() for line in file]
    return word in lines


def verifyword(word):
    word = word.lower()
    if len(word)!=5 :
        print("your word must be 5 caracters long")
        return False
    
    if len(word) == 5 :
        for i in range(5) :
            if not('a'<= word[i] <='z' or 'A'<= word[i] <='Z'):
                print("your word must be in the alphabet")
                return False
            
    if verif_in_list(word)==False:
        print("thats not a real word")
        return False
    
    return True

def get_user_word():
    print("your word must be 5 caracters long")
    user_word = str(input("input your word : "))
    while(verifyword(user_word)==False):
        user_word = str(input("input your word : "))
    return user_word

def wardle(random_word):
    r_word = list(random_word)
    for i in range(6):
        print("---------------try number %d---------------"%(i+1))
        print()
        user_word = list(get_user_word())
        mitter = []
        for pl in range(5) :
            if r_word[pl]==user_word[pl] :
                mitter.append("🟩")
                continue
            elif user_word[pl] in r_word :
                mitter.append("🟨")
                continue
            else :
                mitter.append("🟥")
                continue
        if (mitter==["🟩","🟩","🟩","🟩","🟩"]):
            break
        else : 
            print()
            print("---------------for your guess you got---------------")
            print()
            print(mitter)
            print()

    if (mitter==["🟩","🟩","🟩","🟩","🟩"]) :
        print()
        print("---------------you won---------------")
        print("you got it : ",mitter)
        print("good job you got the word right")
    else : 
        print()
        print("---------------you lost---------------")
        print("better luck next time")
        print("your word was : ",random_word)


wardle(random_word)