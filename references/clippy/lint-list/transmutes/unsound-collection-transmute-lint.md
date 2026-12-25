# `clippy::unsound_collection_transmute` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: 1.40.0.

Message: transmute between collections of layout-incompatible types

## What it does

Checks for transmutes between collections whose
types have different ABI, size or alignment.

## Why is this bad?

This is undefined behavior.

## Known problems

Currently, we cannot know whether a type is a
collection, so we just lint the ones that come with `std`.

## Example

```rust,no_run
// different size, therefore likely out-of-bounds memory access
// You absolutely do not want this in your code!
unsafe {
    std::mem::transmute::<_, Vec<u32>>(vec![2_u16])
};
```

You must always iterate, map and collect the values:

```rust,no_run
vec![2_u16].into_iter().map(u32::from).collect::<Vec<_>>();
```

Source: [`transmute/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/transmute/mod.rs#L397).
