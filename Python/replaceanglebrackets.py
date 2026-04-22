import sys, os

if __name__ == '__main__':
    filename = sys.argv[1]
    filepath = os.path.join(os.getcwd(), filename)

    modified_lines = []

    with open(filepath, 'r') as f:
        line = f.readline()
        can_read = True
        while can_read:
            if '#include' in line:
                new_line = line.replace('<', '"').replace('>', '"')
                modified_lines.append(new_line)
            else:
                modified_lines.append(line)
            line = f.readline()
            can_read = (len(line) > 0) and (line != '')

    with open(filepath, 'w') as f:
        f.writelines(modified_lines)


    







