import markdown
import sys
def markdown_html(input,output):
    with open (input,'r',encoding='utf-8') as f:
        contents = f.read()
        trans_contents = markdown.markdown(contents)

    with open (output,'w',encoding='utf-8') as f:
        contents = f.write(trans_contents)


def main():
    if len(sys.argv) != 3:
        print("Usage: python3 md_to_html.py <input.md> <output.html>")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]
    markdown_html(input_file, output_file)

if __name__ == "__main__":
    main()