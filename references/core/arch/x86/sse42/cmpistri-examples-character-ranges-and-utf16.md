# `_mm_cmpistri`: Examples of searching for a character range and in 16-bit text

Finds the index of the first character in the haystack that is within a
range of characters.

```rust
#[cfg(target_arch = "x86")]
use std::arch::x86::*;
#[cfg(target_arch = "x86_64")]
use std::arch::x86_64::*;

# fn main() {
#     if is_x86_feature_detected!("sse4.2") {
#         #[target_feature(enable = "sse4.2")]
#         unsafe fn worker() {
# let b = b":;<=>?@[\\]^_`abc";
# let b = unsafe { _mm_loadu_si128(b.as_ptr() as *const _) };

// Specify the ranges of values to be searched for [A-Za-z0-9].
let a = b"AZaz09\0\0\0\0\0\0\0\0\0\0";
let a = unsafe { _mm_loadu_si128(a.as_ptr() as *const _) };

// Use _SIDD_CMP_RANGES to find the index of first byte in ranges.
// Which in this case will be the first alpha numeric byte found
// in the string.
let idx = _mm_cmpistri(a, b, _SIDD_CMP_RANGES);

if idx < 16 {
    println!("Found an alpha numeric character");
    # assert_eq!(idx, 13);
} else {
    println!("Did not find an alpha numeric character");
}
#         }
#         unsafe { worker(); }
#     }
# }
```

Working with 16-bit characters.

```rust
#[cfg(target_arch = "x86")]
use std::arch::x86::*;
#[cfg(target_arch = "x86_64")]
use std::arch::x86_64::*;

# fn main() {
#     if is_x86_feature_detected!("sse4.2") {
#         #[target_feature(enable = "sse4.2")]
#         unsafe fn worker() {
# let mut some_utf16_words = [0u16; 8];
# let mut more_utf16_words = [0u16; 8];
# '❤'.encode_utf16(&mut some_utf16_words);
# '𝕊'.encode_utf16(&mut more_utf16_words);
// Load the input
let a = unsafe { _mm_loadu_si128(some_utf16_words.as_ptr() as *const _) };
let b = unsafe { _mm_loadu_si128(more_utf16_words.as_ptr() as *const _) };

// Specify _SIDD_UWORD_OPS to compare words instead of bytes, and
// use _SIDD_CMP_EQUAL_EACH to compare the two strings.
let idx = _mm_cmpistri(a, b, _SIDD_UWORD_OPS | _SIDD_CMP_EQUAL_EACH);

if idx == 0 {
    println!("16-bit unicode strings were equal!");
    # panic!("Strings should not be equal!")
} else {
    println!("16-bit unicode strings were not equal!");
}
#         }
#         unsafe { worker(); }
#     }
# }
```

[Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpistri)

Source: [`sse42.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse42.rs#L264).
