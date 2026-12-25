# `std::mem::type_info::TraitImpl` struct

```rust
pub struct TraitImpl<T: PointeeSized> { /* private fields */ }
```

`std::mem::type_info::TraitImpl`, also `core::mem::type_info::TraitImpl`. Nightly-only: `type_info`.

Info of a trait implementation, you can retrieve the vtable with [Self::get_vtable](#get_vtable)

## `get_vtable`

```rust
pub const fn get_vtable(&self) -> DynMetadata<T>
```

`impl<T: PointeeSized> TraitImpl<T>`. Nightly-only: `type_info`.

Gets the raw vtable for type reflection mapping

## Trait implementations

```rust
impl<T: Debug + PointeeSized> Debug for TraitImpl<T>
impl<T: PartialEq + PointeeSized> StructuralPartialEq for TraitImpl<T>
impl<T: PartialEq + PointeeSized> PartialEq for TraitImpl<T>
impl<T: Eq + PointeeSized> Eq for TraitImpl<T>
```

Source: [`type_info.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/type_info.rs#L23).
