from Bio import SeqIO
from Bio.Seq import Seq
from Bio import Entrez, SeqIO
from Bio import ExPASy
from collections import Counter
import os
record= SeqIO.read("data/raw/HBB.fasta","fasta")

print("ID:", record.id)
print("Description:", record.description)
print("Sequence:",record.seq)
print("Length:",len(record.seq))

sequence= record.seq

nucleotide_count={}

for nucleotide in ["A","T","G","C"]:
    nucleotide_count[nucleotide]=sequence.count(nucleotide)

print(nucleotide_count)

gc_content= ((nucleotide_count["G"]+nucleotide_count["C"])/len(sequence))*100

print("GC_content:", gc_content,"%")

valid_nucleotides= set("ATGC")

valid= True

for nucleotide in sequence:
    if nucleotide not in valid_nucleotides:
        valid=False
        print("Unexpected Character",":",nucleotide)

if valid:        
    print("valid sequence")

gb_record = SeqIO.read("data/raw/HBB.gb","genbank")

for feature in gb_record.features:
    if feature.type == "CDS":
        print("CDS location",":", feature.location)
        print("CDS length",":",len(feature.extract(gb_record.seq)))
        
        CDS= feature.extract(gb_record.seq)
        protein= CDS.translate()
        print("CDS",":",CDS)
        print("Protein",":",protein)
        print("Protein length",len(protein))
        
        mature_protein= protein[:-1]
        print("Beta-globin length:",len(mature_protein))
        print("Beta-globin length:",mature_protein)
        
Entrez.email= os.getenv("NCBI_EMAIL","your_email@example.com")

handle = Entrez.efetch(db="protein",
                       id="NP_000509.1",
                       rettype="fasta",
                       retmode="text")

reference_protein = SeqIO.read(handle,"fasta")
handle.close()

print(reference_protein.seq)

print("Sequence Match:",str(mature_protein)==str(reference_protein.seq))

handle=ExPASy.get_sprot_raw("P68871")

uniprot_record = SeqIO.read(handle,"swiss")
handle.close()

print("UniProt ID:",uniprot_record.id)
print("Description:", uniprot_record.description)
print("Protein_length:",len(uniprot_record.seq))

print("Record ID:", uniprot_record.id)
print("Annotations:",uniprot_record.annotations.keys())
print("Number of features:",len(uniprot_record.features))

if uniprot_record.features:
    print("First feature:",uniprot_record.features[0])
    
feature_types=Counter(feature.type for feature in uniprot_record.features)

print(feature_types)

part_prot=["VATIANT","HELIX","BINDING","SITE","MOD_RES"]

for feat_type in part_prot:
    print(f"\n--- {feat_type} ---")
    for feature in uniprot_record.features:
        if feature.type == feat_type:
            start= int(feature.location.start)+1
            end=int(feature.location.end)
            details = feature.qualifiers.get("note","No description")
            
            print(f"Position: {start}-{end}")
            
            print(f"Details:{details}")