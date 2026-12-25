# `*mut T`: `with_metadata_of`

```rust
#[must_use = "returns a new pointer rather than modifying its argument"]
pub const fn with_metadata_of<U>(self, meta: *const U) -> *mut U
where
    U: PointeeSized,
```

`impl<T: PointeeSized> *mut T`. Nightly-only: `set_ptr_value`.

Uses the address value in a new pointer of another type.

This operation will ignore the address part of its `meta` operand and discard existing
metadata of `self`. For pointers to a sized types (thin pointers), this has the same effect
as a simple cast. For pointers to an unsized type (fat pointers) this recombines the address
with new metadata such as slice lengths or `dyn`-vtable.

The resulting pointer will have provenance of `self`. This operation is semantically the
same as creating a new pointer with the data pointer value of `self` but the metadata of
`meta`, being fat or thin depending on the `meta` operand.

## Examples

This function is primarily useful for enabling pointer arithmetic on potentially fat
pointers. The pointer is cast to a sized pointee to utilize offset operations and then
recombined with its own original metadata.

```rust
#![feature(set_ptr_value)]
# use core::fmt::Debug;
let mut arr: [i32; 3] = [1, 2, 3];
let mut ptr = arr.as_mut_ptr() as *mut dyn Debug;
let thin = ptr as *mut u8;
unsafe {
    ptr = thin.add(8).with_metadata_of(ptr);
    # assert_eq!(*(ptr as *mut i32), 3);
    println!("{:?}", &*ptr); // will print "3"
}
```

## *Incorrect* usage

The provenance from pointers is *not* combined. The result must only be used to refer to the
address allowed by `self`.

```rust,no_run
#![feature(set_ptr_value)]
let mut x = 0u32;
let mut y = 1u32;

let x = (&mut x) as *mut u32;
let y = (&mut y) as *mut u32;

let offset = (x as usize - y as usize) / 4;
let bad = x.wrapping_add(offset).with_metadata_of(y);

// This dereference is UB. The pointer only has provenance for `x` but points to `y`.
println!("{:?}", unsafe { &*bad });
```

Source: [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs#L113).
