import os, sys, subprocess

pwsh_path = r'C:\Users\sjber\AppData\Local\Microsoft\WindowsApps\pwsh.exe'

#cpprun sourcepath [-o exe_out_path] -args [args_for

if __name__ == '__main__':
    args = sys.argv[1:]
    command_args = sys.argv[-1].split(',')
    source_path = args[0]
    exe_path = 'a.exe'
    if '-o' in args:
        o_flag_index = args.index('-o')
        if len(args) > (o_flag_index+1):
            exe_path = args[o_flag_index+1]

    run_args = []
    if '-args' in args:
        args_idx = args.index('-args') + 1
        run_args = args[args_idx:]
        print(f'args: {args}')

    if os.path.exists(exe_path):
        proc = subprocess.run([exe_path, *run_args], shell=True)
        if proc.returncode:
            print(f'Error running executable {exe_path}')
        exit()
        
    

    print(args)
    proc = subprocess.run(['g++', source_path, '-o', exe_path], executable=pwsh_path, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if proc.returncode:
        print(f"Error running command: g++ {' '.join(args)}")
        print(f'returncode: {proc.returncode}')
        print(proc.stderr)
        exit()
    


    if not (exe_path.startswith('./') or exe_path.startswith('.\\')):
        exe_path = os.path.join(os.getcwd(), exe_path)

    print(f'exe_path: {exe_path}')
    print(f'run_args: {run_args}')
    proc = subprocess.run([exe_path, *run_args], shell=True)
    if proc.returncode:
        print(f'Error running executable {exe_path}')
        exit()



