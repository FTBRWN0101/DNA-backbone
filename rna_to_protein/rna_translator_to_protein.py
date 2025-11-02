#RNA to amino acid translator
import cv2

def rna_to_protein_translator():
      #rna_sequence = input("Enter the RNA sequence").upper().strip('\n') #initializes an empty string to store the RNA sequence
      base = 'AUGC'
      #txt_file = cv2.imread(file_path, cv2.IMREAD_COLOR)
      file_path = '/Users/admin/Desktop/Coding//git/rna_to_protein/rosalind_prot.txt'
      with open(file_path, 'r') as file:
            rna_sequence = file.read().upper().strip('\n')
      if not all(base in 'AUGC' for base in rna_sequence):
           print("Error: Invalid characters in sequence. Only A, U, G, C are allowed.")
      else:
            rna_sequence = rna_sequence.replace('\n', '').replace(' ', '')
            codon_map = {
                  'UUU': 'F', 'UUC': 'F',
                  'UUA': 'L', 'UUG': 'L', 'CUU': 'L', 'CUC': 'L', 'CUA': 'L', 'CUG': 'L',
                  'UCU': 'S', 'UCC': 'S', 'UCA': 'S', 'UCG': 'S', 'AGU': 'S', 'AGC': 'S',
                  'UAU': 'Y', 'UAC': 'Y',
                  'UAA': '*', 'UAG': '*', 'UGA': '*', #Stop codons
                  'UGU': 'C', 'UGC': 'C',
                  'UGG': 'W',
                  'CCU': 'P', 'CCC': 'P', 'CCA': 'P', 'CCG': 'P',
                  'CAU': 'H', 'CAC': 'H',
                  'CAA': 'Q', 'CAG': 'Q',
                  'CGU': 'R', 'CGC': 'R', 'CGA': 'R', 'CGG': 'R', 'AGA': 'R', 'AGG': 'R',
                  'AUU': 'I', 'AUC': 'I', 'AUA': 'I',
                  'AUG': 'M',
                  'ACU': 'T', 'ACC': 'T', 'ACA': 'T', 'ACG': 'T',
                  'AAU': 'N', 'AAC': 'N',
                  'AAA': 'K', 'AAG': 'K',
                  'GUU': 'V', 'GUC': 'V', 'GUA': 'V', 'GUG': 'V',
                  'GCU': 'A', 'GCC': 'A', 'GCA': 'A', 'GCG': 'A',
                  'GAU': 'D', 'GAC': 'D',
                  'GAA': 'E', 'GAG': 'E',
                  'GGU': 'G', 'GGC': 'G', 'GGA': 'G', 'GGG': 'G',
                  }
            protein_sequence = ""
            for i in range(0, len(rna_sequence), 3):
                  codon = rna_sequence[i:i+3]
                  protein_sequence += codon_map[codon]
            print(protein_sequence)

def main():
      rna_to_protein_translator()

if __name__ == "__main__":    
      main()


