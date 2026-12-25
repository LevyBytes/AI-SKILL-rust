# `clippy::mixed_attributes_style` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.78.0.

Message: item has both inner and outer attributes

## What it does

Checks for items that have the same kind of attributes with mixed styles (inner/outer).

## Why is this bad?

Having both style of said attributes makes it more complicated to read code.

## Known problems

This lint currently has false-negatives when mixing same attributes
but they have different path symbols, for example:

```rust,ignore
#[custom_attribute]
pub fn foo() {
    #![my_crate::custom_attribute]
}
```

## Example

```rust,no_run
#[cfg(linux)]
pub fn foo() {
    #![cfg(windows)]
}
```

Use instead:

```rust,no_run
#[cfg(linux)]
#[cfg(windows)]
pub fn foo() {
}
```

Source: [`attrs/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/attrs/mod.rs#L270).
