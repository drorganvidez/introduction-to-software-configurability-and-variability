# Appendix A. Propositional logic and SAT

`cnf.py` builds the 38 clauses of the task manager that appear in the table of the appendix and counts by brute force the assignments that satisfy them. It goes through 2^20 assignments, takes a few seconds and must print 288, the same figure that flamapy gives. It needs no dependencies.

```
python cnf.py
```
