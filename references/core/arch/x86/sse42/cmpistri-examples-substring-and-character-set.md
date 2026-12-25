# `_mm_cmpistri`: Examples of finding a substring or any of a set of characters

## Examples

Finds a substring using [`_SIDD_CMP_EQUAL_ORDERED`](../constants/sidd-string-compare-control.md)

```rust
#[cfg(target_arch = "x86")]
use std::arch::x86::*;
#[cfg(target_arch = "x86_64")]
use std::arch::x86_64::*;

# fn main() {
#     if is_x86_feature_detected!("sse4.2") {
#         #[target_feature(enable = "sse4.2")]
#         unsafe fn worker() {
let haystack = b"This is a long string of text data\r\n\tthat extends
multiple lines";
let needle = b"\r\n\t\0\0\0\0\0\0\0\0\0\0\0\0\0";

let a = unsafe { _mm_loadu_si128(needle.as_ptr() as *const _) };
let hop = 16;
let mut indexes = Vec::new();

// Chunk the haystack into 16 byte chunks and find
// the first "\r\n\t" in the chunk.
for (i, chunk) in haystack.chunks(hop).enumerate() {
    let b = unsafe { _mm_loadu_si128(chunk.as_ptr() as *const _) };
    let idx = _mm_cmpistri(a, b, _SIDD_CMP_EQUAL_ORDERED);
    if idx != 16 {
        indexes.push((idx as usize) + (i * hop));
    }
}
assert_eq!(indexes, vec![34]);
#         }
#         unsafe { worker(); }
#     }
# }
```

The `_mm_cmpistri` intrinsic may also be used to find the existence of
one or more of a given set of characters in the haystack.

```rust
#[cfg(target_arch = "x86")]
use std::arch::x86::*;
#[cfg(target_arch = "x86_64")]
use std::arch::x86_64::*;

# fn main() {
#     if is_x86_feature_detected!("sse4.2") {
#         #[target_feature(enable = "sse4.2")]
#         unsafe fn worker() {
// Ensure your input is 16 byte aligned
let password = b"hunter2\0\0\0\0\0\0\0\0\0";
let special_chars = b"!@#$%^&*()[]:;<>";

// Load the input
let a = unsafe { _mm_loadu_si128(special_chars.as_ptr() as *const _) };
let b = unsafe { _mm_loadu_si128(password.as_ptr() as *const _) };

// Use _SIDD_CMP_EQUAL_ANY to find the index of any bytes in b
let idx = _mm_cmpistri(a.into(), b.into(), _SIDD_CMP_EQUAL_ANY);

if idx < 16 {
    println!("Congrats! Your password contains a special character");
    # panic!("{:?} does not contain a special character", password);
} else {
    println!("Your password should contain a special character");
}
#         }
#         unsafe { worker(); }
#     }
# }
```

Source: [`sse42.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse42.rs#L264).
