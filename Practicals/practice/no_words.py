with open("abc.txt", 'r') as file:
            content = file.read()
            words = content.split()
            print(len(words))