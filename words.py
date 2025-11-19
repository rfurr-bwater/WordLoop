def num_letters(num_rows,num_cols):
    return (num_rows*num_cols) - ((num_rows-2)*(num_cols-2))
        # Remove two rows and two cols to only calculate for the empty middle section

assert num_letters(3, 4) == 10  #3 is the num_rows and 4 is the num_columns