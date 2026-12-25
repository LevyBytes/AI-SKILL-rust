# `std::fmt`: `NumBuffer` and `NumBufferTrait`

## `NumBufferTrait` trait

```rust
pub trait NumBufferTrait
```

`core::fmt::NumBufferTrait`. Nightly-only: `fmt_internals`.

Trait used to describe the maximum number of digits in decimal base of the implemented integer.

### `DEFAULT`

```rust
const DEFAULT: Self::Buf
```

Required. Nightly-only: `fmt_internals`.

Used for initializing the `NumberBuffer` value.

### `Buf`

```rust
type Buf: AsRef<[MaybeUninit<u8>]> + AsMut<[MaybeUninit<u8>]>
```

Required. Nightly-only: `fmt_internals`.

The actual underlying type.

## `NumBuffer` struct

```rust
pub struct NumBuffer<T: NumBufferTrait> { /* private fields */ }
```

`std::fmt::NumBuffer`, also `core::fmt::NumBuffer`. Stable since 1.98.0.

Memory for formatting numbers using [`T::format_into()`](../primitive-types/integer-types/parsing-and-formatting/format-into.md).

This type consists of enough memory to hold the longest decimal string representation
a number of type `T` could have.
It is used only by calling `format_into()`; there is no other way to access its contents.
Its purpose is to allow formatting numbers without involving the dynamic dispatch of the
[`fmt`](display-trait.md) system, which may be more efficient when [`fmt`](display-trait.md) is not otherwise used.

### Examples

```rust
use core::fmt::NumBuffer;

let mut buf = NumBuffer::new();
let n1 = 1972u32;
assert_eq!(n1.format_into(&mut buf), "1972");

// Formatting a negative integer includes the sign.
let mut buf = NumBuffer::new();
let n2 = -1972i32;
assert_eq!(n2.format_into(&mut buf), "-1972");
```

### `new`

```rust
pub const fn new() -> Self
```

`impl<T: NumBufferTrait> NumBuffer<T>`. Stable since 1.98.0; const since 1.98.0.

Initializes internal buffer.

### Trait implementations

```rust
impl<T: NumBufferTrait> Debug for NumBuffer<T>
```

Source: [`num_buffer.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/num_buffer.rs#L5).
