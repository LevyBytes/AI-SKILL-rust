# `clippy::derive_ord_xor_partial_ord` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: 1.47.0.

Message: deriving `Ord` but implementing `PartialOrd` explicitly

## What it does

Lints against manual `PartialOrd` and `Ord` implementations for types with a derived `Ord`
or `PartialOrd` implementation.

## Why is this bad?

The implementation of these traits must agree (for
example for use with `sort`) so it’s probably a bad idea to use a
default-generated `Ord` implementation with an explicitly defined
`PartialOrd`. In particular, the following must hold for any type
implementing `Ord`:

```text
k1.cmp(&k2) == k1.partial_cmp(&k2).unwrap()
```

## Example

```rust,ignore
#[derive(Ord, PartialEq, Eq)]
struct Foo;

impl PartialOrd for Foo {
    ...
}
```

Use instead:

```rust,ignore
#[derive(PartialEq, Eq)]
struct Foo;

impl PartialOrd for Foo {
    fn partial_cmp(&self, other: &Foo) -> Option<Ordering> {
       Some(self.cmp(other))
    }
}

impl Ord for Foo {
    ...
}
```

or, if you don't need a custom ordering:

```rust,ignore
#[derive(Ord, PartialOrd, PartialEq, Eq)]
struct Foo;
```

Source: [`derive/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/derive/mod.rs#L12).
