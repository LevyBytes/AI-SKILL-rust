# `std::iter::DoubleEndedIterator` trait

- Open when `rev()` should work on a custom iterator, or items are taken from both ends until they meet. [`std::iter::DoubleEndedIterator` trait](double-ended-iterator-trait.md).
- Open when items are taken from the end one at a time, also mixed with `next` from the front. [`DoubleEndedIterator`: `next_back`](next-back.md).
- Open when the last `N` items should come off as an array. [`DoubleEndedIterator`: `next_chunk_back`](next-chunk-back.md).
- Open when items at the end are skipped without looking at them, and a shortfall must be reported. [`DoubleEndedIterator`: `advance_back_by`](advance-back-by.md).
- Open when the item at a position counted from the end is wanted. [`DoubleEndedIterator`: `nth_back`](nth-back.md).
- Open when an accumulator runs from the last item to the first and may stop early on failure. [`DoubleEndedIterator`: `try_rfold`](try-rfold.md).
- Open when an accumulator runs from the last item to the first, such as a right-associative expression. [`DoubleEndedIterator`: `rfold`](rfold.md).
- Open when the last item that matches a condition is wanted. [`DoubleEndedIterator`: `rfind`](rfind.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
