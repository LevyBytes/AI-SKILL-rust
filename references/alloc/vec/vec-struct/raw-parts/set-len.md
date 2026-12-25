# `Vec`: `set_len`

```rust
pub unsafe fn set_len(&mut self, new_len: usize)
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.0.0; const is nightly-only: `const_heap`.

Forces the length of the vector to `new_len`.

This is a low-level operation that maintains none of the normal
invariants of the type. Normally changing the length of a vector
is done using one of the safe operations instead, such as
[`truncate`](../removing-elements/truncate.md), [`resize`](../adding-elements/resize-and-resize-with.md#resize), [`extend`](../../../../core/iter/extend-trait.md), or [`clear`](../removing-elements/clear.md).

## Safety

- `new_len` must be less than or equal to [`capacity()`](../capacity/capacity.md).
- The elements at `old_len..new_len` must be initialized.

## Examples

See [`spare_capacity_mut()`](spare-capacity-mut-and-split-at-spare-mut.md#spare_capacity_mut) for an example with safe
initialization of capacity elements and use of this method.

`set_len()` can be useful for situations in which the vector
is serving as a buffer for other code, particularly over FFI:

```rust,no_run
# #![allow(dead_code)]
# // This is just a minimal skeleton for the doc example;
# // don't use this as a starting point for a real library.
# pub struct StreamWrapper { strm: *mut std::ffi::c_void }
# const Z_OK: i32 = 0;
# unsafe extern "C" {
#     fn deflateGetDictionary(
#         strm: *mut std::ffi::c_void,
#         dictionary: *mut u8,
#         dictLength: *mut usize,
#     ) -> i32;
# }
# impl StreamWrapper {
pub fn get_dictionary(&self) -> Option<Vec<u8>> {
    // Per the FFI method's docs, "32768 bytes is always enough".
    let mut dict = Vec::with_capacity(32_768);
    let mut dict_length = 0;
    // SAFETY: When `deflateGetDictionary` returns `Z_OK`, it holds that:
    // 1. `dict_length` elements were initialized.
    // 2. `dict_length` <= the capacity (32_768)
    // which makes `set_len` safe to call.
    unsafe {
        // Make the FFI call...
        let r = deflateGetDictionary(self.strm, dict.as_mut_ptr(), &mut dict_length);
        if r == Z_OK {
            // ...and update the length to what was initialized.
            dict.set_len(dict_length);
            Some(dict)
        } else {
            None
        }
    }
}
# }
```

While the following example is sound, there is a memory leak since
the inner vectors were not freed prior to the `set_len` call:

```rust
let mut vec = vec![vec![1, 0, 0],
                   vec![0, 1, 0],
                   vec![0, 0, 1]];
// SAFETY:
// 1. `old_len..0` is empty so no elements need to be initialized.
// 2. `0 <= capacity` always holds whatever `capacity` is.
unsafe {
    vec.set_len(0);
#   // FIXME(https://github.com/rust-lang/miri/issues/3670):
#   // use -Zmiri-disable-leak-check instead of unleaking in tests meant to leak.
#   vec.set_len(3);
}
```

Normally, here, one would use [`clear`](../removing-elements/clear.md) instead to correctly drop
the contents and thus not leak memory.

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L2140).
