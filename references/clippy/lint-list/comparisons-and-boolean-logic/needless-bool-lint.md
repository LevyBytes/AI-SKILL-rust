# `clippy::needless_bool` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: if-statements with plain booleans in the then- and else-clause, e.g., `if p { true } else { false }`

## What it does

Checks for expressions of the form `if c { true } else { false }` (or vice versa) and suggests using the condition directly.

This also covers the early-return guard form, where a condition returns a
tuple-like based on it.

## Why is this bad?

Redundant code.

## Known problems

Maybe false positives: Sometimes, the two branches are
painstakingly documented (which we, of course, do not detect), so they *may*
have some value. Even then, the documentation can be rewritten to match the
shorter code.

## Example

```rust,no_run
# let x = true;
if x {
    false
} else {
    true
}
# ;
```

Use instead:

```rust,no_run
# let x = true;
!x
# ;
```

Or, for the early-return guard form:

```rust
# fn f(c: bool) -> Result<bool, ()> {
if c {
    return Ok(true);
}
Ok(false)
# }
```

Use instead:

```rust
# fn f(c: bool) -> Result<bool, ()> {
Ok(c)
# }
```

Source: [`needless_bool.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/needless_bool.rs#L16).
