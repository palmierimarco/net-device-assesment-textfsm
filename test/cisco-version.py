import re
import textfsm
import pandas as pd

###################### Test 1 ########################

# Input cli data file
cli_data_file = 'cisco-version.output'

# Input template file
template_file_1 = 'cisco-version.template'

# Load cli data
with open(cli_data_file) as input_file:
    raw_text_data = input_file.read()

# Load template 1
template = open(template_file_1)

# Run FSM
re_table = textfsm.TextFSM(template)
header = re_table.header
result = re_table.ParseText(raw_text_data)
print(header)
for i in result:
    print(i)

print('\n\n')
