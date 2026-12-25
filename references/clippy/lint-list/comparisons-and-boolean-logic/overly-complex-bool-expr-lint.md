# `clippy::overly_complex_bool_expr` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: boolean expressions that contain terminals which can be eliminated

## What it does

Checks for boolean expressions that contain terminals that
can be eliminated.

## Why is this bad?

This is most likely a logic bug.

## Known problems

Ignores short circuiting behavior.
Creates a big toll on performance, **only enable sporadically**

## Example

```rust,ignore
// The `b` is unnecessary, the expression is equivalent to `if a`.
if a && b || a { ... }
```

Use instead:

```rust,ignore
if a {}
```

## Past names

- `clippy::logic_bug`

Source: [`booleans.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/booleans.rs#L52).
