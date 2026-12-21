import glob
a, = glob.glob('/input/*')
print(sum(map(int, glob.re.findall('took=(\d+)ms', open(a).read()))), file = open(a.replace('in','out'),'a'))