import pandas
import re
import operator

#Print is used for easier debugging

#Labels contains only letters and underscores
#Operators can be only addition(+), subtraction(-) and multiplication(*)
ROLE_PATTERN = re.compile(r'^\s*([A-Za-z_]+)\s*([-+*])\s*([A-Za-z_]+)\s*$')
COLUMN_PATTERN = re.compile(r'^\s*([A-Za-z_]+)\s*$')

OPERATORS = {
    '+': operator.add,
    '-': operator.sub,
    '*': operator.mul
}

def add_virtual_column(df: pandas.DataFrame, role: str, new_column: str) -> pandas.DataFrame:
    #Checking if 'role' is correct
    match = ROLE_PATTERN.match(role)
    if not match:
        print("Role is incorrect.")
        return pandas.DataFrame([])
    
    #Separating 'role' into three variables
    label1, operator_symbol, label2 = match.groups()

    #Checking if 'new_column' is correct
    if not COLUMN_PATTERN.match(new_column):
        print("New column has incorrect symbol.")
        return pandas.DataFrame([])

    #Checking if DataFrame contains these labels
    missing_labels = {label1, label2} - set(df.columns)
    if missing_labels:
        print("There is at least one missing label in a DataFrame:",missing_labels)
        return pandas.DataFrame([])
    
    #Copying DataFrame
    res_df = df.copy()

    #Doing basic operations on labels and adding them to new virtual column
    operation = OPERATORS[operator_symbol]
    if operation is None:
        print(f"There is no operator like '{operator_symbol}' in OPERATORS.")
        return pandas.DataFrame([])

    res_df[new_column] = operation(res_df[label1], res_df[label2])
    return res_df