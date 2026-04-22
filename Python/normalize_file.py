import os, sys

#new version to deal with non-ascii character errors, just process the whole thing as bytes
def normalize_file_line_endings(path:str, fmt='LF') -> None:
    #guard against invalid fmt option. This makes it valid to just use if/else instead of if/elif in the for loop
    if fmt.upper() not in ['LF', 'CRLF']:
        print(f'Invalid line endings format: {fmt}')
        return

    #guard against invalid path
    if not os.path.exists(path):
        raise FileNotFoundError

    with open(path, 'rb') as f:
        text_bytes = f.read()

    lines_bytes = text_bytes.splitlines(keepends=False)
    newline_bytes = b'\n' if fmt == 'LF' else b'\r\n'

    #write over the file with normalized line endings
    with open(path, 'wb') as f:
        for line in lines_bytes:
            clean_line = line.rstrip()
            f.write(clean_line + newline_bytes)





if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Please provide path of file to normalize line endings for')
        exit()

    path = sys.argv[1]
    fmt = 'LF' if len(sys.argv) < 3 else sys.argv[2]
    normalize_file_line_endings(path, fmt)

