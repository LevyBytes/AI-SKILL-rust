# `rtsan_nonblocking_async` lint (warn by default)

The `rtsan_nonblocking_async` lint detects incompatible use of
[`#[sanitize(realtime = "nonblocking")]`](../../../unstable-features/language-features/macros-and-attributes/sanitize-feature.md) on async functions.

## Example

```rust,no_run
#![feature(sanitize)]

#[sanitize(realtime = "nonblocking")]
async fn x() {}

fn main() {
    x();
}
```

This will produce:

```text
warning: the async executor can run blocking code, without realtime sanitizer catching it
 --> lint_example.rs:3:1
  |
3 | #[sanitize(realtime = "nonblocking")]
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |
  = note: `#[warn(rtsan_nonblocking_async)]` on by default
```

## Explanation

The sanitizer only considers the async function body nonblocking. The executor, which runs on
every `.await` point can run non-realtime code, without the sanitizer catching it.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#rtsan-nonblocking-async).
