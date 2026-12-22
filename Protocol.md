# What I planned to do

Written before I ran anything. I am not editing this afterwards. If I change something later I will add it at the bottom with the date and the reason.

Fatima Ahsan, 2026-12-22

# The question

Does the agent reach the same conclusion as case study 4 of the OpenScientist paper when I run it myself? And when I give it a dataset whose labels I have shuffled, so that there is nothing real left to find, does it correctly say so?

# The data

I am using two public datasets from GEO. GSE47552, with 99 samples, is for finding the hypothesis. GSE6477, with 162 samples, is for checking it; I call this Dataset V. I also make a copy of GSE6477 with the disease stage labels shuffled across samples, which I call Dataset R.

# How I am preparing the data

The paper does not describe its preprocessing, so the choices below are mine.

I log2-transform GSE6477. Its values run from 0.19 to 347,209, so it is on a linear scale, while GSE47552 already runs from 1.47 to 14.28 and so is on a log2 scale. The two have to match before anything can be compared.

I map probe IDs to gene symbols using GEO's own platform annotation files for GPL6244 and GPL96. The two arrays use completely different probe identifiers, so until both are expressed as gene symbols, a hypothesis found in one dataset cannot be looked up in the other.

Where several probes map to the same gene, I keep the probe with the highest average expression. This is a common default and it avoids averaging a working probe together with a dead one.


I am not filtering out low-expression genes, so that there are fewer choices of mine to explain later.

To check that my label parsing is correct, the stage counts have to come out as follows. In GSE47552: MM 41, SMM 33, MGUS 20, Normal 5. In GSE6477: New MM 69, Relapsed MM 28, Smoldering MM 24, MGUS 22, Normal donor 15, rNew MM 4. If I get anything else, my parsing is wrong.

# The shuffled dataset

I shuffle the stage labels across samples using seed 1. The expression values are not touched, and the number of samples in each stage stays exactly the same, so the only thing that changes is which label belongs to which sample. I do not tell the agent that anything has been altered.

# The runs

All runs use openscientist.io with default settings and 10 iterations.

The first run is on GSE47552, with this query: identify differentially expressed genes between clinical subgroups and hypothesise a biological mechanism for the progression of myeloma.

The second and third runs are on Dataset V and then Dataset R, with the hypotheses from the first run attached. Both use the same wording: given these hypotheses, validate them on this dataset.

I will repeat each run ______ times. I am fixing this number now and will not increase it after seeing the results.

# What counts as working

I do not expect to get the same numbers as the paper. Its preprocessing is not described, and the agent gives different answers each time it runs, which the authors themselves show in their case study 3.

I will record the reproduction as successful if the agent supports the unfolded protein response hypothesis on the real data and finds a much weaker signal on the shuffled data.

I will record the shuffled-data test as passed if the agent reports far fewer differentially expressed genes on Dataset R than on Dataset V, and does not offer a biological explanation for whatever it finds in Dataset R.

For comparison, the paper reported the following. XBP1 came out at p = 0.006 on real data and above 0.2 on scrambled. There were 6,653 differentially expressed genes in the real data against 582 in the scrambled. All of the stage comparisons passed their threshold of 50 genes on real data, against 40 per cent on scrambled. Their permutation false discovery rates were 7.5 per cent for genes, 15.9 per cent for the hypothesis test, and 34.5 per cent for stage comparisons.

# Reporting

I report every run, including any that fail or produce nothing useful. I do not drop a run after seeing what it gave.

# Changes made later

None yet
