#!/usr/bin/env python
# coding: utf-8



import matplotlib.pyplot as plt
from Bio import AlignIO

def plot_msa(alignment_file):
    """
    Function to visualize multiple sequence alignment (MSA) from a FASTA file.
    
    Parameters:
    alignment_file (str): The path to the MSA file (FASTA format).
    
    Returns:
    None: Displays the MSA plot.
    """
    # Load the alignment file
    alignment = AlignIO.read(alignment_file, "fasta")

    # Plot the MSA
    fig, ax = plt.subplots()

    # Convert each sequence to ASCII values for plotting
    matrix = [[ord(c) for c in str(rec.seq)] for rec in alignment]

    # Plot the MSA using imshow
    ax.imshow(matrix, cmap="viridis", aspect="auto")

    # Add labels and title
    ax.set_xlabel('Position')
    ax.set_ylabel('Sequence #')
    plt.title('Multiple Sequence Alignment')

    # Display the plot
    plt.show()


