file_lists = ['hello.py', 'ex01.py', 'ex02.py', 'ch02.py', 'intro.hwp']

for file_list in file_lists:
    print(file_list.split(".")[:-1])