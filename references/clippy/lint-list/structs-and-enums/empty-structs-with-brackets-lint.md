# `clippy::empty_structs_with_brackets` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.62.0.

Message: finds struct declarations with empty brackets

## What it does

Finds structs without fields (a so-called "empty struct") that are declared with brackets.

## Why restrict this?

Empty brackets after a struct declaration can be omitted,
and it may be desirable to do so consistently for style.

However, removing the brackets also introduces a public constant named after the struct,
so this is not just a syntactic simplification but an API change, and adding them back
is a *breaking* API change.

## Example

```rust,no_run
struct Cookie {}
struct Biscuit();
```

Use instead:

```rust,no_run
struct Cookie;
struct Biscuit;
```

Source: [`empty_with_brackets.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/empty_with_brackets.rs#L51).
