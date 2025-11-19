import numpy as np

def num_letters(num_rows,num_cols):
    return (num_rows*num_cols)-((num_rows-2)*(num_cols-2))

def get_data(fname):
    arr = np.loadtxt(fname, delimiter=",", dtype=str, encoding = 'utf-8-sig')
    rows,columns = arr.shape
    # Start going through rows
    d = []
    for i in arr:
        # Grab each element in row
        for j in i: 
            # Check if element is not blank and append
            if j != '': 
                d.append(str(j).rstrip())
    return d,rows,columns

def part_four(ls):
    c = 0
    d = []
    while c < len(ls):
        try:
            d.append(ls[c]+ls[c+1])
            c+=1
        except IndexError:
            break
    return d

# Test assertion
assert num_letters(3, 4) == 10  #3 is the num_rows and 4 is the num_columns

fnames = ["loop1.csv","loop2.csv","loop3.csv","loop4.csv"]
for f in fnames:
    words,rows,columns = get_data(f)
    assert len(words) == num_letters(rows, columns) 
        #this should not throw an error. If it does, most likely your main code is not getting the correct number of letters

    words2 = part_four(words)