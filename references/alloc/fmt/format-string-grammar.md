# `std::fmt`: the grammar of format strings

## Syntax

To summarize, here you can find the full grammar of format strings.
The syntax for the formatting language used is drawn from other languages,
so it should not be too alien. Arguments are formatted with Python-like
syntax, meaning that arguments are surrounded by `{}` instead of the C-like
`%`. The actual grammar for the formatting syntax is:

```text
format_string := text [ maybe_format text ] *
maybe_format := '{' '{' | '}' '}' | format
format := '{' [ argument ] [ ':' format_spec ] [ ws ] * '}'
argument := integer | identifier

format_spec := [[fill]align][sign]['#']['0'][width]['.' precision][type]
fill := character
align := '<' | '^' | '>'
sign := '+' | '-'
width := count
precision := count | '*'
type := '?' | 'x?' | 'X?' | 'o' | 'x' | 'X' | 'p' | 'b' | 'e' | 'E'
count := parameter | integer
parameter := argument '$'
```

In the above grammar,

- `text` must not contain any `'{'` or `'}'` characters,
- `ws` is any character for which [`char::is_whitespace`](../../core/primitive-types/char-type/unicode-properties/is-whitespace.md) returns `true`, has no semantic
  meaning and is completely optional,
- `integer` is a decimal integer that may contain leading zeroes and must fit into an `usize` and
- `identifier` is an `IDENTIFIER_OR_KEYWORD` (not an `IDENTIFIER`) as
  defined by the [Rust language
  reference](../../language/lexical-structure/identifiers.md), except
  for a bare `_`.

Source: [`fmt.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/fmt.rs).
