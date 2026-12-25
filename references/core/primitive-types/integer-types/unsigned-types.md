# The unsigned integer types `u8` to `usize`

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

## Primitive type `u64`

For `u8`:

Primitive type `u8`.

Stable since 1.0.0.

The 8-bit unsigned integer type.

For `u16`:

Primitive type `u16`.

Stable since 1.0.0.

The 16-bit unsigned integer type.

For `u32`:

Primitive type `u32`.

Stable since 1.0.0.

The 32-bit unsigned integer type.

For `u64`:

Primitive type `u64`.

Stable since 1.0.0.

The 64-bit unsigned integer type.

For `u128`:

Primitive type `u128`.

Stable since 1.26.0.

The 128-bit unsigned integer type.

Please see [the documentation for `i128`](c-abi-compatibility.md) for information on ABI compatibility.

For `usize`:

Primitive type `usize`.

Stable since 1.0.0.

The pointer-sized unsigned integer type.

The size of this primitive is how many bytes it takes to reference any
location in memory. For example, on a 32 bit target, this is 4 bytes
and on a 64 bit target, this is 8 bytes.

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1439), [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs).
