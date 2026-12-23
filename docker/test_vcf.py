# ==============================================================================
# Project     : rtk_nrtk_tnbc
# File        : docker/test_vcf.py
# Author      : Md Tariqul Islam | Northeastern University
# Affiliation : SCIRED | Ada Forsyth Institute | University of Western Florida |
#               University of Arkansas for Medical Sciences
# ==============================================================================

# Create a test script
import vcf

# Read VCF file
vcf_reader = vcf.Reader(filename='example.vcf')

# Process records
for record in vcf_reader:
    print(record.CHROM, record.POS, record.REF, record.ALT)

