# `AsRef`: references, smart pointers and forwarding implementations

## Generic Implementations

`AsRef` auto-dereferences if the inner type is a reference or a mutable reference
(e.g.: `foo.as_ref()` will work the same if `foo` has type `&mut Foo` or `&&mut Foo`).

Note that due to historic reasons, the above currently does not hold generally for all
[dereferenceable types](../../ops/deref-trait/deref-trait-and-example.md#deref), e.g. `foo.as_ref()` will *not* work the same as
`Box::new(foo).as_ref()`. Instead, many smart pointers provide an `as_ref` implementation which
simply returns a reference to the [pointed-to value](../../ops/deref-trait/deref-trait-and-example.md#target) (but do not perform a cheap
reference-to-reference conversion for that value). However, [`AsRef::as_ref`](as-ref-trait-and-method.md#as_ref) should not be
used for the sole purpose of dereferencing; instead ['`Deref` coercion'](../../ops/deref-trait/deref-coercion.md#deref-coercion) can be used:

```rust
let x = Box::new(5i32);
// Avoid this:
// let y: &i32 = x.as_ref();
// Better just write:
let y: &i32 = &x;
```

Types which implement [`Deref`](../../ops/deref-trait/deref-trait-and-example.md#deref) should consider implementing `AsRef<T>` as follows:

```rust
# use core::ops::Deref;
# struct SomeType;
# impl Deref for SomeType {
#     type Target = [u8];
#     fn deref(&self) -> &[u8] {
#         &[]
#     }
# }
impl<T> AsRef<T> for SomeType
where
    T: ?Sized,
    <SomeType as Deref>::Target: AsRef<T>,
{
    fn as_ref(&self) -> &T {
        self.deref().as_ref()
    }
}
```

Source: [`convert`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/mod.rs#L220).
