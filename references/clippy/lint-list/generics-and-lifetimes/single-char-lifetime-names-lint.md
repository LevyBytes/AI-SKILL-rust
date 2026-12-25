# `clippy::single_char_lifetime_names` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.60.0.

Message: warns against single-character lifetime names

## What it does

Checks for lifetimes with names which are one character
long.

## Why restrict this?

A single character is likely not enough to express the
purpose of a lifetime. Using a longer name can make code
easier to understand.

## Known problems

Rust programmers and learning resources tend to use single
character lifetimes, so this lint is at odds with the
ecosystem at large. In addition, the lifetime's purpose may
be obvious or, rarely, expressible in one character.

## Example

```rust,no_run
struct DiagnosticCtx<'a> {
    source: &'a str,
}
```

Use instead:

```rust,no_run
struct DiagnosticCtx<'src> {
    source: &'src str,
}
```

Source: [`single_char_lifetime_names.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/single_char_lifetime_names.rs#L5).
