# `std::simd::Mask` struct, with its methods

- Open when learning what a mask stands for, how many lanes it may have and that its layout is unspecified. [`std::simd::Mask` struct](mask-struct.md).
- Open when every lane of a new mask starts as the same boolean. [`Mask`: `splat`](splat.md).
- Open when an array of `bool` becomes a mask or a mask is read back as booleans. [`Mask`: converting with `from_array` and `to_array`](from-array-and-to-array.md).
- Open when a single lane of a mask is read or changed by index. [`Mask`: `test`, `test_unchecked`, `set` and `set_unchecked`](testing-and-setting-one-element.md).
- Open when a branch depends on whether at least one lane, or every lane, is set. [`Mask`: `any` and `all`](any-and-all.md).
- Open when the last mask lane must become the first. [`Mask`: `reverse`](reverse.md).
- Open when mask lanes pushed out at one end must return at the other. [`Mask`: rotating with `rotate_elements_left` and `rotate_elements_right`](rotate-elements-left-and-right.md).
- Open when mask lanes move by a constant offset and the gap is filled with a given boolean. [`Mask`: shifting with `shift_elements_left` and `shift_elements_right`](shift-elements-left-and-right.md).
- Open when two masks are zipped lane by lane, or a zipped pair is separated again. [`Mask`: `interleave` and `deinterleave`](interleave-and-deinterleave.md).
- Open when a mask needs more or fewer lanes, with new ones set to a given boolean. [`Mask`: `resize`](resize.md).
- Open when a shorter run of neighboring lanes is cut out of a mask. [`Mask`: `extract`](extract.md).
- Open when an integer vector of `0` and `-1` lanes is used as a mask, or the reverse. [`Mask`: converting with `from_simd`, `from_simd_unchecked` and `to_simd`](from-simd-and-to-simd.md).
- Open when a mask made for one element width is applied to vectors of another. [`Mask`: `cast`](cast.md).
- Open when lanes are packed into a `u64` with one bit each, or unpacked from it. [`Mask`: `to_bitmask` and `from_bitmask`](to-bitmask-and-from-bitmask.md).
- Open when a vectorized search needs the index of the leading or trailing match. [`Mask`: `first_set` and `last_set`](first-set-and-last-set.md).
- Open when masks are combined with `&`, `|`, `^` or `!`, converted between widths or compared. [Traits implemented by `Mask`: operators, conversions, comparisons and `Select`](operator-conversion-and-select-impls.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
