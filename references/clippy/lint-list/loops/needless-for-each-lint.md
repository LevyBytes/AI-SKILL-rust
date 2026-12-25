# `clippy::needless_for_each` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.53.0.

Message: using `for_each` where a `for` loop would be simpler

## What it does

Checks for usage of `for_each` that would be more simply written as a
`for` loop.

## Why is this bad?

`for_each` may be used after applying iterator transformers like
`filter` for better readability and performance. It may also be used to fit a simple
operation on one line.
But when none of these apply, a simple `for` loop is more idiomatic.

## Example

```rust,no_run
let v = vec![0, 1, 2];
v.iter().for_each(|elem| {
    println!("{elem}");
})
```

Use instead:

```rust,no_run
let v = vec![0, 1, 2];
for elem in &v {
    println!("{elem}");
}
```

## Known Problems

When doing things such as:

```rust,ignore
let v = vec![0, 1, 2];
v.iter().for_each(|elem| unsafe {
    libc::printf(c"%d\n".as_ptr(), elem);
});
```

This lint will not trigger.

Source: [`needless_for_each.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/needless_for_each.rs#L13).
