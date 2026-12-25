# `Wrapping` integers: range and size with `MIN`, `MAX` and `BITS`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `MIN`

```rust
pub const MIN: Self
```

`impl Wrapping<i64>`. Nightly-only: `wrapping_int_impl`.

Returns the smallest value that can be represented by this integer type.

### Examples

Basic usage:

```rust
#![feature(wrapping_int_impl)]
use std::num::Wrapping;

assert_eq!(<Wrapping<i64>>::MIN, Wrapping(i64::MIN));
```

## `MAX`

```rust
pub const MAX: Self
```

`impl Wrapping<i64>`. Nightly-only: `wrapping_int_impl`.

Returns the largest value that can be represented by this integer type.

### Examples

Basic usage:

```rust
#![feature(wrapping_int_impl)]
use std::num::Wrapping;

assert_eq!(<Wrapping<i64>>::MAX, Wrapping(i64::MAX));
```

## `BITS`

```rust
pub const BITS: u32 = i64::BITS
```

`impl Wrapping<i64>`. Nightly-only: `wrapping_int_impl`.

Returns the size of this integer type in bits.

### Examples

Basic usage:

```rust
#![feature(wrapping_int_impl)]
use std::num::Wrapping;

assert_eq!(<Wrapping<i64>>::BITS, i64::BITS);
```

Source: [`wrapping.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/wrapping.rs#L940).
