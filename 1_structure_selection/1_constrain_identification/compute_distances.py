import time
import argparse

parser = argparse.ArgumentParser(description="PyMOL script to measure atomic distances and export to CSV.")
parser.add_argument("structure_path", type=str, help="Path to the structure file (.cif or .pdb)")
parser.add_argument("--csv_path", type=str, default="distances.csv", help="Path to output CSV file (default: distances.csv)")
args = parser.parse_args()

from pymol import cmd

# Function to add a delay after each PyMOL command
def run_with_delay(cmd_str, delay=0.05):
    cmd.do(cmd_str)
    time.sleep(delay)

# Load the structure
#run_with_delay('load "/home/marco/DTU/22117_Protein_structure_and_computational_biology/Project/1_structure_selection/CASP88_cleaved_chains_CASP3/pred.rank_0.cif"')

# Load the structure 
run_with_delay(f'load "{args.structure_path}"')

# Split chains
run_with_delay("split_chains")

# Rename chains in the session (without changing the chain identifiers)
run_with_delay("set_name CASP83_clean_A, CASP3")
run_with_delay("color lightblue, CASP3")

run_with_delay("set_name CASP83_clean_B, CASP8_p18")
run_with_delay("color gray60, CASP8_p18")

run_with_delay("set_name CASP83_clean_D, CASP8_p10")
run_with_delay("color gray60, CASP8_p10")

# Create selection for cleavage site
run_with_delay("select cleavage_site, CASP3 and resi 172-175")
run_with_delay("color magenta, cleavage_site")
run_with_delay("show sticks, cleavage_site")
# Color atoms in cleavage_site by element
run_with_delay("color atomic, cleavage_site and not elem C")

# Create selection for active site
run_with_delay("select active_site, CASP8_p18 and resi 360+260+394+317+318+358 or CASP8_p10 and resi 413+411")
run_with_delay("color yellow, active_site")
run_with_delay("show sticks, active_site")
# Color atoms in active_site by element
run_with_delay("color atomic, active_site and not elem C")

# Calculate distances
run_with_delay("distance d1, /CASP3//A/ASP`175/C, /CASP8_p18//B/CYS`360/SG")
run_with_delay("distance d2, /CASP3//A/ASP`175/O, /CASP8_p18//B/CYS`360/N")
run_with_delay("distance d3, /CASP3//A/ASP`175/OD2, /CASP8_p18//B/ARG`260/NH2")
run_with_delay("distance d4, /CASP3//A/ASP`175/OD1, /CASP8_p18//B/ARG`260/NE")
run_with_delay("distance d5, /CASP3//A/ASP`175/OD1, /CASP8_p10//D/ARG`413/NE")
run_with_delay("distance d6, /CASP3//A/ASP`175/OD1, /CASP8_p10//D/ARG`413/NH2")
run_with_delay("distance d7, /CASP3//A/GLU`173/OE1, /CASP8_p10//D/ARG`413/NH1")
run_with_delay("distance d8, /CASP3//A/GLU`173/N, /CASP8_p10//D/ARG`413/O")
run_with_delay("distance d9, /CASP3//A/GLU`173/O, /CASP8_p10//D/ARG`413/N")
run_with_delay("distance d10, /CASP3//A/ASP`175/OD2, /CASP8_p18//B/GLN`358/NE2")
run_with_delay("distance d11, /CASP3//A/ASP`175/O, /CASP8_p18//B/HIS`317/ND1")
run_with_delay("distance d12, /CASP3//A/ASP`175/O, /CASP8_p18//B/GLY`318/N")
run_with_delay("distance d13, /CASP3//A/ASP`175/N, /CASP8_p10//D/SER`411/O")

# Save session
cmd.save("distance_session.pse")

import csv
# Each tuple: (distance name, chain:atom1 label, chain:atom2 label, atom1 selection, atom2 selection)
distances = [
    ("d1", "A:ASP175_C",  "B:CYS360_SG",  "/CASP3//A/ASP`175/C",     "/CASP8_p18//B/CYS`360/SG"),
    ("d2", "A:ASP175_O",  "B:CYS360_N",   "/CASP3//A/ASP`175/O",     "/CASP8_p18//B/CYS`360/N"),
    ("d3", "A:ASP175_OD2","B:ARG260_NH2", "/CASP3//A/ASP`175/OD2",   "/CASP8_p18//B/ARG`260/NH2"),
    ("d4", "A:ASP175_OD1","B:ARG260_NE",  "/CASP3//A/ASP`175/OD1",   "/CASP8_p18//B/ARG`260/NE"),
    ("d5", "A:ASP175_OD1","D:ARG413_NE",  "/CASP3//A/ASP`175/OD1",   "/CASP8_p10//D/ARG`413/NE"),
    ("d6", "A:ASP175_OD1","D:ARG413_NH2", "/CASP3//A/ASP`175/OD1",   "/CASP8_p10//D/ARG`413/NH2"),
    ("d7", "A:GLU173_OE1","D:ARG413_NH1", "/CASP3//A/GLU`173/OE1",   "/CASP8_p10//D/ARG`413/NH1"),
    ("d8", "A:GLU173_N",  "D:ARG413_O",   "/CASP3//A/GLU`173/N",     "/CASP8_p10//D/ARG`413/O"),
    ("d9", "A:GLU173_O",  "D:ARG413_N",   "/CASP3//A/GLU`173/O",     "/CASP8_p10//D/ARG`413/N"),
    ("d10","A:ASP175_OD2","B:GLN358_NE2", "/CASP3//A/ASP`175/OD2",   "/CASP8_p18//B/GLN`358/NE2"),
    ("d11","A:ASP175_O",  "B:HIS317_ND1", "/CASP3//A/ASP`175/O",     "/CASP8_p18//B/HIS`317/ND1"),
    ("d12","A:ASP175_O",  "B:GLY318_N",   "/CASP3//A/ASP`175/O",     "/CASP8_p18//B/GLY`318/N"),
    ("d13","A:ASP175_N",  "D:SER411_O",   "/CASP3//A/ASP`175/N",     "/CASP8_p10//D/SER`411/O"),
]


# Write to CSV
with open(args.csv_path, "w", newline="") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["Distance Name", "Atom 1", "Atom 2", "Distance (Å)"])

    for name, atom1_label, atom2_label, atom1_sel, atom2_sel in distances:
        try:
            d = cmd.get_distance(atom1_sel, atom2_sel)
            writer.writerow([name, atom1_label, atom2_label, f"{d:.2f}"])
        except Exception as e:
            print(f"Error measuring {name}: {e}")
            writer.writerow([name, atom1_label, atom2_label, "Error"])

# Ask user wheter to open the pymol session to inspect the distances
import subprocess
open_session = input("Open the session displaying the distances? [Y/N]").upper()
if open_session == "Y":
     subprocess.run(["pymol", "distance_session.pse"], check=True)
    


