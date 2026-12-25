# Unsafe Rust

- Open when asking which five actions an `unsafe` block permits and what it does not switch off. [Unsafe Rust: Performing Unsafe Superpowers](unsafe-superpowers.md).
- Open when making `*const T` and `*mut T` with `&raw`, or a pointer to an arbitrary address. [Dereferencing a Raw Pointer: Creating raw pointers in safe code](creating-raw-pointers-in-safe-code.md).
- Open when reading through `*r1`, and asking why raw pointers exist next to references. [Dereferencing raw pointers in an unsafe block](dereferencing-raw-pointers-in-an-unsafe-block.md).
- Open when the compiler reports E0133, call to unsafe function requires an unsafe block. [Calling an Unsafe Function or Method](calling-an-unsafe-function-or-method.md).
- Open when E0499 appears for two mutable borrows of different halves of a slice. [Creating a Safe Abstraction over Unsafe Code: `split_at_mut` rejected in safe Rust](split-at-mut-rejected-in-safe-rust.md).
- Open when wrapping `from_raw_parts_mut` in a function that callers may use without `unsafe`. [`split_at_mut` written with unsafe code](split-at-mut-written-with-unsafe-code.md).
- Open when declaring a C function in an `unsafe extern "C"` block or marking it `safe`. [Using `extern` Functions to Call External Code](using-extern-functions-to-call-external-code.md).
- Open when a C program should link against a function written in Rust. [Calling Rust Functions from Other Languages with `no_mangle`](calling-rust-functions-from-other-languages.md).
- Open when a global counter in `static mut` needs `unsafe`, or comparing statics with constants. [Accessing or Modifying a Mutable Static Variable](accessing-or-modifying-a-mutable-static-variable.md).
- Open when a trait has an invariant that the compiler cannot verify. [Implementing an Unsafe Trait with `unsafe impl`](implementing-an-unsafe-trait.md).
- Open when a type mirrors a C `union` and reading one of its fields needs `unsafe`. [Accessing Fields of a Union](accessing-fields-of-a-union.md).
- Open when testing for undefined behavior with `cargo +nightly miri`, or deciding whether `unsafe` is justified. [Using Miri to Check Unsafe Code and Using Unsafe Code Correctly](using-miri-to-check-unsafe-code.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
