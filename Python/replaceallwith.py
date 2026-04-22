import sys, os

if __name__ == '__main__':
    new_pattern = ''
    filename = ''
    old_pattern = ''
    if len(sys.argv) == 4:
        old_pattern, new_pattern, filename = sys.argv[1:4]
    elif len(sys.argv) == 3:
        old_pattern = sys.argv[1]
        if os.path.exists(sys.argv[2]):
            new_pattern = ''
            filename = sys.argv[2]
        else:
            raise RuntimeError('')
    filepath = os.path.join(os.getcwd(), filename)


    if (not old_pattern) or (not filename):
        raise RuntimeError('Invalid arguments: valid argument shapes are (old_pattern, new_pattern, filename) and (old_pattern, filename)')

    modified_lines = []


    with open(filepath, 'r') as f:
        line = f.readline()
        can_read = True
        while can_read:
            if old_pattern in line:
                new_line = line.replace(old_pattern, new_pattern) if (new_pattern not in ['""', "''"]) else line.replace(old_pattern, '')
                modified_lines.append(new_line)
            else:
                modified_lines.append(line)
            line = f.readline()
            can_read = (len(line) > 0) and (line != '')

    with open(filepath, 'w') as f:
        f.writelines(modified_lines)


