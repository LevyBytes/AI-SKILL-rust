# `str`: splitting text

- Open when breaking text into words at any run of Unicode whitespace, without empty parts. [`str`: `split_whitespace`](split-whitespace.md).
- Open when breaking text into words where only ASCII spaces, tabs and line endings separate them. [`str`: `split_ascii_whitespace`](split-ascii-whitespace.md).
- Open when cutting text at a delimiter, set of characters or closure, or asking whether the returned iterator can run backward. [`str`: `split`](split.md).
- Open when `split` returns unexpected empty strings, or when looking for a model with several delimiters or a closure. [`str`: `split` examples](split-examples.md).
- Open when cutting text after each match so that every part keeps its delimiter. [`str`: `split_inclusive`](split-inclusive.md).
- Open when cutting text at a pattern and visiting the last part first. [`str`: `rsplit`](rsplit.md).
- Open when each item ends with the delimiter and no empty part should follow the final one. [`str`: `split_terminator` and `rsplit_terminator`](split-terminator-and-rsplit-terminator.md).
- Open when cutting text into at most `n` parts from the front, with the rest left whole in the last part. [`str`: `splitn`](splitn.md).
- Open when cutting text into at most `n` parts from the back, with the front left whole in the last part. [`str`: `rsplitn`](rsplitn.md).
- Open when dividing text such as `key=value` in two at the first or last delimiter. [`str`: `split_once` and `rsplit_once`](split-once-and-rsplit-once.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
