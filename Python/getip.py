import subprocess

ifoutput = subprocess.check_output('ifconfig | grep -A 6 en0', shell=True).decode('utf-8').split('\n')

for line in ifoutput:
	line = line.strip()
	if line.startswith('inet'):
		if not '127.0.0.1' in line:
			splitline = line.split(' ')
			if not ':' in splitline[1]:
				print(splitline[1])