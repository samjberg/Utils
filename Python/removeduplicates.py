import os, sys

#useful for removing duplicates from PATH

if __name__ == '__main__':
    args = sys.argv[1:]
    if len(args) == 1:
        path = args[0]
        sep = ';'
    else:
        if len(args[0]) == 0:
            sep, path = args
        else:
            path, sep = args

    lst = path.split(sep)

    new_lst = []
    for item in lst:
        if not item in new_lst:
            new_lst.append(item)

    print(';'.join(new_lst))



