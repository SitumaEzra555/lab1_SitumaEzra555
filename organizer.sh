#!/bin/bash

# Create archive directory if it doesn't exist
if [ ! -d "archive" ]; then
    mkdir archive
fi

# Generate timestamp
timestamp=$(date +"%Y%m%d-%H%M%S")

# Original and archived filenames
original_file="grades.csv"
archived_file="grades_$timestamp.csv"

# Check if grades.csv exists
if [ -f "$original_file" ]; then
    # Move and rename the file
    mv "$original_file" "archive/$archived_file"

    # Create a new empty grades.csv
    touch "$original_file"

    # Log the operation
    echo "$timestamp | $original_file -> $archived_file" >> organizer.log

    echo "Archive completed successfully."
else
    echo "grades.csv not found."
fi