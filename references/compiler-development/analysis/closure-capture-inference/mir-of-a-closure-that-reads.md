# Closure capture inference: a capture by shared reference

This section describes how rustc handles closures.
Closures in Rust are effectively "desugared" into structs that contain the values they use (or
references to the values they use) from their creator's stack frame.
rustc has the job of figuring out which values a closure uses and how, so it can decide
whether to capture a given variable by shared reference, mutable reference, or by move.
rustc also has to figure out which of the closure traits ([`Fn`](../../../core/ops/closure-traits/fn-trait.md),
[`FnMut`](../../../core/ops/closure-traits/fn-mut-trait.md), or [`FnOnce`](../../../core/ops/closure-traits/fn-once-trait.md)) a closure is capable of implementing.

Let's start with a few examples:

## Example 1

To start, let's take a look at how the closure in the following example is desugared:

```rust
fn closure(f: impl Fn()) {
    f();
}

fn main() {
    let x: i32 = 10;
    closure(|| println!("Hi {}", x));  // The closure just reads x.
    println!("Value of x after return {}", x);
}
```

Let's say the above is the content of a file called `immut.rs`.
If we compile `immut.rs` using the following command,
the [`-Z dump-mir=all`](../../source-code-representation/the-mir-mid-level-ir/queries-and-passes.md) flag will cause
`rustc` to generate and dump the [MIR](../../source-code-representation/the-mir-mid-level-ir/introduction-and-data-types.md) to a directory called `mir_dump`.

```console
> rustc +stage1 immut.rs -Z dump-mir=all
```

After we run this command, we will see a newly generated directory in our
current working directory called `mir_dump`, which will contain several files.
If we look at file `rustc.main.-------.mir_map.0.mir`, we will find, among other things,
it also contains this line:

```rust,ignore
_4 = &_1;
_3 = [closure@immut.rs:7:13: 7:36] { x: move _4 };
```

Note that in the MIR examples in this chapter, `_1` is `x`.

Here in first line `_4 = &_1;`,
the `mir_dump` tells us that `x` was borrowed as an immutable reference.
This is what we would hope as our closure just reads `x`.

Source: [`closure`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/closure.md).
