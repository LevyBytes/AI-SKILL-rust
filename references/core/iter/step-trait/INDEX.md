# `std::iter::Step` trait, with its methods

- Open when a type has successors and predecessors and should say so. [`std::iter::Step` trait](step-trait.md).
- Open when the length of a custom range is computed for `size_hint`. [`Step`: `steps_between`](steps-between.md).
- Open when a range value moves by a count and overflow may panic, wrap or saturate. [`Step`: `forward` and `backward`](forward-and-backward.md).
- Open when a range type must be implemented, and moving past its limits returns `None`. [`Step`: `forward_checked` and `backward_checked`](forward-checked-and-backward-checked.md).
- Open when a move past the limits should give a wrapped value together with a flag. [`Step`: `forward_overflowing` and `backward_overflowing`](forward-overflowing-and-backward-overflowing.md).
- Open when the count is known to stay in range and a mistake is undefined behavior. [`Step`: `forward_unchecked` and `backward_unchecked`](forward-unchecked-and-backward-unchecked.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
