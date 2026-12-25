# Tips for embedded C developers

- Open when `#ifdef` blocks should become Cargo features and `cfg`. [Tips for embedded C developers: Preprocessor and Compile-Time Code Selection](compile-time-code-selection.md).
- Open when an array size depends on a feature or a calculation. [Compile-Time Sizes and Computation with `const fn`](compile-time-sizes-and-computation.md).
- Open when a `#define` macro needs a Rust counterpart that works on syntax and not on text. [Preprocessor: Macros](macros-in-place-of-the-preprocessor.md).
- Open when a Makefile step such as generating a linker script must move to Cargo. [Build System: `build.rs` and cross-compiling](build-system.md).
- Open when an index loop over a buffer costs bounds checks. [Iterators vs Array Access](iterators-vs-array-access.md).
- Open when asking when raw pointers are needed at all and when references do. [Tips for embedded C developers: References vs Pointers](references-compared-with-pointers.md).
- Open when a C variable marked `volatile` signals between an interrupt and the main loop. [Volatile Access with `read_volatile` and `write_volatile`](volatile-access.md).
- Open when a memory layout allows no padding between fields, although some are then unaligned. [Packed and Aligned Types: packing a struct with `repr(packed)`](packing-a-struct-with-repr-packed.md).
- Open when a buffer must start at a boundary such as a multiple of 4096 bytes. [Aligning a type with `repr(align)`](aligning-a-type-with-repr-align.md).
- Open when wanting further reading on pointers, C interoperability and embedded questions. [Other Resources for C programmers](other-resources.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
