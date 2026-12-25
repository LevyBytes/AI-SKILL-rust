# Intrinsics for compile-time evaluation

- Open when a const function needs one implementation during constant evaluation and another at runtime. [`std::intrinsics::const_eval_select`: separate compile-time and runtime code](const-eval-select-function.md).
- Open when a faster path is worth taking only if the optimizer already knows an argument's value, and the answer may vary. [`std::intrinsics::is_val_statically_known`: testing for a known constant](is-val-statically-known-function.md).
- Open when constant evaluation needs heap memory, has to free it, or must leave it behind as immutable global data. [Compile-time heap: `const_allocate`, `const_deallocate` and `const_make_global`](const-allocate-and-const-deallocate.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
