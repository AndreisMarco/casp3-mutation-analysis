from pymol import cmd

aa_dict = {
    'ALA': 'A', 'CYS': 'C', 'ASP': 'D', 'GLU': 'E',
    'PHE': 'F', 'GLY': 'G', 'HIS': 'H', 'ILE': 'I',
    'LYS': 'K', 'LEU': 'L', 'MET': 'M', 'ASN': 'N',
    'PRO': 'P', 'GLN': 'Q', 'ARG': 'R', 'SER': 'S',
    'THR': 'T', 'VAL': 'V', 'TRP': 'W', 'TYR': 'Y',
    'SEC': 'U', 'PYL': 'O', 'ASX': 'B', 'GLX': 'Z',
    'XLE': 'J', 'UNK': 'X'
}

def export_selection_to_poslists(selection_name):
    if selection_name not in cmd.get_names('selections'):
        print(f"Selection '{selection_name}' not found.")
        return

    model = cmd.get_model(selection_name)
    chain_residues = {}

    for atom in model.atom:
        resn = atom.resn
        chain = atom.chain
        resi = atom.resi
        try:
            resi_int = int(resi)
        except ValueError:
            continue

        key = (resn, chain, resi_int)
        if chain not in chain_residues:
            chain_residues[chain] = set()
        chain_residues[chain].add(key)

    for chain, residues in chain_residues.items():
        sorted_residues = sorted(residues, key=lambda x: x[2])
        postlist = []
        for resn, ch, resi in sorted_residues:
            aa = aa_dict.get(resn.upper(), 'X')
            postlist.append(f"{aa}{ch}{resi}")

        filename = f"poslist_{chain}.txt"
        with open(filename, "w") as f:
            f.write("\n".join(postlist))
        print(f"Wrote {len(postlist)} residues to {filename}")

# Expose it to PyMOL so it can be called from the command line
cmd.extend("export_selection_to_poslists", export_selection_to_postlists)

