with open('test.txt','r') as reader:
    line=reader.readlines()

    rev=reversed(line)

    with open('test.txt','w') as writer:
        for i in rev:
            writer.write(i)
