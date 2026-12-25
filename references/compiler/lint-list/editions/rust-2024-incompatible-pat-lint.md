# `rust_2024_incompatible_pat` lint (allowed by default)

The `rust_2024_incompatible_pat` lint
detects patterns whose meaning will change in the Rust 2024 edition.

## Example

```rust,edition2021
#![warn(rust_2024_incompatible_pat)]

if let Some(&a) = &Some(&0u8) {
    let _: u8 = a;
}
if let Some(mut _a) = &mut Some(0u8) {
    _a = 7u8;
}
```

This will produce:

The full example is in [rust-2024-incompatible-pat-lint-example.txt](../../../../assets/compiler/rust-2024-incompatible-pat-lint-example.txt), 41 lines.

## Explanation

In Rust 2024 and above, the `mut` keyword does not reset the pattern binding mode,
and nor do `&` or `&mut` patterns. The lint will suggest code that
has the same meaning in all editions.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#rust-2024-incompatible-pat).
