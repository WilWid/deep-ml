
from collections import Counter

def confusion_matrix(data):
    count = Counter((row[0], row[1]) for row in data)
    return [[count[(1,1)],count[(1,0)]],[count[(0,1)],count[(0,0)]]]