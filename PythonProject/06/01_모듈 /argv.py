import sys

if not len(sys.argv[1:]):
	print("Usage: %s arg1 arg2" % sys.argv[0])
	sys.exit(1)

print("%s %s %s" % (sys.argv[0], sys.argv[1], sys.argv[2]))