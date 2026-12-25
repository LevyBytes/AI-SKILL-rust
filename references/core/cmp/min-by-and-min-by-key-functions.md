# `std::cmp::min_by` and `min_by_key`

## `min_by`

```rust
#[must_use]
pub fn min_by<T, F: FnOnce(&T, &T) -> Ordering>(v1: T, v2: T, compare: F) -> T
```

`std::cmp::min_by`, also `core::cmp::min_by`. Stable since 1.53.0; const is nightly-only: `const_cmp`.

Returns the minimum of two values with respect to the specified comparison function.

Returns the first argument if the comparison determines them to be equal.

[Argument order of the calls to `compare`](max-by-and-max-by-key-functions.md#max_by).

### Examples

```rust
use std::cmp;

let abs_cmp = |x: &i32, y: &i32| x.abs().cmp(&y.abs());

let result = cmp::min_by(2, -1, abs_cmp);
assert_eq!(result, -1);

let result = cmp::min_by(2, -3, abs_cmp);
assert_eq!(result, 2);

let result = cmp::min_by(1, -1, abs_cmp);
assert_eq!(result, 1);
```

## `min_by_key`

```rust
#[must_use]
pub fn min_by_key<T, F, K>(v1: T, v2: T, f: F) -> T
where
    F: FnMut(&T) -> K,
    K: Ord,
```

`std::cmp::min_by_key`, also `core::cmp::min_by_key`. Stable since 1.53.0; const is nightly-only: `const_cmp`.

Returns the element that gives the minimum value from the specified function.

Returns the first argument if the comparison determines them to be equal.

### Examples

```rust
use std::cmp;

let result = cmp::min_by_key(2, -1, |x: &i32| x.abs());
assert_eq!(result, -1);

let result = cmp::min_by_key(2, -3, |x: &i32| x.abs());
assert_eq!(result, 2);

let result = cmp::min_by_key(1, -1, |x: &i32| x.abs());
assert_eq!(result, 1);
```

Source: [`cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cmp.rs#L1697).
