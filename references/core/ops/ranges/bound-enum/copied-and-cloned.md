# `Bound`: `copied` and `cloned`

## `copied`

```rust
#[must_use]
pub const fn copied(self) -> Bound<T>
```

`impl<T: Copy> Bound<&T>`. Nightly-only: `bound_copied`.

Map a `Bound<&T>` to a `Bound<T>` by copying the contents of the bound.

### Examples

```rust
#![feature(bound_copied)]

use std::ops::Bound::*;
use std::ops::RangeBounds;

assert_eq!((1..12).start_bound(), Included(&1));
assert_eq!((1..12).start_bound().copied(), Included(1));
```

## `cloned`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub fn cloned(self) -> Bound<T>
where
    T: Clone,
```

`impl<T: Clone> Bound<&T>`. Stable since 1.55.0; const is nightly-only: `const_range`.

Map a `Bound<&T>` to a `Bound<T>` by cloning the contents of the bound.

### Examples

```rust
use std::ops::Bound::*;
use std::ops::RangeBounds;

let a1 = String::from("a");
let (a2, a3, a4) = (a1.clone(), a1.clone(), a1.clone());

assert_eq!(Included(&a1), (a2..).start_bound());
assert_eq!(Included(a3), (a4..).start_bound().cloned());
```

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/range.rs#L794).
