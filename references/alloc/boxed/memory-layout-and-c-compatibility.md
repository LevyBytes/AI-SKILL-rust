# `std::boxed`: memory layout of `Box` and exchange with raw pointers and C

## Memory layout

For non-zero-sized values, a [`Box<T, A>`](box-struct/box-struct.md) will use its allocator of type `A` for its allocation.
It is valid to convert both ways between a `Box` and a raw pointer allocated with `A`, so long as:

- the size of the pointee, as reported by [`size_of_val`](../../core/mem/size-of-val-function.md), is non-zero,
- the [`Layout::for_value`](../../core/alloc/layout-struct/new-for-value-and-for-value-raw.md) of the pointee [*fits*](../../core/alloc/allocator-trait/allocated-invalidated-and-fitting-blocks.md#memory-fitting) the memory block, and
- the pointee is a valid instance of `T` (for the given metadata of the pointer).

For zero-sized values, a [`Box<T, A>`](box-struct/box-struct.md) may use any sufficiently aligned non-null pointer.
While it is sound to convert a zero-sized allocation from `A` into a `Box`, as
long as it is backed by a valid value of `T`, doing so may lead to memory leaks, as
the destructor of [`Box`](box-struct/box-struct.md) will not call [`deallocate`](../../core/alloc/allocator-trait/deallocate.md)
on zero-sized values. It is recommended to use [`ptr::dangling`](../../core/ptr/dangling-and-dangling-mut.md) instead.

Likewise, manually deallocating the raw pointer acquired from a `Box` is only sound
if the size of the pointee is non-zero, as zero-sized values may be represented by
a pointer that is not [*currently allocated*](../../core/alloc/allocator-trait/allocated-invalidated-and-fitting-blocks.md#currently-allocated-memory) by that allocator. It is recommended to
pair [`Box::into_raw_with_allocator`](box-struct/raw-pointers/into-raw-with-allocator.md) with [`Box::from_raw_in`](box-struct/raw-pointers/from-raw-in.md), rather than
doing this.

Note that even the [`Global`](../allocation/global-allocator-wrapper.md) allocator might not use dangling pointers for
zero-sized allocations, even though *most* implementations do this.

So long as `T: Sized`, a `Box<T>` is guaranteed to be represented
as a single pointer and is also ABI-compatible with C pointers
(i.e. the C type `T*`). This means that if you have extern "C"
Rust functions that will be called from C, you can define those
Rust functions using `Box<T>` types, and use `T*` as corresponding
type on the C side. As an example, consider this C header which
declares functions that create and destroy some kind of `Foo`
value:

```c
/* C header */

/* Returns ownership to the caller */
struct Foo* foo_new(void);

/* Takes ownership from the caller; no-op when invoked with null */
void foo_delete(struct Foo*);
```

These two functions might be implemented in Rust as follows. Here, the
`struct Foo*` type from C is translated to `Box<Foo>`, which captures
the ownership constraints. Note also that the nullable argument to
`foo_delete` is represented in Rust as `Option<Box<Foo>>`, since `Box<Foo>`
cannot be null.

```rust
#[repr(C)]
pub struct Foo;

#[unsafe(no_mangle)]
pub extern "C" fn foo_new() -> Box<Foo> {
    Box::new(Foo)
}

#[unsafe(no_mangle)]
pub extern "C" fn foo_delete(_: Option<Box<Foo>>) {}
```

Even though `Box<T>` has the same representation and C ABI as a C pointer,
this does not mean that you can convert an arbitrary `T*` into a `Box<T>`
and expect things to work. `Box<T>` values will always be fully aligned,
non-null pointers. Moreover, the destructor for `Box<T>` will attempt to
free the value with the global allocator. In general, the best practice
is to only use `Box<T>` for pointers that originated from the global
allocator.

**Important.** At least at present, you should avoid using
`Box<T>` types for functions that are defined in C but invoked
from Rust. In those cases, you should directly mirror the C types
as closely as possible. Using types like `Box<T>` where the C
definition is just using `T*` can lead to undefined behavior, as
described in [rust-lang/unsafe-code-guidelines#198](https://github.com/rust-lang/unsafe-code-guidelines/issues/198).

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs).
