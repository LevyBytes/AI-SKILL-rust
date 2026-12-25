# `PartialOrd`: the order that `#[derive]` produces

## Derivable

This trait can be used with `#[derive]`.

When `derive`d on structs, it will produce a
[lexicographic](https://en.wikipedia.org/wiki/Lexicographic_order) ordering based on the
top-to-bottom declaration order of the struct's members.

When `derive`d on enums, variants are primarily ordered by their discriminants. Secondarily,
they are ordered by their fields. By default, the discriminant is smallest for variants at the
top, and largest for variants at the bottom. Here's an example:

```rust
#[derive(PartialEq, PartialOrd)]
enum E {
    Top,
    Bottom,
}

assert!(E::Top < E::Bottom);
```

However, manually setting the discriminants can override this default behavior:

```rust
#[derive(PartialEq, PartialOrd)]
enum E {
    Top = 2,
    Bottom = 1,
}

assert!(E::Bottom < E::Top);
```

## `PartialOrd` derive macro

```rust
#[derive(PartialOrd)]
```

`core::cmp::PartialOrd`. Stable since 1.38.0.

Derive macro generating an impl of the trait [`PartialOrd`](partial-ord-trait-and-corollaries.md).
The behavior of this macro is described in detail [here](#derivable).

Source: [`cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cmp.rs#L1458).
