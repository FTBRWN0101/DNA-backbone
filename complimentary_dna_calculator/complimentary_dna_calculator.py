#Calculates the complimentary bases for a given dna sequence under 1000bp
dna_sequence = input("Please enter your dna sequence: ").upper()

if not all(base in 'ATCG' for base in dna_sequence):
      print("please enter valid dna sequence")
elif len(dna_sequence) > 1000:
      print("sequence is too long. Please enter valid sequence.")


count = 0
dna_position = 0

while count < 1:
      if dna_position < len(dna_sequence):
            complement_map = str.maketrans("ATCG", "TAGC")
            complementary_dna_sequence = dna_sequence.translate(complement_map)
            dna_position += 1
      final_result = "".join(reversed(complementary_dna_sequence))
      print(final_result)
      count += 1


