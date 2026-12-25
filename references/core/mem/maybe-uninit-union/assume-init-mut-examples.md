# `MaybeUninit::assume_init_mut`: correct and incorrect usage

## Examples

#### Correct usage of this method:

```rust
# #![allow(unexpected_cfgs)]
use std::mem::MaybeUninit;

# unsafe extern "C" fn initialize_buffer(buf: *mut [u8; 1024]) { unsafe { *buf = [0; 1024] } }
# #[cfg(FALSE)]
extern "C" {
    /// Initializes *all* the bytes of the input buffer.
    fn initialize_buffer(buf: *mut [u8; 1024]);
}

let mut buf = MaybeUninit::<[u8; 1024]>::uninit();

// Initialize `buf`:
unsafe { initialize_buffer(buf.as_mut_ptr()); }
// Now we know that `buf` has been initialized, so we could `.assume_init()` it.
// However, using `.assume_init()` may trigger a `memcpy` of the 1024 bytes.
// To assert our buffer has been initialized without copying it, we upgrade
// the `&mut MaybeUninit<[u8; 1024]>` to a `&mut [u8; 1024]`:
let buf: &mut [u8; 1024] = unsafe {
    // SAFETY: `buf` has been initialized.
    buf.assume_init_mut()
};

// Now we can use `buf` as a normal slice:
buf.sort_unstable();
assert!(
    buf.windows(2).all(|pair| pair[0] <= pair[1]),
    "buffer is sorted",
);
```

#### *Incorrect* usages of this method:

You cannot use `.assume_init_mut()` to initialize a value:

```rust,no_run
use std::mem::MaybeUninit;

let mut b = MaybeUninit::<bool>::uninit();
unsafe {
    *b.assume_init_mut() = true;
    // We have created a (mutable) reference to an uninitialized `bool`!
    // This is undefined behavior. ⚠️
}
```

For instance, you cannot [`Read`](../../../alloc/io/read-trait/read-trait.md) into an uninitialized buffer:

```rust,no_run
use std::{io, mem::MaybeUninit};

fn read_chunk (reader: &'_ mut dyn io::Read) -> io::Result<[u8; 64]>
{
    let mut buffer = MaybeUninit::<[u8; 64]>::uninit();
    reader.read_exact(unsafe { buffer.assume_init_mut() })?;
    //                         ^^^^^^^^^^^^^^^^^^^^^^^^
    // (mutable) reference to uninitialized memory!
    // This is undefined behavior.
    Ok(unsafe { buffer.assume_init() })
}
```

Nor can you use direct field access to do field-by-field gradual initialization:

```rust,no_run
use std::{mem::MaybeUninit, ptr};

struct Foo {
    a: u32,
    b: u8,
}

let foo: Foo = unsafe {
    let mut foo = MaybeUninit::<Foo>::uninit();
    ptr::write(&mut foo.assume_init_mut().a as *mut u32, 1337);
    //              ^^^^^^^^^^^^^^^^^^^^^
    // (mutable) reference to uninitialized memory!
    // This is undefined behavior.
    ptr::write(&mut foo.assume_init_mut().b as *mut u8, 42);
    //              ^^^^^^^^^^^^^^^^^^^^^
    // (mutable) reference to uninitialized memory!
    // This is undefined behavior.
    foo.assume_init()
};
```

Source: [`maybe_uninit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/maybe_uninit.rs#L1011).
