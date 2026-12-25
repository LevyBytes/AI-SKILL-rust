# Integer types: the smallest value `MIN`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `MIN`

For the signed types:

```rust
pub const MIN: Self
```

For the unsigned types:

```rust
pub const MIN: Self = 0
```

For all these types:

`impl i64`. Stable since 1.43.0.

For `i8`:

The smallest value that can be represented by this integer type
(&minus;2<sup>7</sup>).

For `i16`:

The smallest value that can be represented by this integer type
(&minus;2<sup>15</sup>).

For `i32`:

The smallest value that can be represented by this integer type
(&minus;2<sup>31</sup>).

For `i64`:

The smallest value that can be represented by this integer type
(&minus;2<sup>63</sup>).

For `i128`:

The smallest value that can be represented by this integer type
(&minus;2<sup>127</sup>).

For `isize`:

The smallest value that can be represented by this integer type
(&minus;2<sup>63</sup> on 64-bit targets).

For the unsigned types:

The smallest value that can be represented by this integer type.

### Examples

Examples for [`i8`, `i16`, `i32`, `i64`, `i128`, `isize`, `u8`, `u16`, `u32`, `u64`, `u128` and `usize`](min-examples.md).

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1397), [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs), [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L483).
