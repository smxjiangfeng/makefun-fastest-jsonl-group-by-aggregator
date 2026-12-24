# fastest JSONL group-by aggregator

Entry for the make.fun bounty: aggregate category counts and amount sums from
JSONL records whose status is exactly `ok`, fastest CPU time wins.

Reads `/input/<id>.in`, writes `/output/<id>.out`, standard library only.

Approach: whole file into one bytes buffer, per-line byte-slice parsing with
fixed positional markers (`,"status":"ok"` and `"amount":`), amounts summed as
integer cents, categories sorted by byte value. No `json` module, no float
arithmetic.
