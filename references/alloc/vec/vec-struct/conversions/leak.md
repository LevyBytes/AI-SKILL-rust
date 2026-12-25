# `Vec`: `leak`

```rust
pub fn leak<'a>(self) -> &'a mut [T]
where
    A: 'a,
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.47.0.

Consumes and leaks the `Vec`, returning a mutable reference to the contents,
`&'a mut [T]`.

Note that the type `T` must outlive the chosen lifetime `'a`. If the type
has only static references, or none at all, then this may be chosen to be
`'static`.

As of Rust 1.57, this method does not reallocate or shrink the `Vec`,
so the leaked allocation may include unused capacity that is not part
of the returned slice.

This function is mainly useful for data that lives for the remainder of
the program's life. Dropping the returned reference will cause a memory
leak.

## Examples

Simple usage:

```rust
let x = vec![1, 2, 3];
let static_ref: &'static mut [usize] = x.leak();
static_ref[0] += 1;
assert_eq!(static_ref, &[2, 2, 3]);
# // FIXME(https://github.com/rust-lang/miri/issues/3670):
# // use -Zmiri-disable-leak-check instead of unleaking in tests meant to leak.
# drop(unsafe { Box::from_raw(static_ref) });
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L3216).
