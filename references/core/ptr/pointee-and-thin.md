# `std::ptr`: `Pointee` and `Thin`

## `Pointee` trait

```rust
pub trait Pointee: PointeeSized
```

`std::ptr::Pointee`, also `core::ptr::Pointee`. Nightly-only: `ptr_metadata`.

Provides the pointer metadata type of any pointed-to type.

### Pointer metadata

Raw pointer types and reference types in Rust can be thought of as made of two parts:
a data pointer that contains the memory address of the value, and some metadata.

For statically-sized types (that implement the `Sized` traits)
as well as for `extern` types,
pointers are said to be “thin”: metadata is zero-sized and its type is `()`.

Pointers to [dynamically-sized types](../../unsafe-rust/data-layout/dynamically-sized-types-dsts.md#dynamically-sized-types-dsts) are said to be “wide” or “fat”,
they have non-zero-sized metadata:

* For structs whose last field is a DST, metadata is the metadata for the last field
* For the `str` type, metadata is the length in bytes as `usize`
* For slice types like `[T]`, metadata is the length in items as `usize`
* For trait objects like `dyn SomeTrait`, metadata is [`DynMetadata<Self>`](dyn-metadata-struct.md)
  (e.g. `DynMetadata<dyn SomeTrait>`)

In the future, the Rust language may gain new kinds of types
that have different pointer metadata.

### The `Pointee` trait

The point of this trait is its `Metadata` associated type,
which is `()` or `usize` or `DynMetadata<_>` as described above.
It is automatically implemented for every type.
It can be assumed to be implemented in a generic context, even without a corresponding bound.

### Usage

Raw pointers can be decomposed into the data pointer and metadata components
with their [`to_raw_parts`](../primitive-types/pointer-type/casting/to-raw-parts.md) method.

Alternatively, metadata alone can be extracted with the [`metadata`](from-raw-parts-and-metadata.md#metadata) function.
A reference can be passed to [`metadata`](from-raw-parts-and-metadata.md#metadata) and implicitly coerced.

A (possibly-wide) pointer can be put back together from its data pointer and metadata
with [`from_raw_parts`](from-raw-parts-and-metadata.md#from_raw_parts) or [`from_raw_parts_mut`](from-raw-parts-and-metadata.md#from_raw_parts_mut).

### `Metadata`

```rust
type Metadata: Debug + Copy + Send + Sync + Ord + Hash + Unpin + Freeze
```

Required. Nightly-only: `ptr_metadata`.

The type for metadata in pointers and references to `Self`.

## `Thin` trait alias

```rust
pub trait Thin = Pointee<Metadata = ()> + PointeeSized;
```

`std::ptr::Thin`, also `core::ptr::Thin`. Nightly-only: `ptr_metadata`.

Pointers to types implementing this trait alias are “thin”.

This includes statically-`Sized` types and `extern` types.

### Example

```rust
#![feature(ptr_metadata)]

fn this_never_panics<T: std::ptr::Thin>() {
    assert_eq!(size_of::<&T>(), size_of::<usize>())
}
```

Source: [`metadata.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/metadata.rs#L59).
