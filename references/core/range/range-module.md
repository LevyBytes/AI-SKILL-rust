# `std::range` module: the ranges that replace those of `std::ops`

Module `std::range`, also `core::range`. Stable since 1.95.0.

## Replacement range types

The types within this module are meant to replace the legacy `Range`,
`RangeInclusive`, `RangeToInclusive` and `RangeFrom` types in a future edition.

```rust
use core::range::{Range, RangeFrom, RangeInclusive, RangeToInclusive};

let arr = [0, 1, 2, 3, 4];
assert_eq!(arr[                        ..   ], [0, 1, 2, 3, 4]);
assert_eq!(arr[                        .. 3 ], [0, 1, 2      ]);
assert_eq!(arr[RangeToInclusive::from( ..=3)], [0, 1, 2, 3   ]);
assert_eq!(arr[       RangeFrom::from(1..  )], [   1, 2, 3, 4]);
assert_eq!(arr[           Range::from(1..3 )], [   1, 2      ]);
assert_eq!(arr[  RangeInclusive::from(1..=3)], [   1, 2, 3   ]);
```

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/range.rs).
