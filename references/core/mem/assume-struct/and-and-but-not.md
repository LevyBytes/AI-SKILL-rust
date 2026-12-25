# `Assume`: combining with `and` and `but_not`

## `and`

```rust
pub const fn and(self, other_assumptions: Self) -> Self
```

`impl Assume`. Nightly-only: `transmutability`.

 Combine the assumptions of `self` and `other_assumptions`.

 This is especially useful for extending [`Assume`](assume-struct-and-fields.md) in generic contexts;
 e.g.:

 ```rust
 #![feature(
     adt_const_params,
     generic_const_exprs,
     pointer_is_aligned_to,
     transmutability,
 )]
 #![allow(incomplete_features)]
 use core::mem::{Assume, TransmuteFrom};

 /// Attempts to transmute `src` to `&Dst`.
 ///
 /// Returns `None` if `src` violates the alignment requirements of `&Dst`.
 ///
 /// # Safety
 ///
 /// The caller guarantees that the obligations required by `ASSUME`, except
 /// alignment, are satisfied.
 unsafe fn try_transmute_ref<'a, Src, Dst, const ASSUME: Assume>(src: &'a Src) -> Option<&'a Dst>
 where
     &'a Dst: TransmuteFrom<&'a Src, { ASSUME.and(Assume::ALIGNMENT) }>,
 {
     if <*const _>::is_aligned_to(src, align_of::<Dst>()) {
         // SAFETY: By the above dynamic check, we have ensured that the address
         // of `src` satisfies the alignment requirements of `&Dst`. By contract
         // on the caller, the safety obligations required by `ASSUME` have also
         // been satisfied.
         Some(unsafe {
             <_ as TransmuteFrom<_, { ASSUME.and(Assume::ALIGNMENT) }>>::transmute(src)
         })
     } else {
         None
     }
 }

 let src: &[u8; 2] = &[0xFF, 0xFF];

 // SAFETY: No safety obligations.
 let maybe_dst: Option<&u16> = unsafe {
     try_transmute_ref::<_, _, { Assume::NOTHING }>(src)
 };
```

## `but_not`

```rust
pub const fn but_not(self, other_assumptions: Self) -> Self
```

`impl Assume`. Nightly-only: `transmutability`.

Remove `other_assumptions` the obligations of `self`; e.g.:

```rust
#![feature(transmutability)]
use core::mem::Assume;

let assumptions = Assume::ALIGNMENT.and(Assume::SAFETY);
let to_be_removed = Assume::SAFETY.and(Assume::VALIDITY);

assert_eq!(
    assumptions.but_not(to_be_removed),
    Assume::ALIGNMENT,
);
```

Source: [`transmutability.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/transmutability.rs#L375).
