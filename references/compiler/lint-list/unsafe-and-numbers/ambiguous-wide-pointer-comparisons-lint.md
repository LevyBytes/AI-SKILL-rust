# `ambiguous_wide_pointer_comparisons` lint (warn by default)

The `ambiguous_wide_pointer_comparisons` lint checks comparison
of `*const/*mut ?Sized` as the operands.

## Example

```rust
# struct A;
# struct B;

# trait T {}
# impl T for A {}
# impl T for B {}

let ab = (A, B);
let a = &ab.0 as *const dyn T;
let b = &ab.1 as *const dyn T;

let _ = a == b;
```

This will produce:

```text
warning: ambiguous wide pointer comparison, the comparison includes metadata which may not be expected
  --> lint_example.rs:13:9
   |
13 | let _ = a == b;
   |         ^^^^^^
   |
   = note: `#[warn(ambiguous_wide_pointer_comparisons)]` on by default
help: use `std::ptr::addr_eq` or untyped pointers to only compare their addresses
   |
13 - let _ = a == b;
13 + let _ = std::ptr::addr_eq(a, b);
   |
```

## Explanation

The comparison includes metadata which may not be expected.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#ambiguous-wide-pointer-comparisons).
