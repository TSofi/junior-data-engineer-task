import pandas as pd

def add_virtual_column(df, role, new_column):
    # check if the new name is valid (only letters and underscores allowed)
    # .isidentifier() allows numbers, so we use a simpler check:
    if not new_column.replace('_', '').isalpha():
        return pd.DataFrame([])

    # figure out which math sign we have
    sign = ''
    if '+' in role:
        sign = '+'
    elif '-' in role:
        sign = '-'
    elif '*' in role:
        sign = '*'
    
    # if no sign found, return empty
    if sign == '':
        return pd.DataFrame([])

    # split the rule string to get column names
    parts = role.split(sign)
    
    # we need exactly 2 parts (like "a + b")
    if len(parts) != 2:
        return pd.DataFrame([])

    # clean up spaces
    col1 = parts[0].strip()
    col2 = parts[1].strip()

    # check if source columns have only letters and underscores
    if not col1.replace('_', '').isalpha():
        return pd.DataFrame([])
    if not col2.replace('_', '').isalpha():
        return pd.DataFrame([])

    # make sure these columns actually exist in the data
    if col1 not in df.columns:
        return pd.DataFrame([])
    if col2 not in df.columns:
        return pd.DataFrame([])
        
    # copy the dataframe so we don't mess up original
    result = df.copy()

    try:
        # do the calculation
        if sign == '+':
            result[new_column] = df[col1] + df[col2]
        elif sign == '-':
            result[new_column] = df[col1] - df[col2]
        elif sign == '*':
            result[new_column] = df[col1] * df[col2]
    except:
        # if something crashes (like adding string + int)
        return pd.DataFrame([])

    return result