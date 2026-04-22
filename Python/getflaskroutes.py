import os, sys

#filepath is always simply the last argument
#for now I'm not going to implement any flags or options or anything
filepath = sys.argv[-1]


if __name__ == '__main__':
    with open(filepath, 'r') as f:
        lines = f.readlines()

    lst = []

    for line in lines:
        if '@app.route' in line:
            part = line.split('@app.route(')[1]
            if part.startswith("'") or part.startswith('"'):
                part = part[1:]

            part = part.split(')')[0]
            if part.endswith("'") or part.endswith('"'):
                part = part[:-1]

            lst.append(part)

    for route in lst:
        print(route)


