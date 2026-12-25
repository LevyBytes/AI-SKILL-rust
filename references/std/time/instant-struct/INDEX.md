# `std::time::Instant` struct, with its methods and its trait implementations

- Open when reading the declaration and main documentation of `Instant`, a measurement of a monotonically nondecreasing clock. [`std::time::Instant` struct](instant-struct.md).
- Open when adding a very long duration panics on one operating system only, or asking which clock `now` reads. [`std::time::Instant`: platform differences, system calls and monotonicity](os-specific-behaviors-and-system-calls.md).
- Open when timing how long a piece of code takes. [`Instant`: `now` and `elapsed`](now-and-elapsed.md).
- Open when subtracting two time points whose order is uncertain. [`Instant`: `duration_since`, `checked_duration_since` and `saturating_duration_since`](duration-since-with-checked-and-saturating-forms.md).
- Open when computing a deadline from a `Duration`, or when that addition panics on overflow. [`Instant`: `checked_add`, `checked_sub` and the `+` and `-` operators](checked-add-checked-sub-and-operators.md).
- Open when a bound or conversion depends on which traits `Instant` implements. [Traits implemented by `Instant`](implemented-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
