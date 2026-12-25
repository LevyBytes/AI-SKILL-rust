# `Literal`: conversion from and to text with `FromStr` and `Display`

## `FromStr` for `Literal`

```rust
impl FromStr for Literal
```

Stable since 1.54.0.

Parse a single literal from its stringified representation.

In order to parse successfully, the input string must not contain anything
but the literal token. Specifically, it must not contain whitespace or
comments in addition to the literal.

The resulting literal token will have a `Span::call_site()` span.

NOTE: some errors may cause panics instead of returning `LexError`. We
reserve the right to change these errors into `LexError`s later.

## `Display` for `Literal`

```rust
impl Display for Literal
```

Stable since 1.29.0.

Prints the literal as a string that should be losslessly convertible
back into the same literal (except for possible rounding for floating point literals).

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L1853).
