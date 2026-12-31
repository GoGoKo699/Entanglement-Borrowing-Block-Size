# Reproduce the finite checks

Use Python 3.11 or later from the repository root. The script uses the standard library.

~~~sh
python3 verification/check.py
~~~

The [executable checks](check.py) test finite cases. The [proof](../science/proof.md) supplies the general argument. See the [overview](../README.md) for the physical scope.

## Many pairs

[Proof](../science/many-pairs.md) · [Script](check_many_pairs.py)

Checks the full-block withdrawal and prefix affinity inequality at small sizes. The large-deviation and repetition arguments are analytic.

Run with Python 3.11 or later at the repository root, keeping assertions enabled.

```bash
python3 verification/check_many_pairs.py
```

Expected output follows.

```text
Full withdrawals and every finite prefix split passed
```
