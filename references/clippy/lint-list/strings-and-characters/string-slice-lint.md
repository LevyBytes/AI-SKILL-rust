# `clippy::string_slice` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.58.0.

Message: slicing a string

## What it does

Checks for slice operations on strings

## Why restrict this?

UTF-8 characters span multiple bytes, and it is easy to inadvertently confuse character
counts and string indices. This may lead to panics, and should warrant some test cases
containing wide UTF-8 characters. This lint is most useful in code that should avoid
panics at all costs.

## Known problems

Probably lots of false positives. If an index comes from a known valid position (e.g.
obtained via `char_indices` over the same string), it is totally OK.

## Example

```rust,should_panic
&"Ölkanne"[1..];
```

Source: [`strings.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/strings.rs#L139).
