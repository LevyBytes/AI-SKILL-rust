# Primitive type `f32`: algebraic operators and what the compiler may reorder

## Algebraic operators

Algebraic operators of the form `a.algebraic_*(b)` allow the compiler to optimize
floating point operations using all the usual algebraic properties of real numbers --
despite the fact that those properties do *not* hold on floating point numbers.
This can give a great performance boost since it may unlock vectorization.

The exact set of optimizations is unspecified but typically allows combining operations,
rearranging series of operations based on mathematical properties, converting between division
and reciprocal multiplication, and disregarding the sign of zero. This means that the results of
elementary operations may have undefined precision, and "non-mathematical" values
such as NaN, +/-Inf, or -0.0 may behave in unexpected ways, but these operations
will never cause undefined behavior.

Algebraic operations are non-deterministic. This means that two invocations of such an operation
with the same inputs may produce different results even within a single program run. No
guarantees are made about the results of individual operations, except that they produce *some*
valid floating-point value. **Unsafe code must not rely on any property of the return value for
soundness.** However, implementations will generally do their best to pick a reasonable tradeoff
between performance and accuracy of the result.

For example:

```rust
# #![allow(unused_assignments)]
# let mut x: f32 = 0.0;
# let a: f32 = 1.0;
# let b: f32 = 2.0;
# let c: f32 = 3.0;
# let d: f32 = 4.0;
x = a.algebraic_add(b).algebraic_add(c).algebraic_add(d);
```

May be rewritten as:

```rust
# #![allow(unused_assignments)]
# let mut x: f32 = 0.0;
# let a: f32 = 1.0;
# let b: f32 = 2.0;
# let c: f32 = 3.0;
# let d: f32 = 4.0;
x = ((a + b) + c) + d; // As written
x = (a + c) + (b + d); // Reordered to shorten critical path and enable vectorization
```

The following example demonstrates the non-determinism:

```rust
# #![allow(unused_assignments)]
# let a: f32 = 1.0;
# let b: f32 = 2.0;
let x1 = a.algebraic_add(b);
let x2 = a.algebraic_add(b);
assert_eq!(x1.to_bits(), x1.to_bits()); // this is guaranteed
# if false {
assert_eq!(x1.to_bits(), x2.to_bits()); // but this may fail
assert!(!x2.is_nan()); // this may also fail, even if there was no NaN input
# }
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1354).
