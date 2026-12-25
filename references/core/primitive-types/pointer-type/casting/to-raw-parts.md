# `pointer`: `to_raw_parts` on `*const T` and `*mut T`

## `to_raw_parts` for `*const T`

```rust
pub const fn to_raw_parts(self) -> (*const (), <T as Pointee>::Metadata)
```

`impl<T: PointeeSized> *const T`. Nightly-only: `ptr_metadata`.

Decompose a (possibly wide) pointer into its data pointer and metadata components.

The pointer can be later reconstructed with [`from_raw_parts`](../../../ptr/from-raw-parts-and-metadata.md#from_raw_parts).

## `to_raw_parts` for `*mut T`

```rust
pub const fn to_raw_parts(self) -> (*mut (), <T as Pointee>::Metadata)
```

`impl<T: PointeeSized> *mut T`. Nightly-only: `ptr_metadata`.

Decompose a (possibly wide) pointer into its data pointer and metadata components.

The pointer can be later reconstructed with [`from_raw_parts_mut`](../../../ptr/from-raw-parts-and-metadata.md#from_raw_parts_mut).

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L234), [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs).
