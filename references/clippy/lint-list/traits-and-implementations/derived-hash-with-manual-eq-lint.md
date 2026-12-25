# `clippy::derived_hash_with_manual_eq` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: pre 1.29.0.

Message: deriving `Hash` but implementing `PartialEq` explicitly

## What it does

Lints against manual `PartialEq` implementations for types with a derived `Hash`
implementation.

## Why is this bad?

The implementation of these traits must agree (for
example for use with `HashMap`) so it’s probably a bad idea to use a
default-generated `Hash` implementation with an explicitly defined
`PartialEq`. In particular, the following must hold for any type:

```text
k1 == k2 ⇒ hash(k1) == hash(k2)
```

## Example

```rust,ignore
#[derive(Hash)]
struct Foo;

impl PartialEq for Foo {
    ...
}
```

## Past names

- `clippy::derive_hash_xor_eq`

Source: [`derive/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/derive/mod.rs#L95).
