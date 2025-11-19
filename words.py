import numpy as np

def num_letters(num_rows,num_cols):
    return (num_rows*num_cols) - ((num_rows-2)*(num_cols-2))
        # Remove two rows and two cols to only calculate for the empty middle section

assert num_letters(3, 4) == 10  #3 is the num_rows and 4 is the num_columns
assert num_letters(13,4) == 30
assert num_letters(4,4) == 12
assert num_letters(6,4) == 16
assert num_letters(6,7) == 22

fnames = ["loop1.csv","loop2.csv","loop3.csv","loop4.csv"]

for f in fnames:
    data = np.loadtxt(f, delimiter=",", dtype=str, encoding = 'utf-8-sig') # 'utf-8-sig' removes the '\ufeff' in some files
    rows, columns = data.shape  #this gives you the number of rows and number of columns in the data file

    words = []

    # Walk across the top
    c = 0
    while c < columns:
        words.append(str(data[0,c]))
        c+=1
    assert len(words) == columns

    r = 1
    # Walk downward on right side, row to row
    while r < rows-1:
        words.append(str(data[r,columns-1]))
        r+=1

    # Walk backward on the bottom row
    c = columns-1
    while c >= 0:
        words.append(str(data[rows-1,c]))
        c-=1

    # Walk upward on the first col
    r = rows-2
    while r >= 1:
        words.append(str(data[r,0]))
        r-=1

    try:
        assert len(words) == num_letters(rows,columns)
    except AssertionError:
        print(f'''Letter list assert failed!
    Desired length:\t{num_letters(rows,columns)}
    Actual length:\t{len(words)}''')
        exit(1)
    
    c = 0
    words.append(words[0]) # This is cheesy, but it works. I'm not copy pasting the entire code loop just to change one conditional.
    words2 = []
    while c < len(words)-1:
        x = words[c].rstrip()
        y = words[c+1].rstrip()
        words2.append(x+y)
        c+=1
    print(f"\nWord list for {f}:")
    print(words2[:])