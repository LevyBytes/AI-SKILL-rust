# `Ord`: `max` and `min`

## `max`

```rust
#[must_use]
fn max(self, other: Self) -> Self
where
    Self: Sized,
```

Provided. Stable since 1.21.0; const is nightly-only: `const_cmp`.

Compares and returns the maximum of two values.

Returns the second argument if the comparison determines them to be equal.

### Examples

```rust
assert_eq!(1.max(2), 2);
assert_eq!(2.max(2), 2);
```

```rust
use std::cmp::Ordering;

#[derive(Eq)]
struct Equal(&'static str);

impl PartialEq for Equal {
    fn eq(&self, other: &Self) -> bool { true }
}
impl PartialOrd for Equal {
    fn partial_cmp(&self, other: &Self) -> Option<Ordering> { Some(Ordering::Equal) }
}
impl Ord for Equal {
    fn cmp(&self, other: &Self) -> Ordering { Ordering::Equal }
}

assert_eq!(Equal("self").max(Equal("other")).0, "other");
```

## `min`

```rust
#[must_use]
fn min(self, other: Self) -> Self
where
    Self: Sized,
```

Provided. Stable since 1.21.0; const is nightly-only: `const_cmp`.

Compares and returns the minimum of two values.

Returns the first argument if the comparison determines them to be equal.

### Examples

```rust
assert_eq!(1.min(2), 1);
assert_eq!(2.min(2), 2);
```

```rust
use std::cmp::Ordering;

#[derive(Eq)]
struct Equal(&'static str);

impl PartialEq for Equal {
    fn eq(&self, other: &Self) -> bool { true }
}
impl PartialOrd for Equal {
    fn partial_cmp(&self, other: &Self) -> Option<Ordering> { Some(Ordering::Equal) }
}
impl Ord for Equal {
    fn cmp(&self, other: &Self) -> Ordering { Ordering::Equal }
}

assert_eq!(Equal("self").min(Equal("other")).0, "self");
```

Source: [`cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cmp.rs#L1097).
