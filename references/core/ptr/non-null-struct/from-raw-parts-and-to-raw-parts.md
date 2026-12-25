# `NonNull`: `from_raw_parts` and `to_raw_parts`

## `from_raw_parts`

```rust
pub const fn from_raw_parts(
    data_pointer: NonNull<impl Thin>,
    metadata: <T as Pointee>::Metadata,
) -> NonNull<T>
```

`impl<T: PointeeSized> NonNull<T>`. Nightly-only: `ptr_metadata`.

Performs the same functionality as [`std::ptr::from_raw_parts`](../from-raw-parts-and-metadata.md#from_raw_parts), except that a
`NonNull` pointer is returned, as opposed to a raw `*const` pointer.

See the documentation of [`std::ptr::from_raw_parts`](../from-raw-parts-and-metadata.md#from_raw_parts) for more details.

## `to_raw_parts`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_raw_parts(self) -> (NonNull<()>, <T as Pointee>::Metadata)
```

`impl<T: PointeeSized> NonNull<T>`. Nightly-only: `ptr_metadata`.

Decompose a (possibly wide) pointer into its data pointer and metadata components.

The pointer can be later reconstructed with [`NonNull::from_raw_parts`](#from_raw_parts).

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L314).
