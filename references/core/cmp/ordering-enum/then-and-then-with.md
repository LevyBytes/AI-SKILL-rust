# `Ordering`: `then` and `then_with`

## `then`

```rust
#[must_use]
pub const fn then(self, other: Ordering) -> Ordering
```

`impl Ordering`. Stable since 1.17.0; const since 1.48.0.

Chains two orderings.

Returns `self` when it's not `Equal`. Otherwise returns `other`.

### Examples

```rust
use std::cmp::Ordering;

let result = Ordering::Equal.then(Ordering::Less);
assert_eq!(result, Ordering::Less);

let result = Ordering::Less.then(Ordering::Equal);
assert_eq!(result, Ordering::Less);

let result = Ordering::Less.then(Ordering::Greater);
assert_eq!(result, Ordering::Less);

let result = Ordering::Equal.then(Ordering::Equal);
assert_eq!(result, Ordering::Equal);

let x: (i64, i64, i64) = (1, 2, 7);
let y: (i64, i64, i64) = (1, 5, 3);
let result = x.0.cmp(&y.0).then(x.1.cmp(&y.1)).then(x.2.cmp(&y.2));

assert_eq!(result, Ordering::Less);
```

## `then_with`

```rust
#[must_use]
pub fn then_with<F>(self, f: F) -> Ordering
where
    F: FnOnce() -> Ordering,
```

`impl Ordering`. Stable since 1.17.0; const is nightly-only: `const_cmp`.

Chains the ordering with the given function.

Returns `self` when it's not `Equal`. Otherwise calls `f` and returns
the result.

### Examples

```rust
use std::cmp::Ordering;

let result = Ordering::Equal.then_with(|| Ordering::Less);
assert_eq!(result, Ordering::Less);

let result = Ordering::Less.then_with(|| Ordering::Equal);
assert_eq!(result, Ordering::Less);

let result = Ordering::Less.then_with(|| Ordering::Greater);
assert_eq!(result, Ordering::Less);

let result = Ordering::Equal.then_with(|| Ordering::Equal);
assert_eq!(result, Ordering::Equal);

let x: (i64, i64, i64) = (1, 2, 7);
let y: (i64, i64, i64) = (1, 5, 3);
let result = x.0.cmp(&y.0).then_with(|| x.1.cmp(&y.1)).then_with(|| x.2.cmp(&y.2));

assert_eq!(result, Ordering::Less);
```

Source: [`cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cmp.rs#L629).
