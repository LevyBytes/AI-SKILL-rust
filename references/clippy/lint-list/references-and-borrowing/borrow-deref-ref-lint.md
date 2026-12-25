# `clippy::borrow_deref_ref` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.63.0.

Message: deref on an immutable reference returns the same type as itself

## What it does

Checks for `&*(&T)`.

## Why is this bad?

Dereferencing and then borrowing a reference value has no effect in most cases.

## Known problems

False negative on such code:

```rust,no_run
let x = &12;
let addr_x = &x as *const _ as usize;
let addr_y = &&*x as *const _ as usize; // assert ok now, and lint triggered.
                                        // But if we fix it, assert will fail.
assert_ne!(addr_x, addr_y);
```

## Example

```rust,no_run
let s = &String::new();

let a: &String = &* s;
```

Use instead:

```rust,no_run
# let s = &String::new();
let a: &String = s;
```

Source: [`borrow_deref_ref.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/borrow_deref_ref.rs#L15).
