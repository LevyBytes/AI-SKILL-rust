# `String`: capacity

- Open when code asks how many bytes a string can hold before it reallocates. [`String`: `capacity`](capacity.md).
- Open when a string should grow once before many appends, with room to spare for later ones. [`String`: `reserve`](reserve.md).
- Open when a string should grow by a known number of bytes without deliberate over-allocation. [`String`: `reserve_exact`](reserve-exact.md).
- Open when running out of memory while text grows must return a `TryReserveError` instead of aborting. [`String`: fallible reservation with `try_reserve` and `try_reserve_exact`](try-reserve-and-try-reserve-exact.md).
- Open when a string holds more memory than its text needs and the excess should go. [`String`: releasing capacity with `shrink_to_fit` and `shrink_to`](shrink-to-fit-and-shrink-to.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
