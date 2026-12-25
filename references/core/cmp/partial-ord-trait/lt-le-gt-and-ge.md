# `PartialOrd`: `lt`, `le`, `gt` and `ge`

## `lt`

```rust
#[must_use]
fn lt(&self, other: &Rhs) -> bool
```

Provided. Stable since 1.0.0; const is nightly-only: `const_cmp`.

Tests less than (for `self` and `other`) and is used by the `<` operator.

### Examples

```rust
assert_eq!(1.0 < 1.0, false);
assert_eq!(1.0 < 2.0, true);
assert_eq!(2.0 < 1.0, false);
```

## `le`

```rust
#[must_use]
fn le(&self, other: &Rhs) -> bool
```

Provided. Stable since 1.0.0; const is nightly-only: `const_cmp`.

Tests less than or equal to (for `self` and `other`) and is used by the
`<=` operator.

### Examples

```rust
assert_eq!(1.0 <= 1.0, true);
assert_eq!(1.0 <= 2.0, true);
assert_eq!(2.0 <= 1.0, false);
```

## `gt`

```rust
#[must_use]
fn gt(&self, other: &Rhs) -> bool
```

Provided. Stable since 1.0.0; const is nightly-only: `const_cmp`.

Tests greater than (for `self` and `other`) and is used by the `>`
operator.

### Examples

```rust
assert_eq!(1.0 > 1.0, false);
assert_eq!(1.0 > 2.0, false);
assert_eq!(2.0 > 1.0, true);
```

## `ge`

```rust
#[must_use]
fn ge(&self, other: &Rhs) -> bool
```

Provided. Stable since 1.0.0; const is nightly-only: `const_cmp`.

Tests greater than or equal to (for `self` and `other`) and is used by
the `>=` operator.

### Examples

```rust
assert_eq!(1.0 >= 1.0, true);
assert_eq!(1.0 >= 2.0, false);
assert_eq!(2.0 >= 1.0, true);
```

## Examples

```rust
let x: u32 = 0;
let y: u32 = 1;

assert_eq!(x < y, true);
assert_eq!(x.lt(&y), true);
```

Source: [`cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cmp.rs#L1502).
