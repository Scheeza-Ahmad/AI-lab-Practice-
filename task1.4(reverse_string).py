def reverse_string(sentence):
    real_string = sentence.split()
    reversed_text = ' '.join(real_string[::-1]) 
    print(reversed_text)

sen = input("Enter the sentence: ")
reverse_string(sen)
