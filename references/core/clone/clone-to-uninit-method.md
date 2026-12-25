# `CloneToUninit`: the `clone_to_uninit` method

```rust
unsafe fn clone_to_uninit(&self, dest: *mut u8)
```

Required. Nightly-only: `clone_to_uninit`.

Performs copy-assignment from `self` to `dest`.

This is analogous to `std::ptr::write(dest.cast(), self.clone())`,
except that `Self` may be a dynamically-sized type ([`!Sized`](../marker/sized-meta-sized-and-pointee-sized-traits.md)).

Before this function is called, `dest` may point to uninitialized memory.
After this function is called, `dest` will point to initialized memory; it will be
sound to create a `&Self` reference from the pointer with the [pointer metadata](../ptr/from-raw-parts-and-metadata.md#metadata)
from `self`.

## Safety

Behavior is undefined if any of the following conditions are violated:

* `dest` must be [valid](../ptr/ptr-module-validity-and-alignment.md#safety) for writes for `size_of_val(self)` bytes.
* `dest` must be properly aligned to `align_of_val(self)`.

## Panics

This function may panic. (For example, it might panic if memory allocation for a clone
of a value owned by `self` fails.)
If the call panics, then `*dest` should be treated as uninitialized memory; it must not be
read or dropped, because even if it was previously valid, it may have been partially
overwritten.

The caller may wish to take care to deallocate the allocation pointed to by `dest`,
if applicable, to avoid a memory leak (but this is not a requirement).

Implementors should avoid leaking values by, upon unwinding, dropping all component values
that might have already been created. (For example, if a `[Foo]` of length 3 is being
cloned, and the second of the three calls to `Foo::clone()` unwinds, then the first `Foo`
cloned should be dropped.)

Source: [`clone.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/clone.rs#L644).
