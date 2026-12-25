# Primitive type `pointer`: common ways to create raw pointers

## Common ways to create raw pointers

### Coerce a reference (`&T`) or mutable reference (`&mut T`).

```rust
let my_num: i32 = 10;
let my_num_ptr: *const i32 = &my_num;
let mut my_speed: i32 = 88;
let my_speed_ptr: *mut i32 = &mut my_speed;
```

To get a pointer to a boxed value, dereference the box:

```rust
let my_num: Box<i32> = Box::new(10);
let my_num_ptr: *const i32 = &*my_num;
let mut my_speed: Box<i32> = Box::new(88);
let my_speed_ptr: *mut i32 = &mut *my_speed;
```

This does not take ownership of the original allocation
and requires no resource management later,
but you must not use the pointer after its lifetime.

### Consume a box (`Box<T>`).

The [`into_raw`](../../../alloc/boxed/box-struct/raw-pointers/into-raw.md) function consumes a box and returns
the raw pointer. It doesn't destroy `T` or deallocate any memory.

```rust
let my_speed: Box<i32> = Box::new(88);
let my_speed: *mut i32 = Box::into_raw(my_speed);

// By taking ownership of the original `Box<T>` though
// we are obligated to put it together later to be destroyed.
unsafe {
    drop(Box::from_raw(my_speed));
}
```

Note that here the call to [`drop`](../../mem/drop-function.md) is for clarity - it indicates
that we are done with the given value and it should be destroyed.

### Create it using `&raw`

Instead of coercing a reference to a raw pointer, you can use the raw borrow
operators `&raw const` (for `*const T`) and `&raw mut` (for `*mut T`).
These operators allow you to create raw pointers to fields to which you cannot
create a reference (without causing undefined behavior), such as an
unaligned field. This might be necessary if packed structs or uninitialized
memory is involved.

```rust
#[derive(Debug, Default, Copy, Clone)]
#[repr(C, packed)]
struct S {
    aligned: u8,
    unaligned: u32,
}
let s = S::default();
let p = &raw const s.unaligned; // not allowed with coercion
```

### Get it from C.

```rust
# mod libc {
# pub unsafe fn malloc(_size: usize) -> *mut core::ffi::c_void { core::ptr::NonNull::dangling().as_ptr() }
# pub unsafe fn free(_ptr: *mut core::ffi::c_void) {}
# }
# #[cfg(false)]
#[allow(unused_extern_crates)]
extern crate libc;

unsafe {
    let my_num: *mut i32 = libc::malloc(size_of::<i32>()) as *mut i32;
    if my_num.is_null() {
        panic!("failed to allocate memory");
    }
    libc::free(my_num as *mut core::ffi::c_void);
}
```

Usually you wouldn't literally use `malloc` and `free` from Rust,
but C APIs hand out a lot of pointers generally, so are a common source
of raw pointers in Rust.

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L590).
