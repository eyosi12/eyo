# AuthLog Watch

An offline defensive parser that summarizes failed SSH authentication events from an existing Linux auth log.

## Authorized-use boundary
This tool only reads a local log file supplied by the operator. It does not connect to hosts, scan networks, block addresses, or attempt authentication. Analyze only logs you are authorized to access.

## Run
```bash
python -m authlog_watch sample-auth.log
python -m unittest discover -s tests -v
```
