import matplotlib.pyplot as plt
import numpy as np


def read_xvg(filename):
    """Reads a GROMACS .xvg file, skipping header/comment lines (# and @)."""
    x_data, y_data = [], []
    with open(filename, 'r') as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith(('#', '@')):
                continue
            parts = line.split()
            x_data.append(float(parts[0]))
            y_data.append(float(parts[1]))
    return np.array(x_data), np.array(y_data)


def plot_rmsd(files_dict, output_file='RMSD_Comparison.png'):
    """Plots comparative Backbone RMSD trajectories from multiple .xvg files."""
    plt.figure(figsize=(10, 5.5), dpi=300)

    colors = ['#1f77b4', '#d62728', '#2ca02c', '#9467bd']

    for idx, (label, filepath) in enumerate(files_dict.items()):
        time, rmsd = read_xvg(filepath)
        # Convert time from ps to ns if values exceed 1000
        if np.max(time) > 1000:
            time = time / 1000.0
        plt.plot(
            time,
            rmsd,
            label=label,
            color=colors[idx % len(colors)],
            linewidth=1.6,
            alpha=0.9,
        )

    plt.title(
        'Backbone RMSD Trajectory Analysis',
        fontsize=14,
        fontweight='bold',
        pad=12,
    )
    plt.xlabel('Time (ns)', fontsize=12, fontweight='bold')
    plt.ylabel('RMSD (nm)', fontsize=12, fontweight='bold')
    plt.xlim(left=0)
    plt.ylim(bottom=0)
    plt.grid(True, linestyle='--', alpha=0.4)
    plt.legend(frameon=True, fontsize=10, loc='best')
    plt.tight_layout()
    plt.savefig(output_file, dpi=300)
    plt.close()
    print(f'Saved RMSD plot to {output_file}')


def plot_rmsf(files_dict, output_file='RMSF_Comparison.png'):
    """Plots comparative C-alpha RMSF residue fluctuations from multiple .xvg files."""
    plt.figure(figsize=(10, 5.5), dpi=300)

    colors = ['#1f77b4', '#d62728', '#2ca02c', '#9467bd']

    for idx, (label, filepath) in enumerate(files_dict.items()):
        residue, rmsf = read_xvg(filepath)
        plt.plot(
            residue,
            rmsf,
            label=label,
            color=colors[idx % len(colors)],
            linewidth=1.5,
            alpha=0.9,
        )

    plt.title(
        'Residue-wise RMSF Profile', fontsize=14, fontweight='bold', pad=12
    )
    plt.xlabel('Residue Number', fontsize=12, fontweight='bold')
    plt.ylabel('RMSF (nm)', fontsize=12, fontweight='bold')
    plt.ylim(bottom=0)
    plt.grid(True, linestyle='--', alpha=0.4)
    plt.legend(frameon=True, fontsize=10, loc='best')
    plt.tight_layout()
    plt.savefig(output_file, dpi=300)
    plt.close()
    print(f'Saved RMSF plot to {output_file}')


if __name__ == '__main__':
    # Example usage with GROMACS .xvg output files
    rmsd_files = {
        'Apo Protein': 'sample_data/apo_rmsd.xvg',
        'Protein-Ligand Complex': 'sample_data/complex_rmsd.xvg',
    }

    rmsf_files = {
        'Apo Protein': 'sample_data/apo_rmsf.xvg',
        'Protein-Ligand Complex': 'sample_data/complex_rmsf.xvg',
    }

   
    plot_rmsd(rmsd_files)
    plot_rmsf(rmsf_files)
