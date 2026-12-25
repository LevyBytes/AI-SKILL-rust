# `std::fmt`: `from_fn` and `FromFn`

## `FromFn` struct

```rust
pub struct FromFn<F>(/* private fields */);
```

`std::fmt::FromFn`, also `core::fmt::FromFn`. Stable since 1.93.0.

Implements [`fmt::Debug`](debug-trait/debug-trait.md) and [`fmt::Display`](display-trait.md) via the provided closure.

Created with [`from_fn`](#from_fn).

### Trait implementations

```rust
impl<F> Debug for FromFn<F> where F: Fn(&mut Formatter<'_>) -> Result
impl<F> Display for FromFn<F> where F: Fn(&mut Formatter<'_>) -> Result
```

## `from_fn`

```rust
#[must_use = "returns a type implementing Debug and Display, which do not have any effects unless they are used"]
pub const fn from_fn<F: Fn(&mut Formatter<'_>) -> Result>(f: F) -> FromFn<F>
```

`std::fmt::from_fn`, also `core::fmt::from_fn`. Stable since 1.93.0; const since 1.95.0.

Creates a type whose [`fmt::Debug`](debug-trait/debug-trait.md) and [`fmt::Display`](display-trait.md) impls are
forwarded to the provided closure.

### Examples

```rust
use std::fmt;

let value = 'a';
assert_eq!(format!("{}", value), "a");
assert_eq!(format!("{:?}", value), "'a'");

let wrapped = fmt::from_fn(|f| write!(f, "{value:?}"));
assert_eq!(format!("{}", wrapped), "'a'");
assert_eq!(format!("{:?}", wrapped), "'a'");
```

Source: [`builders.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/builders.rs#L1427).
