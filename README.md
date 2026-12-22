
# Reproducing a case study from the OpenScientist paper

I am testing whether the case studies in An open agentic AI co-scientist for clinical and biomedical discovery (Roberts et al., Nature Medicine, 16 Nov 2026, doi:10.1038/s41591-026-04808-6) can be reproduced by someone outside the authors' group.

Fatima Ahsan. Started December 2026. In progress.

# What I found first

Before running anything I checked whether the five case studies could be reproduced at all. Three of the five cannot be.

# Case study	Can it be reproduced?	Why not
1. SEABIRD Alzheimer's biomarkers	No	Needs a data use agreement
2. Survival from plasma proteomics	No	The public data has no follow-up times for 319 of 503 people, and the cohort does not match the 351 people with 33 deaths reported in the paper
3. Tau and lysosomal acidification	Partly	Data is public, but how it was subsetted and preprocessed is not stated
4. Multiple myeloma	Partly — I am doing this one	Data is public and complete, but preprocessing is not stated
5. Suvorexant trial	No	Needs a data use agreement

Exact reproduction is not possible for any of them, because the agent gives different answers each time it runs. The paper shows this itself: ten runs of case study 3 reached the same conclusion but named different genes.

So what I am testing is whether the conclusion holds, not whether the numbers match.

# Case study 4

Two public datasets from GEO: GSE47552 (99 samples) for finding a hypothesis, and GSE6477 (162 samples) for checking it. I also make a copy of the second dataset with the disease labels shuffled, so there is nothing real left to find, and give that to the agent as well without telling it.

If the agent is working properly it should confirm the hypothesis on the real data and reject it on the shuffled data.

Folders
PROTOCOL.md   what I planned to do, committed before I ran anything
code/         fetching the data, preparing it, shuffling, comparing
runs/         every agent run, with its query and output
results/      comparison tables

The data itself is not here. code/01_fetch.py downloads it from GEO.

# Results

Not yet.

A note on AI assistance

I used an AI assistant to help write the data-handling code. The study design, the checks and the conclusions are mine.
