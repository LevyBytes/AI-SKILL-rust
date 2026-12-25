# `std::cmp::minmax_by` and `minmax_by_key`

## `minmax_by`

```rust
#[must_use]
pub const fn minmax_by<T, F>(v1: T, v2: T, compare: F) -> [T; 2]
where
    F: FnOnce(&T, &T) -> Ordering,
```

`std::cmp::minmax_by`, also `core::cmp::minmax_by`. Nightly-only: `cmp_minmax`; const is nightly-only: `const_cmp`.

Returns minimum and maximum values with respect to the specified comparison function.

Returns `[v1, v2]` if the comparison determines them to be equal.

[Argument order of the calls to `compare`](max-by-and-max-by-key-functions.md#max_by).

### Examples

```rust
#![feature(cmp_minmax)]
use std::cmp;

let abs_cmp = |x: &i32, y: &i32| x.abs().cmp(&y.abs());

assert_eq!(cmp::minmax_by(-2, 1, abs_cmp), [1, -2]);
assert_eq!(cmp::minmax_by(-1, 2, abs_cmp), [-1, 2]);
assert_eq!(cmp::minmax_by(-2, 2, abs_cmp), [-2, 2]);

// You can destructure the result using array patterns
let [min, max] = cmp::minmax_by(-42, 17, abs_cmp);
assert_eq!(min, 17);
assert_eq!(max, -42);
```

## `minmax_by_key`

```rust
#[must_use]
pub const fn minmax_by_key<T, F, K>(v1: T, v2: T, f: F) -> [T; 2]
where
    F: FnMut(&T) -> K,
    K: Ord,
```

`std::cmp::minmax_by_key`, also `core::cmp::minmax_by_key`. Nightly-only: `cmp_minmax`; const is nightly-only: `const_cmp`.

Returns minimum and maximum values with respect to the specified key function.

Returns `[v1, v2]` if the comparison determines them to be equal.

### Examples

```rust
#![feature(cmp_minmax)]
use std::cmp;

assert_eq!(cmp::minmax_by_key(-2, 1, |x: &i32| x.abs()), [1, -2]);
assert_eq!(cmp::minmax_by_key(-2, 2, |x: &i32| x.abs()), [-2, 2]);

// You can destructure the result using array patterns
let [min, max] = cmp::minmax_by_key(-42, 17, |x: &i32| x.abs());
assert_eq!(min, 17);
assert_eq!(max, -42);
```

Source: [`cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cmp.rs#L1919).
