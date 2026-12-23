import glob;
for row in glob.glob('input/*'):
        print(sum(int(row) for row in open(row) for row in glob.re.findall('took=(\d+)ms', row)), file = open('out'.join(row.split('in')), 'at'))