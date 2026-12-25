# Keywords `async` and `await`

## `async`

Returns a [`Future`](../../core/future/future-trait.md) instead of blocking the current thread.

Use `async` in front of `fn`, `closure`, or a `block` to turn the marked code into a `Future`.
As such the code will not be run immediately, but will only be evaluated when the returned
future is `.await`ed.

We have written an [async book](https://rust-lang.github.io/async-book/) detailing `async`/`await` and trade-offs compared to using threads.

### Control Flow

[`return`](return-keyword.md) statements and [`?`](../../language/statements-and-expressions/expressions/operator-expressions/try-operator-on-option-result-and-control-flow.md) operators within `async` blocks do not cause
a return from the parent function; rather, they cause the `Future` returned by the block to
return with that value.

For example, the following Rust function will return `5`, causing `x` to take the [`!` type](../../language/type-system/types/never-type.md):

```rust
#[expect(unused_variables)]
fn example() -> i32 {
    let x = {
        return 5;
    };
}
```

In contrast, the following asynchronous function assigns a `Future<Output = i32>` to `x`, and
only returns `5` when `x` is `.await`ed:

```rust
async fn example() -> i32 {
    let x = async {
        return 5;
    };

    x.await
}
```

Code using `?` behaves similarly - it causes the `async` block to return a [`Result`](../../core/result/result-enum/result-enum.md) without
affecting the parent function.

Note that you cannot use `break` or `continue` from within an `async` block to affect the
control flow of a loop in the parent function.

Control flow in `async` blocks is documented further in the [async book](https://rust-lang.github.io/async-book/part-guide/more-async-await.html#async-blocks).

### Editions

`async` is a keyword from the 2018 edition onwards.

It is available for use in stable Rust from version 1.39 onwards.

## `await`

Suspend execution until the result of a [`Future`](../../core/future/future-trait.md) is ready.

`.await`ing a future will suspend the current function's execution until the executor
has run the future to completion.

Read the [async book](https://rust-lang.github.io/async-book/) for details on how `async`/`await` and executors work.

### Editions

`await` is a keyword from the 2018 edition onwards.

It is available for use in stable Rust from version 1.39 onwards.

Source: [`keyword_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/keyword_docs.rs#L2573).
