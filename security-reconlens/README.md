# ReconLens

A defensive utility for parsing Nmap XML output into a concise inventory report.

## Authorized-use boundary
ReconLens does not scan, exploit, brute-force, or interact with networks. It only parses an XML file that the operator already has permission to possess and analyze. Use scanning tools only on systems you own or have explicit written authorization to assess.

## Requirements
- Python 3.10+
- No third-party runtime dependencies

## Run
```bash
python -m reconlens report sample.xml
```

## Test
```bash
python -m unittest discover -s tests -v
```
