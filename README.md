# NP5102_DeepLabCut_Analysis_SJL
Mouse locomotion analysis using the DeepLabCut SuperAnimal TopViewMouse model.

Requirements
- Python
- pandas, numpy, matplotlib, opencv-python, tables
- DeepLabCut-generated H5 file and labeled video
Analysis workflow

Run the following scripts in order from the directory containing the H5 file and labeled video:
1. python prepare_data.py — Extract tracking coordinates.
2. python check_tracking.py — Inspect tracking quality.
3. python behavioral_analysis.py — Calculate distance and speed.
4. python plot_results.py — Visualize movement trajectory and speed.
Results
- Total frames: 2,330
- Frame rate: 30 fps
- Likelihood threshold: 0.6
- Total distance: 8,099.04 px
- Mean speed: 104.32 px/s
- Maximum speed: 369.99 px/s
Distance and speed are expressed in pixel-based units because spatial calibration was not performed.
