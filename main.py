# 1st problem---------------------------------------------


def split_the_string(sentence):
    res=sentence.split("-")
    for i in range(0,len(res),+1):
        print(res[i])
split_the_string("Emma-is-a-data-scientist")



# 2nd problem-----------------------------------------
def reverse_string(word):
    res=""
    i=len(word)-1
    while i>=0:
        res=res+word[i]
        i=i-1
    print(res)
reverse_string("Python")

# 3rd problem----------------------------------------


def num_of_consonants(word):
    count=0
    for i in range(0,len(word),+1):
        if word[i].isalpha() and word[i].lower() not in "aeiou" :
            count=count+1
    print(count)
num_of_consonants("hello world")


# 4th problem---------------------------------------------------


def remove_space(word):
    res=word.split()
    result="".join(res)
    print(result)
remove_space("hello world")


# 5th problem----------------------------------------------


def passwords(n):
    special_characters = "!@#$%^&*"
    if len(n) < 8:
        print("Password is not strong")
    else:
        for char in n:
            if char in special_characters:
                print("Password is strong")
                break
        else:
            print("Password is not strong")
passwords("my@password")
passwords("python123")