# Wildcard pattern bindings: rest patterns, arrays and slices

r[type.closure.capture.precision.wildcard.fields]
Fields matched against [RestPattern](../../../patterns/rest-pattern.md) (`..`) or [StructPatternEtCetera](../../../patterns/struct-pattern-fields-and-shorthand.md) (also `..`) are not read, and those fields are not captured.

```rust,no_run
struct S; // A non-`Copy` type.
let x = (S, S);
let c = || {
    let (x0, ..) = x;  // Captures `x.0` by `ByValue`.
};
// Only the first tuple field was captured by the closure.
x.1; // OK: `x.1` can be moved here.
c();
```

r[type.closure.capture.precision.wildcard.array-slice]
Partial captures of arrays and slices are not supported; the entire slice or array is always captured even if used with wildcard pattern matching, indexing, or sub-slicing.

```rust,compile_fail,E0382
struct S; // A non-`Copy` type.
let mut x = [S, S];
let c = || {
    let [x0, _] = x; // Captures all of `x` by `ByValue`.
};
let _ = &mut x[1]; // ERROR: Borrow of moved value.
```

r[type.closure.capture.precision.wildcard.initialized]
Values that are matched with wildcards must still be initialized.

```rust,compile_fail,E0381
let x: u8;
let c = || {
    let _ = x; // ERROR: Binding `x` isn't initialized.
};
```

Source: [`closure`](https://doc.rust-lang.org/1.100.1/reference/types/closure.html#wildcard-pattern-bindings).
