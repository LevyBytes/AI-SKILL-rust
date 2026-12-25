# Working With Uninitialized Memory

- Open when the compiler reports use of a possibly uninitialized variable, or a `let` gets its value in later branches. [Working With Uninitialized Memory: Checked Uninitialized Memory](reads-before-initialization.md).
- Open when a variable is assigned in one branch or in a loop, or reinitialized after a move. [Conditional initialization and moved values](conditional-initialization-and-moved-values.md).
- Open when asking how the program knows at run time whether a conditionally moved value must be dropped. [Drop Flags](drop-flags.md).
- Open when elements should be written one by one before the array is read. [Unchecked Uninitialized Memory: initializing an array with `MaybeUninit`](initializing-an-array-with-maybe-uninit.md).
- Open when choosing between `ptr::write`, `ptr::copy` and `ptr::copy_nonoverlapping`, or making a field pointer with `&raw mut`. [Writing uninitialized memory with `ptr` functions](writing-uninitialized-memory-with-ptr-functions.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
