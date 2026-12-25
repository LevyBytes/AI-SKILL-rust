# `UnsafeCell`: aliasing rules

## Aliasing rules

The precise Rust aliasing rules are somewhat in flux, but the main points are not contentious:

- If you create a safe reference with lifetime `'a` (either a `&T` or `&mut T` reference), then
  you must not access the data in any way that contradicts that reference for the remainder of
  `'a`, and you must not create any contradicting references. For example, this means that if
  you take the `*mut T` from an `UnsafeCell<T>` and cast it to a `&T`, then the data in `T` must
  remain immutable (modulo any `UnsafeCell` data found within `T`, of course) until that
  reference's lifetime expires, and no `&mut` reference to this data may be created. Similarly,
  if you create a `&mut T` reference, then you must not access the data within the `UnsafeCell`
  with any other pointer/reference until that reference expires, and no reference of any kind
  may be created.

- For both `&T` without `UnsafeCell<_>` and `&mut T`, you must also not deallocate the data
  until the reference expires. As a special exception, given a `&T`, any part of it that is
  inside an `UnsafeCell<_>` may be deallocated during the lifetime of the reference, after the
  last time the reference is used (dereferenced or reborrowed). Since you cannot deallocate a part
  of what a reference points to, this means the memory a `&T` points to can be deallocated only if
  *every part of it* (including padding) is inside an `UnsafeCell`.

However, whenever a `&UnsafeCell<T>` is constructed or dereferenced, it must still point to
live memory and the compiler is allowed to insert spurious reads if it can prove that this
memory has not yet been deallocated.

To assist with proper design, the following scenarios are explicitly declared legal
for single-threaded code:

1. A `&T` reference can be released to safe code and there it can co-exist with other `&T`
   references, but not with a `&mut T`

2. A `&mut T` reference may be released to safe code provided neither other `&mut T` nor `&T`
   co-exist with it. A `&mut T` must always be unique.

Note that whilst mutating the contents of a `&UnsafeCell<T>` (even while other
`&UnsafeCell<T>` references alias the cell) is
ok (provided you enforce the above invariants some other way), it is still undefined behavior
to have aliasing `&mut UnsafeCell<T>` (or aliasing `&mut` of *any* type). That is, `UnsafeCell` is a wrapper
designed to have a special interaction with _shared_ accesses (_i.e._, through an
`&UnsafeCell<_>` reference); there is no magic whatsoever when dealing with _exclusive_
accesses (_e.g._, through a `&mut UnsafeCell<_>`): neither the cell nor the wrapped value
may be aliased for the duration of that `&mut` borrow.
This is showcased by the [`.get_mut()`](get-mut.md) accessor, which is a _safe_ getter that yields
a `&mut T`.

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L2311).
