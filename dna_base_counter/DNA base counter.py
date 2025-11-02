# DNA base counter

dna_sequence = input("Enter the DNA sequence").upper() #initializes an empty string to store the DNA sequence

if not all(base in 'ATGC' for base in dna_sequence):
      print("Error: Invalid characters in sequence. Only A, T, G, C are allowed.")
elif len(dna_sequence) > 1000: #checks if the sequence is longer than 1000 nucleotides
      print("Error: Sequence length exceeds 1000 nucleotides.")
else: 
      adenine_number = dna_sequence.count('A') #counts the number of Adenine bases in the sequence
      thymine_number = dna_sequence.count('T') #counts the number of Thymine bases in the sequence
      guanine_number = dna_sequence.count('G') #counts the number of Guanine bases in the sequence
      cytosine_number = dna_sequence.count('C') #counts the number of Cytosine bases in the sequence
      print(f"{adenine_number}")
      print(f"{cytosine_number}")
      print(f"{guanine_number}")
      print(f"{thymine_number}")
      print(f"Total nucleotides: {len(dna_sequence)}")
