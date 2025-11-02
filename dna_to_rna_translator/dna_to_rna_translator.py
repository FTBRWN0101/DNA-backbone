#DNA contains the bases A, C, G and T. RNA contains U instead of T. 
#This code generates RNA from DNA by substituting U for T in the DNA code.

dna_sequence = input('Please enter your dna sequence').upper()

if not all(base in 'ATCG' for base in dna_sequence):
      print("please enter valid dna sequence")
elif len(dna_sequence) > 1000:
      print("sequence is too long. Please enter valid sequence.")
else:
      rna_sequence = dna_sequence.replace("T", "U")
      print(rna_sequence)