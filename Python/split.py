import os, sys


#this function fully parses the arguments, and returns a length 2 list of strings in the format [text, delimeter]
def parse_args(args:list[str]) -> list[str]:
    num_args = len(args)
    if num_args == 2: 
        if len(args[0]) == 1:
            non_delim_index = 1
            #return args[::-1]
        else:
            non_delim_index = 0
            #return args

        full_path = os.path.join(os.getcwd(), args[non_delim_index])
        if os.path.isfile(full_path):
            with open(args[non_delim_index], 'r') as f:
                text = f.read()
            delim = args[1-non_delim_index]
            return text, delim
        else:
            if non_delim_index == 1: #if the delimiter is the 2nd (last, index 1) argument, then we can just return args, since args already is the expected format of [text, delimiter]
                return args
            return [args[1], args[0]] #otherwise, since in section there are guaranteed to be 2 arguments, we can just return args in the reversed order, again giving us [text, delimiter]


    piped = not sys.stdin.isatty()
    if piped:
        text = sys.stdin.read()
        if num_args == 1:
            delimiter = args[0]
            return text, delimiter
        else:
            print(f'Incorrect number of arguments.  Receieved {num_args} arguments when 1 is expected (only 1 argument, the delimiter, is expected because the text input was piped')
    else:
        print(f"Alright so.. the input isn't registering as piped, but also there are {num_args} args")



if __name__ == '__main__':
    text, delim = parse_args(sys.argv[1:])
    split_text = text.split(delim)

    for line in split_text:
        print(line)


    
