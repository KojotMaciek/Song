import sys

def read_line(line_number: int):
    with open('lyrics.txt', 'r') as file:
        all_lines = file.readlines()
        lines = [line for line in all_lines if line.strip()]
        if 1 <= line_number <= len(lines):
            return lines[line_number - 1].strip()
        else:
            return "Line number out of range"
            
if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: python read_song.py <line_number>")
        sys.exit(1)

    line_num = int(sys.argv[1])
    print(read_line(line_num))