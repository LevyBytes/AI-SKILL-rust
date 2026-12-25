# Integer types: the largest value `MAX`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `MAX`

```rust
pub const MAX: Self
```

`impl i64`. Stable since 1.43.0.

For `i8`:

The largest value that can be represented by this integer type
(2<sup>7</sup> &minus; 1).

For `i16`:

The largest value that can be represented by this integer type
(2<sup>15</sup> &minus; 1).

For `i32`:

The largest value that can be represented by this integer type
(2<sup>31</sup> &minus; 1).

For `i64`:

The largest value that can be represented by this integer type
(2<sup>63</sup> &minus; 1).

For `i128`:

The largest value that can be represented by this integer type
(2<sup>127</sup> &minus; 1).

For `isize`:

The largest value that can be represented by this integer type
(2<sup>63</sup> &minus; 1 on 64-bit targets).

For `u8`:

The largest value that can be represented by this integer type
(2<sup>8</sup> &minus; 1).

For `u16`:

The largest value that can be represented by this integer type
(2<sup>16</sup> &minus; 1).

For `u32`:

The largest value that can be represented by this integer type
(2<sup>32</sup> &minus; 1).

For `u64`:

The largest value that can be represented by this integer type
(2<sup>64</sup> &minus; 1).

For `u128`:

The largest value that can be represented by this integer type
(2<sup>128</sup> &minus; 1).

For `usize`:

The largest value that can be represented by this integer type
(2<sup>64</sup> &minus; 1 on 64-bit targets).

### Examples

Examples for [`i8`, `i16`, `i32`, `i64`, `i128`, `isize`, `u8`, `u16`, `u32`, `u64`, `u128` and `usize`](max-examples.md).

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1397), [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs), [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L483).
