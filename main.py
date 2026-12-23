import os
import re
for row in os.scandir('/input'): print(sum(int(row) for row in open(row) for row in re.findall('took=(\d+)ms', row)), file = open('out'.join(row.path.split('in')), 'at'))