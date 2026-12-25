# `std::slice::Concat` trait

```rust
pub trait Concat<Item: ?Sized>
```

`std::slice::Concat`, also `alloc::slice::Concat`. Nightly-only: `slice_concat_trait`.

Helper trait for [`[T]::concat`](concat-join-and-connect.md#concat).

Note: the `Item` type parameter is not used in this trait,
but it allows impls to be more generic.
Without it, we get this error:

```error
error[E0207]: the type parameter `T` is not constrained by the impl trait, self type, or predica
   --> library/alloc/src/slice.rs:608:6
    |
608 | impl<T: Clone, V: Borrow<[T]>> Concat for [V] {
    |      ^ unconstrained type parameter
```

This is because there could exist `V` types with multiple `Borrow<[_]>` impls,
such that multiple `T` types would apply:

```rust
# #[allow(dead_code)]
pub struct Foo(Vec<u32>, Vec<String>);

impl std::borrow::Borrow<[u32]> for Foo {
    fn borrow(&self) -> &[u32] { &self.0 }
}

impl std::borrow::Borrow<[String]> for Foo {
    fn borrow(&self) -> &[String] { &self.1 }
}
```

## `Output`

```rust
type Output
```

Required. Nightly-only: `slice_concat_trait`.

The resulting type after concatenation

## `concat`

```rust
fn concat(slice: &Self) -> Self::Output
```

Required. Nightly-only: `slice_concat_trait`.

Implementation of `[T]::concat`

### Implementation for `[S]`

```rust
impl<S: Borrow<str>> Concat<str> for [S]
```

Nightly-only: `slice_concat_ext`.

Note: `str` in `Concat<str>` is not meaningful here.
This type parameter of the trait only exists to enable another impl.

Source: [`slice.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/slice.rs#L717).
