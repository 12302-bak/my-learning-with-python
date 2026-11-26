f_path = '/Users/stevenobelia/Desktop/0503-simple.txt'
f_content = '/Users/stevenobelia/Desktop/0504-simple.txt'
f = open(f_content, 'w', encoding='utf-8', errors='ignore')
with open(f_path, 'r', encoding='utf-8', errors='ignore') as fr:
    for line in fr.readlines():
        f.write(line.encode("iso-8859-1").decode('utf-8', errors='ignore'))
        print(line.encode("iso-8859-1").decode('utf-8', errors='ignore'))

f.close()
