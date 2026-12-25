# `std::mem::Assume` struct and its `alignment`, `lifetimes` and `safety` fields

## `std::mem::Assume` struct

```rust
pub struct Assume {
    pub alignment: bool,
    pub lifetimes: bool,
    pub safety: bool,
    pub validity: bool,
}
```

`std::mem::Assume`, also `core::mem::Assume`.

Nightly-only: `transmutability`.

Configurable proof assumptions of [`TransmuteFrom`](../transmute-from-trait.md).

When `false`, the respective proof obligation belongs to the compiler. When
`true`, the onus of the safety proof belongs to the programmer.

## Fields

**`alignment: bool`**: When `false`, [`TransmuteFrom`](../transmute-from-trait.md) is not implemented for transmutations
that might violate the alignment requirements of references; e.g.:

```rust,compile_fail,E0277
#![feature(transmutability)]
use core::mem::TransmuteFrom;

assert_eq!(align_of::<[u8; 2]>(), 1);
assert_eq!(align_of::<u16>(), 2);

let src: &[u8; 2] = &[0xFF, 0xFF];

// SAFETY: No safety obligations.
let dst: &u16 = unsafe {
    <_ as TransmuteFrom<_>>::transmute(src)
};
```

When `true`, [`TransmuteFrom`](../transmute-from-trait.md) assumes that *you* have ensured
that references in the transmuted value satisfy the alignment
requirements of their referent types; e.g.:

```rust
#![feature(pointer_is_aligned_to, transmutability)]
use core::mem::{Assume, TransmuteFrom};

let src: &[u8; 2] = &[0xFF, 0xFF];

let maybe_dst: Option<&u16> = if <*const _>::is_aligned_to(src, align_of::<u16>()) {
    // SAFETY: We have checked above that the address of `src` satisfies the
    // alignment requirements of `u16`.
    Some(unsafe {
        <_ as TransmuteFrom<_, { Assume::ALIGNMENT }>>::transmute(src)
    })
} else {
    None
};

assert!(matches!(maybe_dst, Some(&u16::MAX) | None));
```

**`lifetimes: bool`**: When `false`, [`TransmuteFrom`](../transmute-from-trait.md) is not implemented for transmutations
that extend the lifetimes of references.

When `true`, [`TransmuteFrom`](../transmute-from-trait.md) assumes that *you* have ensured that
references in the transmuted value do not outlive their referents.

**`safety: bool`**: When `false`, [`TransmuteFrom`](../transmute-from-trait.md) is not implemented for transmutations
that might violate the library safety invariants of the destination
type; e.g.:

```rust,compile_fail,E0277
#![feature(transmutability)]
use core::mem::TransmuteFrom;

let src: u8 = 3;

struct EvenU8 {
    // SAFETY: `val` must be an even number.
    val: u8,
}

// SAFETY: No safety obligations.
let dst: EvenU8 = unsafe {
    <_ as TransmuteFrom<_>>::transmute(src)
};
```

Source: [`transmutability.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/transmutability.rs#L151).
