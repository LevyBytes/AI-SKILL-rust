# `Arc`: raw pointers

- Open when a raw pointer that `into_raw` returned is turned back into an `Arc`. [`Arc`: `from_raw`](from-raw.md).
- Open when code needs the address of a shared value, with or without giving up ownership of one reference. [`Arc`: getting a raw pointer with `into_raw`, `as_ptr` and `into_raw_with_allocator`](into-raw-as-ptr-and-into-raw-with-allocator.md).
- Open when one owner is added or released while only a raw pointer to the shared value is at hand. [`Arc`: `increment_strong_count` and `decrement_strong_count` on a raw pointer](increment-and-decrement-strong-count.md).
- Open when only a raw pointer to a shared value is at hand and the number of owners is needed. [`Arc`: `strong_count_from_raw`](strong-count-from-raw.md).
- Open when a raw pointer to a shared value in a custom allocator is turned back into an owner. [`Arc`: `from_raw_in`](from-raw-in.md).
- Open when one owner of a value in a custom allocator is added or released through its raw pointer. [`Arc`: `increment_strong_count_in` and `decrement_strong_count_in` on a raw pointer](increment-and-decrement-strong-count-in.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
