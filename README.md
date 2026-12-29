# MD Simulation Post-Processing & Visualization Pipeline

Automated Python scripts for parsing GROMACS trajectory output files (.xvg) and generating publication-ready, high-resolution (300 DPI) comparative plots for Root Mean Square Deviation (RMSD) and Root Mean Square Fluctuation (RMSF).

✨ Key Features
• Automatic .xvg Parsing: Automatically strips GROMACS metadata headers (# and @ lines) without manual preprocessing.
• Unit Standardization: Detects picosecond (ps) time scales and automatically converts them to nanoseconds (ns).
• Multi-System Comparison: Supports overlaying multiple trajectories (e.g., Apo state vs. Ligand-bound complexes) on a single clean plot.
• Publication Quality: Exports figures at 300 DPI with customizable colorblind-friendly palettes and clean typography.

🛠️ Requirements
• Python 3.8+
• numpy
• matplotlib
Install dependencies using:
bash
pip install numpy matplotlib
Use code with caution.

🚀 Usage
1. Place your GROMACS .xvg output files (generated via gmx rms and gmx rmsf) inside a sample_data/ directory.
2. Update the file paths in the rmsd_files and rmsf_files dictionaries inside plot_md_analysis.py.
3. Run the script:
bash
python plot_md_analysis.py
Use code with caution.

📊 Sample Output
<img width="6600" height="4200" alt="RMSF" src="https://github.com/user-attachments/assets/936eafe3-7fb3-4d61-bc65-fdbdc9d3b0c9" />
<img width="724" height="520" alt="RMSD" src="https://github.com/user-attachments/assets/09a2b33d-6fcf-422f-8825-98fab8871be1" />

🔒 Data Privacy Note
To maintain strict confidentiality for ongoing research collaborations and client projects, only generic post-processing scripts and public benchmark examples are hosted in this repository.
