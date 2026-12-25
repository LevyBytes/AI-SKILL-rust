# `str`: subslices and character boundaries

- Open when truncating text near a byte limit, or checking that an index does not lie inside a character. [`str`: `is_char_boundary`, `floor_char_boundary` and `ceil_char_boundary`](is-floor-and-ceil-char-boundary.md).
- Open when a byte range may be out of bounds or cut a character and the code wants `None` instead of a panic. [`str`: `get` and `get_mut`](get-and-get-mut.md).
- Open when unsafe code takes a byte range of a string without the bounds and boundary checks. [`str`: `get_unchecked` and `get_unchecked_mut`](get-unchecked-and-get-unchecked-mut.md).
- Open when old unsafe code calls these methods and should move to `get_unchecked`. [`str`: deprecated `slice_unchecked` and `slice_mut_unchecked`](slice-unchecked-and-slice-mut-unchecked.md).
- Open when dividing a string in two at a byte index, where a bad index panics. [`str`: `split_at` and `split_at_mut`](split-at-and-split-at-mut.md).
- Open when dividing a string at a byte index that may be out of bounds or inside a character, with `None` in place of a panic. [`str`: `split_at_checked` and `split_at_mut_checked`](split-at-checked-and-split-at-mut-checked.md).
- Open when recovering the byte range of a part, such as an item from `split`, from the borrowed substring. [`str`: `substr_range`](substr-range.md).
- Open when `&s[a..b]` panics, or when asking which bytes a half-open range covers. [`str`: slicing with `[..]` and `[begin..end]`](impl-slice-index-for-full-and-half-open-ranges.md).
- Open when a range leaves out its start or end, or is built at run time from `Bound` values. [`str`: slicing with `[..end]`, `[begin..]` and pairs of `Bound`](impl-slice-index-for-one-sided-ranges-and-bounds.md).
- Open when the last byte belongs to the range and must be the last byte of a character. [`str`: slicing with `[begin..=end]` and `[..=end]`](impl-slice-index-for-inclusive-ranges.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
