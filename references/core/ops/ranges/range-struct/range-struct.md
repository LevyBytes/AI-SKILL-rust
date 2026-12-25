# `std::ops::Range` struct

`std::ops::Range`, also `std::range::legacy::Range`, `core::ops::Range`, `core::range::legacy::Range`.

```rust
pub struct Range<Idx> {
    pub start: Idx,
    pub end: Idx,
}
```

Stable since 1.0.0.

A (half-open) range bounded inclusively below and exclusively above
(`start..end`).

The range `start..end` contains all values with `start <= x < end`.
It is empty if `start >= end`.

Note that this type is not suited to represent all possible ranges. For example, `Range<u8>`
cannot represent the range that covers all of `u8`. Use [`(Bound<T>, Bound<T>)`](../bound-enum/bound-enum.md) if you
need a type that can store an arbitrary range.

## Examples

The `start..end` syntax is a `Range`:

```rust
assert_eq!((3..5), std::ops::Range { start: 3, end: 5 });
assert_eq!(3 + 4 + 5, (3..6).sum());
```

```rust
let arr = [0, 1, 2, 3, 4];
assert_eq!(arr[ ..  ], [0, 1, 2, 3, 4]);
assert_eq!(arr[ .. 3], [0, 1, 2      ]);
assert_eq!(arr[ ..=3], [0, 1, 2, 3   ]);
assert_eq!(arr[1..  ], [   1, 2, 3, 4]);
assert_eq!(arr[1.. 3], [   1, 2      ]); // This is a `Range`
assert_eq!(arr[1..=3], [   1, 2, 3   ]);
```

## Fields

- **`start: Idx`**: The lower bound of the range (inclusive).
- **`end: Idx`**: The upper bound of the range (exclusive).

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/range.rs#L86).
