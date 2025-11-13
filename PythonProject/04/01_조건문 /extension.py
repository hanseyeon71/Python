filenames = ['intra.h', 'intra.c', 'input.txt', 'run.py']

results = []
for x in filenames:
	if x.split('.')[-1] == 'h' or x.split('.')[-1] == 'c':
		results.append(x)

print(results)