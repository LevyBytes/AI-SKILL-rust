# `clippy::nonminimal_bool` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: boolean expressions that can be written more concisely

## What it does

Checks for boolean expressions that can be written more
concisely.

## Why is this bad?

Readability of boolean expressions suffers from
unnecessary duplication.

## Known problems

Ignores short circuiting behavior of `||` and
`&&`. Ignores `|`, `&` and `^`.

Creates a big toll on performance, **only enable sporadically**

## Example

```rust,ignore
if a && true {}
if !(a == b) {}
```

Use instead:

```rust,ignore
if a {}
if a != b {}
```

Source: [`booleans.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/booleans.rs#L20).
