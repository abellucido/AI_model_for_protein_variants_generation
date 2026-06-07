#!/usr/bin/env python
# coding: utf-8

# # Protein Seqeunce Preprocessing
# This includes 



import os
import re
import pandas as pd
from sklearn.preprocessing import MinMaxScaler




def process_protseq(file_path, min_length = 0, max_length = 425):
    # Step 1: Read the CSV file
    df = pd.read_csv(file_path)
    
    # Step 2: Remove duplicates based on 'mutated_sequence' column
    df_unique = df.drop_duplicates(subset=['mutated_sequence'])
    
    # Step 3: Calculate the length of each sequence and filter based on length == 425
    df_unique['length'] = df_unique['mutated_sequence'].apply(len)
    df_filtered = df_unique[(df_unique['length'] >= min_length) & (df_unique['length'] <= max_length)]
    
    # Step 4: Drop rows with missing values in the 'activity_dp7' column
    df_cleaned = df_filtered.dropna(subset=['activity_dp7'])
    
    # Step 5: Reset index
    df_cleaned = df_cleaned.reset_index(drop=True)
    
    # Step 6: Normalize 'activity_dp7' column
    scaler = MinMaxScaler()
    df_cleaned['normalized_activity'] = scaler.fit_transform(df_cleaned[['activity_dp7']])
    
    # Step 7: Return the cleaned DataFrame with 'mutated_sequence' and 'normalized_activity'
    df_norm = df_cleaned[['mutated_sequence', 'activity_dp7', 'normalized_activity', 'length']]

    
    df = df_norm
    return df





def df_to_fasta(df, seq_col, fasta_filename):
    """
    Converts a pandas DataFrame containing sequences into a FASTA file, using the index as the sequence identifier.

    Arguments:
    df -- pandas DataFrame containing the sequence data
    seq_col -- name of the column in the DataFrame that contains the protein sequences
    fasta_filename -- the name of the output FASTA file (e.g., 'output.fasta')
    """
    with open(fasta_filename, 'w') as fasta_file:
        for index, row in df.iterrows():
            # Write the FASTA header with index as the sequence ID
            fasta_file.write(f">{index}\n")
            # Write the sequence
            fasta_file.write(f"{row[seq_col]}\n")

    print(f"FASTA file '{fasta_filename}' created successfully.")


def df_to_fasta(df, seq_col, activity_col, fasta_filename):
    """
    Converts a pandas DataFrame containing sequences and activity data into a FASTA file, 
    using the index as the sequence identifier and including activity in the FASTA header.

    Arguments:
    df -- pandas DataFrame containing the sequence and activity data
    seq_col -- name of the column in the DataFrame that contains the protein sequences
    activity_col -- name of the column in the DataFrame that contains the activity values
    fasta_filename -- the name of the output FASTA file (e.g., 'output.fasta')
    """
    with open(fasta_filename, 'w') as fasta_file:
        for index, row in df.iterrows():
            # Write the FASTA header with index as the sequence ID and include activity
            fasta_file.write(f">{index} | activity: {row[activity_col]}\n")
            # Write the sequence
            fasta_file.write(f"{row[seq_col]}\n")

    print(f"FASTA file '{fasta_filename}' created successfully with activity information.")



