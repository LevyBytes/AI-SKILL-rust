# `std::cmp::max_by` and `max_by_key`

## `max_by`

```rust
#[must_use]
pub fn max_by<T, F: FnOnce(&T, &T) -> Ordering>(v1: T, v2: T, compare: F) -> T
```

`std::cmp::max_by`, also `core::cmp::max_by`. Stable since 1.53.0; const is nightly-only: `const_cmp`.

Returns the maximum of two values with respect to the specified comparison function.

Returns the second argument if the comparison determines them to be equal.

The parameter order is preserved when calling the `compare` function, i.e. `v1` is
always passed as the first argument and `v2` as the second.

### Examples

```rust
use std::cmp;

let abs_cmp = |x: &i32, y: &i32| x.abs().cmp(&y.abs());

let result = cmp::max_by(3, -2, abs_cmp) ;
assert_eq!(result, 3);

let result = cmp::max_by(1, -2, abs_cmp);
assert_eq!(result, -2);

let result = cmp::max_by(1, -1, abs_cmp);
assert_eq!(result, -1);
```

## `max_by_key`

```rust
#[must_use]
pub fn max_by_key<T, F, K>(v1: T, v2: T, f: F) -> T
where
    F: FnMut(&T) -> K,
    K: Ord,
```

`std::cmp::max_by_key`, also `core::cmp::max_by_key`. Stable since 1.53.0; const is nightly-only: `const_cmp`.

Returns the element that gives the maximum value from the specified function.

Returns the second argument if the comparison determines them to be equal.

### Examples

```rust
use std::cmp;

let result = cmp::max_by_key(3, -2, |x: &i32| x.abs());
assert_eq!(result, 3);

let result = cmp::max_by_key(1, -2, |x: &i32| x.abs());
assert_eq!(result, -2);

let result = cmp::max_by_key(1, -1, |x: &i32| x.abs());
assert_eq!(result, -1);
```

Source: [`cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cmp.rs#L1804).
