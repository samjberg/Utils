import sys, os
from parseargs import parse_args

if __name__ == '__main__':
    text, args = parse_args()
    start_line = int(args[0])-1 if len(args) > 0 else 0
    end_line = int(args[1])-1 if len(args) > 1 else start_line
    step = int(args[2]) if len(args) > 2 else 1
    lines = [line+'\n' for line in text.split('\n')]
    if start_line == end_line:
        print(lines[start_line])
    elif start_line < end_line:
        if step < 0:
            print('Invalid arguments: Cannot have a positive range with a negative step.  Use format getlines start_line end_line [filepath|text|piped input]')
        for i in range(max(start_line, 0), min(end_line+1, len(lines)-1), step):
            sys.stdout.writelines(lines[i])
    elif start_line > end_line:
        if step > 0:
            print('Invalid arguments: Cannot have a negative range with a positive step.  Use format getlines startline endline [filepath:text:piped input]')
        for i in range(min(start_line, len(lines)-1), max(end_line, 0), step):
            sys.stdout.writelines(lines[i])

