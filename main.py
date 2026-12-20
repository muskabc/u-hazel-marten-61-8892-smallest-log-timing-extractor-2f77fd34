import glob,re
e,=glob.glob('/input/*');print(sum(map(int,re.findall('took=(\\d+)ms',open(e).read()))),file=open(e.replace('in','out'),'w'))