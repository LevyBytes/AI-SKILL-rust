# `std::ptr::DynMetadata` struct

```rust
pub struct DynMetadata<Dyn: PointeeSized> { /* private fields */ }
```

`std::ptr::DynMetadata`, also `core::ptr::DynMetadata`. Nightly-only: `ptr_metadata`.

The metadata for a `Dyn = dyn SomeTrait` trait object type.

It is a pointer to a vtable (virtual call table)
that represents all the necessary information
to manipulate the concrete type stored inside a trait object.
The vtable notably contains:

* type size
* type alignment
* a pointer to the type’s `drop_in_place` impl (may be a no-op for plain-old-data)
* pointers to all the methods for the type’s implementation of the trait

Note that the first three are special because they’re necessary to allocate, drop,
and deallocate any trait object.

It is possible to name this struct with a type parameter that is not a `dyn` trait object
(for example `DynMetadata<u64>`) but not to obtain a meaningful value of that struct.

Note that while this type implements `PartialEq`, comparing vtable pointers is unreliable:
pointers to vtables of the same type for the same trait can compare inequal (because vtables are
duplicated in multiple codegen units), and pointers to vtables of *different* types/traits can
compare equal (since identical vtables can be deduplicated within a codegen unit).

## `size_of`

```rust
pub fn size_of(self) -> usize
```

`impl<Dyn: PointeeSized> DynMetadata<Dyn>`. Nightly-only: `ptr_metadata`.

Returns the size of the type associated with this vtable.

## `align_of`

```rust
pub fn align_of(self) -> usize
```

`impl<Dyn: PointeeSized> DynMetadata<Dyn>`. Nightly-only: `ptr_metadata`.

Returns the alignment of the type associated with this vtable.

## `layout`

```rust
pub fn layout(self) -> Layout
```

`impl<Dyn: PointeeSized> DynMetadata<Dyn>`. Nightly-only: `ptr_metadata`.

Returns the size and alignment together as a `Layout`

## Trait implementations

```rust
impl<Dyn: PointeeSized> Send for DynMetadata<Dyn>
impl<Dyn: PointeeSized> Sync for DynMetadata<Dyn>
impl<Dyn: PointeeSized> Debug for DynMetadata<Dyn>
impl<Dyn: PointeeSized> Unpin for DynMetadata<Dyn>
impl<Dyn: PointeeSized> Copy for DynMetadata<Dyn>
impl<Dyn: PointeeSized> Clone for DynMetadata<Dyn>
impl<Dyn: PointeeSized> Eq for DynMetadata<Dyn>
impl<Dyn: PointeeSized> PartialEq for DynMetadata<Dyn>
impl<Dyn: PointeeSized> Ord for DynMetadata<Dyn>
impl<Dyn: PointeeSized> PartialOrd for DynMetadata<Dyn>
impl<Dyn: PointeeSized> Hash for DynMetadata<Dyn>
```

Source: [`metadata.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/metadata.rs#L159).
