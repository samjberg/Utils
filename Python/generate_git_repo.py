import os, sys, subprocess, shlex

def run_process_capture(cmd: str|list[str], cwd='') -> str:
    if not cwd:
        cwd = os.getcwd()

    if isinstance(cmd, str):
        cmd = shlex.split(cmd)

    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=cwd)
    if proc.returncode:
        raise RuntimeError(f'Error running process with command: {shlex.join(cmd)}')

    output = proc.stdout.decode(errors='replace')
    return output

def normalize_args(args) -> list[str]:
    if args == sys.argv:
        return args[1:]
    return args


def parse_args(args):
    def is_flag(arg:str) -> bool:
        return arg.startswith('-')
    def is_long_flag(arg:str) -> bool:
        return arg.startswith('--')
    def is_short_flag(arg:str):
        return is_flag(arg) and not is_long_flag(arg)

    args = normalize_args(args)
    all_flags = set([arg for arg in args if is_flag(arg)])
    long_flags = [arg for arg in all_flags if is_long_flag(arg)]
    short_flags = [arg for arg in all_flags if is_short_flag(arg)]
    non_flags = list(set(args).difference(all_flags))

    long_flags_dict = {}
    short_flags_dict = {}

    for long_flag in long_flags:
        flag_name = long_flag[2:]
        idx = args.index(long_flag) + 1
        if idx < len(args):
            if not is_flag(args[idx]):
                long_flags_dict[flag_name] = args[idx]
            else:
                long_flags_dict[flag_name] = flag_name
        else:
            long_flags_dict[flag_name] = flag_name

    for short_flag in short_flags:
        flag_name = short_flag[2:]
        idx = args.index(short_flag) + 1
        if idx < len(args):
            if not is_flag(args[idx]):
                short_flags_dict[flag_name] = args[idx]
            else:
                short_flags_dict[flag_name] = flag_name
        else:
            short_flags_dict[flag_name] = flag_name


    last_flag_idx = max(args.index(long_flags[-1]), args.index(short_flags[-1]))
    last_flag = args[last_flag_idx]
    plain_args = args[last_flag_idx+1:]
    dct = {'flags': {'long': long_flags_dict, 'short': short_flags_dict}, 'args': plain_args}
    return dct






if __name__ == '__main__':
    args = sys.argv[1:]
    if not args:
        raise RuntimeError('Error, must provide path at which to generate git repo')

    path = args[-1]
    all_flags = set([arg for arg in args if arg.startswith('-')])
    long_flags = [arg for arg in all_flags if arg.startswith('--')]
    short_flags = list(all_flags.difference(set(long_flags)))
    non_flags = list(set(args).difference(all_flags))


    print(f'path: {path}\nlong_flags: {long_flags}\nshort_flags: {short_flags}')


