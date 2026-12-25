# `std::pin`: fields that are not structurally pinned

## Choosing pinning *not to be* structural for `field`...

While counter-intuitive, it's often the easier choice: if you do not expose a
[`Pin<&mut Field>`](pin-struct/pin-struct.md), you do not need to be careful about other code
moving out of that field, you just have to ensure that you never create a pinning
reference to that field. This does of course also mean that if you decide a field does not
have structural pinning, you must not write [`unsafe`](../../std/keywords/unsafe-keyword-and-abilities.md) code that assumes (invalidly) that the
field *is* structurally pinned!

Fields without structural pinning may have a projection method that turns
[`Pin<&mut Struct>`](pin-struct/pin-struct.md) into [`&mut Field`](../primitive-types/reference-type/reference-type.md):

```rust,no_run
# use std::pin::Pin;
# type Field = i32;
# struct Struct { field: Field }
impl Struct {
    fn field(self: Pin<&mut Self>) -> &mut Field {
        // This is okay because `field` is never considered pinned, therefore we do not
        // need to uphold any pinning guarantees for this field in particular. Of course,
        // we must not elsewhere assume this field *is* pinned if we choose to expose
        // such a method!
        unsafe { &mut self.get_unchecked_mut().field }
    }
}
```

You may also in this situation [`impl Unpin for Struct {}`](../marker/unpin-trait.md) *even if* the type of
`field` is not [`Unpin`](../marker/unpin-trait.md). Since we have explicitly chosen not to care about pinning guarantees
for `field`, the way `field`'s type interacts with pinning is no longer relevant in the
context of its use in `Struct`.

Source: [`pin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin.rs).
