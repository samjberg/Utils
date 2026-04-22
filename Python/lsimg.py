import os, sys, subprocess, pathlib


def is_img(fname:str):
    img_extensions = ['png', 'jpg', 'jpeg', 'tiff', 'gif', 'bmp', 'pdf']
    if not '.' in fname:
        return False
    ext = fname.split('.')[-1].lower()
    return ext in img_extensions
    


def unix_path(path:str) -> str:
    """Returns a POSIX compliant version of path"""
    return pathlib.Path(path).as_posix()

# if __name__ == '__main__':
    
path = sys.argv[1]
pwsh_path = r'C:\Users\sjber\AppData\Local\Microsoft\WindowsApps\pwsh.exe'
powershell = pwsh_path
if path == '.':
    path = os.getcwd()
path = unix_path(path)
if path.startswith('C:'):
    path = path[2:]
print(path)
# proc = subprocess.run(['pwsh', '-Command', 'ls'], cwd=os.getcwd())
command = f'ls {path}'
proc = subprocess.run(command, shell=True, executable=powershell, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
output = proc.stdout.decode(errors='replace')

print(output)
print(f'\n\n\n{type(proc.stdout)}')
# proc = subprocess.Popen(
# print(proc.stdout)
