# `char`: letter case in Unicode

- Open when asking whether a character has a case at all, or which of the three `CharCase` values it has. [`char`: `is_cased`, `is_titlecase` and `case`](is-cased-is-titlecase-and-case.md).
- Open when testing a letter of any script, where a letter without case answers false to both. [`char`: `is_lowercase` and `is_uppercase`](is-lowercase-and-is-uppercase.md).
- Open when implementing the lowercase of a Greek sigma at the end of a word. [`char`: `is_case_ignorable`](is-case-ignorable.md).
- Open when mapping one character to lowercase, or asking why the result is an iterator. [`char`: `to_lowercase`](to-lowercase.md).
- Open when lowercase text comes out wrong because the mapping knows neither the position in the word nor the language. [`char`: `to_lowercase` and Greek sigma, Turkish and Azeri](to-lowercase-notes-on-context-and-locale.md).
- Open when capitalizing the first letter of a word. [`char`: `to_titlecase`](to-titlecase.md).
- Open when choosing between the two for Georgian letters, Serbo-Croatian digraphs or Greek with iota subscript. [`char`: how `to_titlecase` differs from `to_uppercase`](to-titlecase-difference-from-uppercase.md).
- Open when Turkish or Azeri text needs a dotted capital İ and the mapping returns I. [`char`: `to_uppercase` and `to_titlecase` ignore the locale](to-uppercase-and-to-titlecase-notes-on-locale.md).
- Open when mapping one character to uppercase, or asking why a single one such as `ﬅ` turns into two. [`char`: `to_uppercase`](to-uppercase.md).
- Open when comparing characters without regard to case through Unicode case folding. [`char`: `to_casefold_unnormalized`](to-casefold-unnormalized.md).
- Open when a comparison without regard to case treats a Turkish or Azeri I in the wrong way. [`char`: `to_casefold_unnormalized` ignores the locale](to-casefold-unnormalized-note-on-locale.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
