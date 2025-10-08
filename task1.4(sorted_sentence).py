def sorted_sentence(sentence):
    words = sentence.split()
    words.sort()
    sorted_sentence = " ".join(words)
    print("Sorted sentence in alphabetical order:")
    print(sorted_sentence)
    
sen = input("Enter a sentence you want to get sorted in alphabetic order: ")
sorted_sentence(sen)