# `PhantomData`: unused lifetime parameters

## Unused lifetime parameters

Perhaps the most common use case for `PhantomData` is a struct that has an
unused lifetime parameter, typically as part of some unsafe code. For
example, here is a struct `Slice` that has two pointers of type `*const T`,
presumably pointing into an array somewhere:

```rust,compile_fail,E0392
struct Slice<'a, T> {
    start: *const T,
    end: *const T,
}
```

The intention is that the underlying data is only valid for the
lifetime `'a`, so `Slice` should not outlive `'a`. However, this
intent is not expressed in the code, since there are no uses of
the lifetime `'a` and hence it is not clear what data it applies
to. We can correct this by telling the compiler to act *as if* the
`Slice` struct contained a reference `&'a T`:

```rust
use std::marker::PhantomData;

# #[allow(dead_code)]
struct Slice<'a, T> {
    start: *const T,
    end: *const T,
    phantom: PhantomData<&'a T>,
}
```

This also in turn infers the lifetime bound `T: 'a`, indicating
that any references in `T` are valid over the lifetime `'a`.

When initializing a `Slice` you simply provide the value
`PhantomData` for the field `phantom`:

```rust
# #![allow(dead_code)]
# use std::marker::PhantomData;
# struct Slice<'a, T> {
#     start: *const T,
#     end: *const T,
#     phantom: PhantomData<&'a T>,
# }
fn borrow_vec<T>(vec: &Vec<T>) -> Slice<'_, T> {
    let ptr = vec.as_ptr();
    Slice {
        start: ptr,
        end: unsafe { ptr.add(vec.len()) },
        phantom: PhantomData,
    }
}
```

Source: [`marker.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/marker.rs#L811).
