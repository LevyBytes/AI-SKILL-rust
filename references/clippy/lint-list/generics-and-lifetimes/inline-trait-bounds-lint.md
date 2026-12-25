# `clippy::inline_trait_bounds` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.97.0.

Message: enforce that `where` bounds are used for all trait bounds

## What it does

Enforce that `where` bounds are used for all trait bounds.

## Why restrict this?

Enforce a single style throughout a codebase.
Avoid uncertainty about whether a bound should be inline
or out-of-line (i.e. a where bound).
Avoid complex inline bounds, which could make a function declaration more difficult to read.

## Known limitations

Only lints functions and method declararions. Bounds on structs, enums,
and impl blocks are not yet covered.

## Example

```rust,no_run
fn foo<T: Clone>() {}
```

Use instead:

```rust,no_run
fn foo<T>() where T: Clone {}
```

Source: [`inline_trait_bounds.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/inline_trait_bounds.rs#L11).
