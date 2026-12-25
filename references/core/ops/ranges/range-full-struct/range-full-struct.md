# `std::ops::RangeFull` struct

`std::ops::RangeFull`, also `std::range::RangeFull`, `core::ops::RangeFull`, `core::range::RangeFull`.

```rust
pub struct RangeFull;
```

Stable since 1.0.0.

An unbounded range (`..`).

`RangeFull` is primarily used as a [slicing index](../../../slice/slice-index-trait-and-output.md), its shorthand is `..`.
It cannot serve as an [`Iterator`](../../../iter/iterator-trait/iterator-trait-and-item.md) because it doesn't have a starting point.

## Examples

The `..` syntax is a `RangeFull`:

```rust
assert_eq!(.., std::ops::RangeFull);
```

It does not have an [`IntoIterator`](../../../iter/into-iterator-trait.md) implementation, so you can't use it in
a `for` loop directly. This won't compile:

```rust,compile_fail,E0277
for i in .. {
    // ...
}
```

Used as a [slicing index](../../../slice/slice-index-trait-and-output.md), `RangeFull` produces the full array as a slice.

```rust
let arr = [0, 1, 2, 3, 4];
assert_eq!(arr[ ..  ], [0, 1, 2, 3, 4]); // This is the `RangeFull`
assert_eq!(arr[ .. 3], [0, 1, 2      ]);
assert_eq!(arr[ ..=3], [0, 1, 2, 3   ]);
assert_eq!(arr[1..  ], [   1, 2, 3, 4]);
assert_eq!(arr[1.. 3], [   1, 2      ]);
assert_eq!(arr[1..=3], [   1, 2, 3   ]);
```

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/range.rs#L44).
