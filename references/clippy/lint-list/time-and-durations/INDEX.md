# `Duration` and `Instant`

- Open when Clippy reports `clippy::duration_suboptimal_units`, which flags a `Duration` built from a small unit, such as `from_secs(3600)`, where a larger unit would be clearer. [`clippy::duration_suboptimal_units` (pedantic)](duration-suboptimal-units-lint.md).
- Open when Clippy reports `clippy::duration_subsec`, which flags milliseconds or microseconds computed by hand from `subsec_nanos()` or another `Duration` method. [`clippy::duration_subsec` (complexity)](duration-subsec-lint.md).
- Open when Clippy reports `clippy::manual_instant_elapsed`, which flags `Instant::now() - earlier`, where `earlier.elapsed()` would do. [`clippy::manual_instant_elapsed` (pedantic)](manual-instant-elapsed-lint.md).
- Open when Clippy reports `clippy::unchecked_time_subtraction`, which flags `-` between an `Instant` and a `Duration` or between two `Duration` values, which panics below zero. [`clippy::unchecked_time_subtraction` (pedantic)](unchecked-time-subtraction-lint.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
