# `Box`: `leak`

```rust
pub fn leak<'a>(b: Self) -> &'a mut T
where
    A: 'a,
```

`impl<T: ?Sized, A: Allocator> Box<T, A>`. Stable since 1.26.0.

Consumes and leaks the `Box`, returning a mutable reference,
`&'a mut T`.

Note that the type `T` must outlive the chosen lifetime `'a`. If the type
has only static references, or none at all, then this may be chosen to be
`'static`.

This function is mainly useful for data that lives for the remainder of the program's life,
i.e., memory that is meant to leak. If the memory should eventually be freed, prefer to use
[`Box::into_raw`](into-raw.md) or [`Box::into_non_null`](into-non-null.md) instead. Reconstructing ("unleaking") a `Box` from
the mutable reference returned here (e.g. via [`Box::from_raw`](from-raw.md)) is only possible if the
allocator is `Global`, and even then it is a grey area (meaning it is possible under specific
circumstances but many seemingly harmless ways of doing it are undefined behavior) and should
be avoided.

Note: this is an associated function, which means that you have
to call it as `Box::leak(b)` instead of `b.leak()`. This
is so that there is no conflict with a method on the inner type.

## Examples

Simple usage:

```rust
let x = Box::new(41);
let static_ref: &'static mut usize = Box::leak(x);
*static_ref += 1;
assert_eq!(*static_ref, 42);
# // FIXME(https://github.com/rust-lang/miri/issues/3670):
# // use -Zmiri-disable-leak-check instead of unleaking in tests meant to leak.
# drop(unsafe { Box::from_raw(static_ref) });
```

Unsized data:

```rust
let x = vec![1, 2, 3].into_boxed_slice();
let static_ref = Box::leak(x);
static_ref[0] = 4;
assert_eq!(*static_ref, [4, 2, 3]);
# // FIXME(https://github.com/rust-lang/miri/issues/3670):
# // use -Zmiri-disable-leak-check instead of unleaking in tests meant to leak.
# drop(unsafe { Box::from_raw(static_ref) });
```

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L2005).
