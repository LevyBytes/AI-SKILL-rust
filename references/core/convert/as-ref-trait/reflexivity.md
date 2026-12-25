# `AsRef`: why `AsRef<T> for T` is missing

## Reflexivity

Ideally, `AsRef` would be reflexive, i.e. there would be an `impl<T: ?Sized> AsRef<T> for T`
with [`as_ref`](as-ref-trait-and-method.md#as_ref) simply returning its argument unchanged.
Such a blanket implementation is currently *not* provided due to technical restrictions of
Rust's type system (it would be overlapping with another existing blanket implementation for
`&T where T: AsRef<U>` which allows `AsRef` to auto-dereference, see "Generic Implementations"
above).

A trivial implementation of `AsRef<T> for T` must be added explicitly for a particular type `T`
where needed or desired. Note, however, that not all types from `std` contain such an
implementation, and those cannot be added by external code due to orphan rules.

Source: [`convert`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/mod.rs#L220).
