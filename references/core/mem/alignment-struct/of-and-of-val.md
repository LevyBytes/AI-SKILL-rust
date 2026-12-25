# `Alignment`: `of` and `of_val`

## `of`

```rust
#[must_use]
pub const fn of<T>() -> Self
```

`impl Alignment`. Nightly-only: `ptr_alignment_type`.

Returns the alignment for a type.

This provides the same numerical value as [`align_of`](../align-of-and-align-of-val.md#align_of),
but in an `Alignment` instead of a `usize`.

## `of_val`

```rust
#[must_use]
pub const fn of_val<T: MetaSized>(val: &T) -> Self
```

`impl Alignment`. Nightly-only: `ptr_alignment_type`.

Returns the [ABI](https://en.wikipedia.org/wiki/Application_binary_interface)-required minimum alignment of the type of the value that `val` points to.

This function is identical to [`Alignment::of::<T>()`](#of) whenever
[`T: Sized`](../../marker/sized-meta-sized-and-pointee-sized-traits.md),
but also supports determining the alignment required by a `dyn Trait` value, which is the
alignment of the underlying concrete type.

This provides the same numerical value as [`align_of_val`](../align-of-and-align-of-val.md#align_of_val),
but in an `Alignment` instead of a `usize`.

### Examples

```rust
#![feature(ptr_alignment_type)]
use std::mem::Alignment;

assert_eq!(Alignment::of_val(&5i32).as_usize(), 4);
```

(Caution: [it is not guaranteed](../../../language/type-system/type-layout/primitive-data-layout.md) that the alignment of `i32` is `4`;
that is, the above assertion does not pass on all platforms.)

`dyn` types may have different alignments for different values;
`Alignment::of_val()` can be used to learn those alignments:

```rust
#![feature(ptr_alignment_type)]
use std::mem::Alignment;

let a: &dyn ToString = &1234u16;
let b: &dyn ToString = &String::from("abcd");

assert_eq!(Alignment::of_val(a), Alignment::of::<u16>());
assert_eq!(Alignment::of_val(b), Alignment::of::<String>());
```

Source: [`alignment.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/alignment.rs#L55).
