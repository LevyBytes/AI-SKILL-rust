# `slice`: splitting into parts

- Open when taking the element at one end of a slice that may be empty together with the remaining slice. [`slice`: `split_first`, `split_last` and their `_mut` forms](split-first-and-split-last.md).
- Open when a parser takes the leading `N` elements as an array and continues with the remaining slice. [`slice`: `split_first_chunk` and `split_first_chunk_mut`](split-first-chunk-and-split-first-chunk-mut.md).
- Open when separating the trailing `N` elements as an array from the slice that comes before them. [`slice`: `split_last_chunk` and `split_last_chunk_mut`](split-last-chunk-and-split-last-chunk-mut.md).
- Open when dividing a slice in two at an index, or borrowing two parts of one slice mutably, where a bad index may panic. [`slice`: `split_at` and `split_at_mut`](split-at-and-split-at-mut.md).
- Open when unsafe code divides a slice at an index already known to be in bounds. [`slice`: `split_at_unchecked` and `split_at_mut_unchecked`](split-at-unchecked-and-split-at-mut-unchecked.md).
- Open when dividing a slice at an index that may lie past the end, with `None` in place of a panic. [`slice`: `split_at_checked` and `split_at_mut_checked`](split-at-checked-and-split-at-mut-checked.md).
- Open when cutting a slice at every element that a closure matches and leaving out the separators. [`slice`: `split` and `split_mut`](split-and-split-mut.md).
- Open when cutting a slice after every matching element, so that each part keeps its terminator. [`slice`: `split_inclusive` and `split_inclusive_mut`](split-inclusive-and-split-inclusive-mut.md).
- Open when cutting a slice at matching elements and visiting the last part first. [`slice`: `rsplit` and `rsplit_mut`](rsplit-and-rsplit-mut.md).
- Open when cutting a slice at matching elements into at most `n` parts, counted from the front. [`slice`: `splitn` and `splitn_mut`](splitn-and-splitn-mut.md).
- Open when cutting a slice at matching elements into at most `n` parts, counted from the back. [`slice`: `rsplitn` and `rsplitn_mut`](rsplitn-and-rsplitn-mut.md).
- Open when dividing a slice in two around the first or last matching element, such as a key and value separator. [`slice`: `split_once` and `rsplit_once`](split-once-and-rsplit-once.md).
- Open when a shared slice variable should give up its front or back range, as `..3` or `2..`, and keep the rest. [`slice`: `split_off`](split-off.md).
- Open when a mutable slice variable should give up its front or back range and keep the rest, for example to hand out parts of a buffer. [`slice`: `split_off_mut`](split-off-mut.md).
- Open when a slice variable should shrink by one element at an end while the code keeps a reference to the removed element. [`slice`: `split_off_first`, `split_off_last` and their `_mut` forms](split-off-first-and-split-off-last.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
