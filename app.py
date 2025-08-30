import re
import textfsm
import pandas as pd

# Input cli data file
cli_data_file = "nexus_show_run_int.output"
# cli_data_file = input('Select text file with cli data: ')

# Input template file
template_file = "nexus_show_run_int.template"
# template_file = input('Select template file: ')

# Set csv output filename
csv_output = "nexus_show_run_int.csv"
# csv_output = input('Select csv output filename: ')

# Load cli data
with open(cli_data_file) as input_file:
    raw_text_data = input_file.read()

with open(template_file) as template:
    re_table = textfsm.TextFSM(template)
    header = re_table.header
    result = re_table.ParseText(raw_text_data)
    df = pd.DataFrame(result, columns=header)
    df.index.name = "Index"
    df.index += 1
    df.to_csv(csv_output, sep=",", index=False)
