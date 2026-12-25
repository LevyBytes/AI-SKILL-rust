# `MaybeUninit`: out-pointers

## out-pointers

You can use `MaybeUninit<T>` to implement "out-pointers": instead of returning data
from a function, pass it a pointer to some (uninitialized) memory to put the
result into. This can be useful when it is important for the caller to control
how the memory the result is stored in gets allocated, and you want to avoid
unnecessary moves.

```rust
use std::mem::MaybeUninit;

unsafe fn make_vec(out: *mut Vec<i32>) {
    // `write` does not drop the old contents, which is important.
    unsafe { out.write(vec![1, 2, 3]); }
}

let mut v = MaybeUninit::uninit();
unsafe { make_vec(v.as_mut_ptr()); }
// Now we know `v` is initialized! This also makes sure the vector gets
// properly dropped.
let v = unsafe { v.assume_init() };
assert_eq!(&v, &[1, 2, 3]);
```

Source: [`maybe_uninit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/maybe_uninit.rs#L355).
