import sys

def reverse_file(input_path,output_path):
    with open(input_path,'r',encoding='utf-8') as f:
        contents = f.read()

    reversed_contents = contents[::-1]

    with open(output_path,'w',encoding='utf-8') as f:
        f.write(reversed_contents)



def copy_file(input_path,output_path):
    with open(input_path,'r',encoding='utf-8') as f:
        contents = f.read()

    with open(output_path,'w',encoding='utf-8') as f:
        f.write(contents)


def duplicate_file(input_path,count):
    with open(input_path,'r',encoding='utf-8') as f:
        contents = f.read()

    duplicate_contents = contents * count

    with open(input_path,'w',encoding='utf-8') as f:
        f.write(duplicate_contents)


def replace_file(input_path,needle,newstring):
    with open(input_path,'r',encoding='utf-8') as f:
        contents = f.read()

    replace_contents = contents.replace(needle,newstring)

    with open(input_path,'w',encoding='utf-8') as f:
        f.write(replace_contents)


def main():
    command = sys.argv[1]

    if command == 'reverse':
        reverse_file(sys.argv[2],sys.argv[3])
    elif command == 'copy':
        copy_file(sys.argv[2],sys.argv[3])
    elif command == "duplicate-contents":
        duplicate_file(sys.argv[2],int(sys.argv[3]))
    elif command == 'replace-string':
        replace_file(sys.argv[2],sys.argv[3],sys.argv[4])


if __name__ == '__main__':
    main()



