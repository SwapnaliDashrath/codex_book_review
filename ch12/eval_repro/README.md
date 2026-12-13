# Screening model evaluation

What it does: compares an 'always negative' baseline with a balanced logistic
regression on a 1-in-100 screening task, and reports accuracy, recall and precision.

Run it: `./run.sh` (Python 3.10+). It makes a virtual environment, installs the
pinned versions in requirements.txt and writes results.json.

Expected: the baseline has about 99% accuracy and 0 recall. Recall is the number
that matters here, because a missed positive is a missed patient.
