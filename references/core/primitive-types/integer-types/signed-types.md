# The signed integer types `i8` to `isize`

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

## Primitive type `i64`

For `i8`:

Primitive type `i8`.

Stable since 1.0.0.

The 8-bit signed integer type.

For `i16`:

Primitive type `i16`.

Stable since 1.0.0.

The 16-bit signed integer type.

For `i32`:

Primitive type `i32`.

Stable since 1.0.0.

The 32-bit signed integer type.

For `i64`:

Primitive type `i64`.

Stable since 1.0.0.

The 64-bit signed integer type.

For `isize`:

Primitive type `isize`.

Stable since 1.0.0.

The pointer-sized signed integer type.

The size of this primitive is how many bytes it takes to reference any
location in memory. For example, on a 32 bit target, this is 4 bytes
and on a 64 bit target, this is 8 bytes.

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1397), [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs), [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L483).
