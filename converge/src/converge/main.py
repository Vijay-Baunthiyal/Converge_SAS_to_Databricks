#!/usr/bin/env python
import sys
import warnings
import os
from datetime import datetime

from converge.crew import MigrationTeam

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# Create output directory if it doesn't exist
os.makedirs('output', exist_ok=True)

module_name = "sas_to_pyspark.ipynb"
# class_name = "converse_to_pyspark"

def run():
    """
    Run the research crew.
    """
    # Before kicking off the crew
    sas_file_path = '/home/ourbus/Projects/converge/migrate/converge/input/sample.sas'

    with open(sas_file_path, 'r') as file:
        sas_content = file.read()

    inputs = {
        'requirements': f"Convert the following SAS script to databricks:\n\n{sas_content}",
        'module_name': module_name,
        # 'class_name': class_name
    }
    
    # Create and run the crew
    result = MigrationTeam().crew().kickoff(inputs=inputs)


if __name__ == "__main__":
    run()