# `clippy::swap_with_temporary` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.88.0.

Message: detect swap with a temporary value

## What it does

Checks for usage of `std::mem::swap` with temporary values.

## Why is this bad?

Storing a new value in place of a temporary value which will
be dropped right after the `swap` is an inefficient way of performing
an assignment. The same result can be achieved by using a regular
assignment.

## Examples

```rust,no_run
fn replace_string(s: &mut String) {
    std::mem::swap(s, &mut String::from("replaced"));
}
```

Use instead:

```rust,no_run
fn replace_string(s: &mut String) {
    *s = String::from("replaced");
}
```

Also, swapping two temporary values has no effect, as they will
both be dropped right after swapping them. This is likely an indication
of a bug. For example, the following code swaps the references to
the last element of the vectors, instead of swapping the elements
themselves:

```rust,no_run
fn bug(v1: &mut [i32], v2: &mut [i32]) {
    // Incorrect: swapping temporary references (`&mut &mut` passed to swap)
    std::mem::swap(&mut v1.last_mut().unwrap(), &mut v2.last_mut().unwrap());
}
```

Use instead:

```rust,no_run
fn correct(v1: &mut [i32], v2: &mut [i32]) {
    std::mem::swap(v1.last_mut().unwrap(), v2.last_mut().unwrap());
}
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L4027).
