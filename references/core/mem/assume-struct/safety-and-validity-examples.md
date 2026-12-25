# `Assume`: overriding the `safety` and `validity` checks

When `true`, [`TransmuteFrom`](../transmute-from-trait.md) assumes that *you* have ensured
that undefined behavior does not arise from using the transmuted value;
e.g.:

```rust
#![feature(transmutability)]
use core::mem::{Assume, TransmuteFrom};

let src: u8 = 42;

struct EvenU8 {
    // SAFETY: `val` must be an even number.
    val: u8,
}

let maybe_dst: Option<EvenU8> = if src % 2 == 0 {
    // SAFETY: We have checked above that the value of `src` is even.
    Some(unsafe {
        <_ as TransmuteFrom<_, { Assume::SAFETY }>>::transmute(src)
    })
} else {
    None
};

assert!(matches!(maybe_dst, Some(EvenU8 { val: 42 })));
```

**`validity: bool`**: When `false`, [`TransmuteFrom`](../transmute-from-trait.md) is not implemented for transmutations
that might violate the language-level bit-validity invariant of the
destination type; e.g.:

```rust,compile_fail,E0277
#![feature(transmutability)]
use core::mem::TransmuteFrom;

let src: u8 = 3;

// SAFETY: No safety obligations.
let dst: bool = unsafe {
    <_ as TransmuteFrom<_>>::transmute(src)
};
```

When `true`, [`TransmuteFrom`](../transmute-from-trait.md) assumes that *you* have ensured
that the value being transmuted is a bit-valid instance of the
transmuted value; e.g.:

```rust
#![feature(transmutability)]
use core::mem::{Assume, TransmuteFrom};

let src: u8 = 1;

let maybe_dst: Option<bool> = if src == 0 || src == 1 {
    // SAFETY: We have checked above that the value of `src` is a bit-valid
    // instance of `bool`.
    Some(unsafe {
        <_ as TransmuteFrom<_, { Assume::VALIDITY }>>::transmute(src)
    })
} else {
    None
};

assert_eq!(maybe_dst, Some(true));
```

Source: [`transmutability.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/transmutability.rs#L151).
