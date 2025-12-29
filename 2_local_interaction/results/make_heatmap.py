import argparse
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

# Argument parser
parser = argparse.ArgumentParser(description="Plot mutation energy heatmap from FoldX results.")
parser.add_argument("--csv_path", type=str, required=True, help="Path to the CSV file with energy data.")
parser.add_argument("--figsize", type=float, nargs=2, default=[12, 12], help="Figure size as two floats: width height.")

args = parser.parse_args()

# Load the CSV
df = pd.read_csv(args.csv_path)

# Extract mutation energy matrix
mutation_matrix = df.iloc[:, 3:]  # Assuming mutation energies start from 5th column
mutation_matrix.index = df.apply(lambda row: f"{row['WT residue type']}{row['chain ID']}{row['Residue #']}", axis=1)

# Transpose matrix
energy_df = mutation_matrix.T

# Get the chain ID sequence to detect changes
chain_ids = df["chain ID"]
chain_labels = df.apply(lambda row: f"{row['WT residue type']}{row['chain ID']}{row['Residue #']}", axis=1).tolist()

# Identify positions where the chain ID changes
chain_change_positions = [
    i for i in range(1, len(chain_ids)) if chain_ids.iloc[i] != chain_ids.iloc[i - 1]
]

# Create custom colormap: blue → green → red
#bright_cmap = LinearSegmentedColormap.from_list("bright_blue_green_red", ["blue", "yellow", "red"])
bright_cmap = plt.cm.jet  # or plt.cm.rainbow

# Plot
plt.figure(figsize=tuple(args.figsize))
ax = sns.heatmap(
    energy_df,
    cmap=bright_cmap,
    center=0,
    annot=False,
    cbar=True,
    vmin=-5,
    vmax=5
)
plt.xticks(fontsize=14)
plt.yticks(fontsize=14)

# Add vertical black lines at chain changes
for pos in chain_change_positions:
    ax.axvline(x=pos, color='black', linewidth=1)

# Set labels
ax.set_xlabel("")
cbar = ax.collections[0].colorbar
cbar.set_label("FoldX ΔΔG (kcal/mol)", fontsize=18)
cbar.ax.tick_params(labelsize=14)

# Save figure
plt.tight_layout()
plt.savefig("heatmap.pdf", dpi=300)
plt.close()
