
# Federal Supplier Network Resilience Graph

## Project Overview
This project models public procurement supply chains as a supplier dependency graph and evaluates system resilience under disruptions.

## Research Problem
How can we identify critical suppliers and optimal substitution paths to improve procurement resilience in public-sector supply networks?

## Methods
- Baseline: Degree centrality + naive substitution heuristic
- Improved: Weighted resilience scoring + graph-based optimization

## Quick Start
pip install -r requirements.txt
python experiments/run_experiment.py
