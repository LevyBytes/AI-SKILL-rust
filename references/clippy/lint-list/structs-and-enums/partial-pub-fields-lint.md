# `clippy::partial_pub_fields` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.66.0.

Message: partial fields of a struct are public

## What it does

Checks whether some but not all fields of a `struct` are public.

Either make all fields of a type public, or make none of them public

## Why restrict this?

Most types should either be:

* Abstract data types: complex objects with opaque implementation which guard
  interior invariants and expose intentionally limited API to the outside world.
* Data: relatively simple objects which group a bunch of related attributes together,
  but have no invariants.

## Example

```rust,no_run
pub struct Color {
    pub r: u8,
    pub g: u8,
    b: u8,
}
```

Use instead:

```rust,no_run
pub struct Color {
    pub r: u8,
    pub g: u8,
    pub b: u8,
}
```

Source: [`partial_pub_fields.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/partial_pub_fields.rs#L5).
