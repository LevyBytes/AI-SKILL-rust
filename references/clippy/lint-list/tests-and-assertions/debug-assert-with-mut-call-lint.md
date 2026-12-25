# `clippy::debug_assert_with_mut_call` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.40.0.

Message: mutable arguments in `debug_assert{,_ne,_eq}!`

## What it does

Checks for function/method calls with a mutable
parameter in `debug_assert!`, `debug_assert_eq!` and `debug_assert_ne!` macros.

## Why is this bad?

In release builds `debug_assert!` macros are optimized out by the
compiler.
Therefore mutating something in a `debug_assert!` macro results in different behavior
between a release and debug build.

## Example

```rust,ignore
debug_assert_eq!(vec![3].pop(), Some(3));

// or

# let mut x = 5;
# fn takes_a_mut_parameter(_: &mut u32) -> bool { unimplemented!() }
debug_assert!(takes_a_mut_parameter(&mut x));
```

Source: [`mutable_debug_assertion.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/mutable_debug_assertion.rs#L11).
