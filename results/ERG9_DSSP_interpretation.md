# ERG9 Secondary-Structure Analysis (DSSP)

## Input structure
- Protein: Squalene synthase (ERG9)
- Organism: *Saccharomyces cerevisiae* (S288c)
- UniProt accession: P29704
- Structure: AlphaFold monomer model (as identified in the uploaded mmCIF file)
- Chain: A
- Residues analysed: 444
- Method: DSSP annotation supplied in the PDB-REDO mmCIF output (`_dssp_struct_summary`)

## Results

| DSSP code | Assignment | Residues | Percentage |
|---|---|---:|---:|
| H | Alpha helix | 306 | 68.92% |
| G | 3-10 helix | 14 | 3.15% |
| I | Pi helix | 5 | 1.13% |
| P | Polyproline II helix | 9 | 2.03% |
| E | Extended beta strand | 0 | 0.00% |
| B | Isolated beta bridge | 2 | 0.45% |
| T | Turn | 42 | 9.46% |
| S | Bend | 19 | 4.28% |
| . | Loop / other | 47 | 10.59% |

## Interpretation

The largest single assignment is alpha helix (H), covering 306 of 444 residues (68.92%). Additional helical assignments include 3₁₀ helices (G; 14 residues) and pi helices (I; 5 residues). Polyproline II helix (P) assignments account for 9 residues.

DSSP assigned two residues as isolated beta bridges (B), but no extended beta-strand (E) residues. An isolated beta bridge is not equivalent to a continuous beta strand or beta-sheet ladder. Therefore, this output supports a strongly helix-rich secondary-structure assignment and does not show an extended beta-sheet ladder.

Turns (T), bends (S), and loop/other assignments (.) account for the remaining local conformations. These are expected structural categories and should not be interpreted as errors or disordered regions solely from the DSSP labels.

## Biological relevance and limitations

ERG9 encodes squalene synthase, which catalyses the conversion of two farnesyl diphosphate (FPP) molecules to squalene. The DSSP result describes local backbone geometry and hydrogen-bond-based secondary-structure assignments in the supplied predicted model. It does not measure enzyme activity, substrate binding, catalytic efficiency, protein stability, or squalene yield.

The input is identified as an AlphaFold monomer prediction, not an experimentally determined structure. DSSP assigns secondary structure from the coordinates; it does not predict or experimentally validate the protein fold. Interpret these assignments alongside the AlphaFold confidence analysis and published functional evidence.

## Reproducibility

The residue-level assignments and summary counts are provided in:
- `tables/ERG9_DSSP_residue_assignments.csv`
- `tables/ERG9_DSSP_summary.csv`

The chart is provided in:
- `figures/ERG9_DSSP_secondary_structure.png`

## Method references

1. Kabsch W, Sander C. Dictionary of protein secondary structure: pattern recognition of hydrogen-bonded and geometrical features. *Biopolymers*. 1983;22:2577–2637.
2. Hekkelman ML, Salmoral DÁ, Perrakis A, Joosten RP. DSSP 4: FAIR annotation of protein secondary structure. *Protein Science*. 2025;34(8):e70208.
