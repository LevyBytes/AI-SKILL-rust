# `must_not_suspend` lint (allowed by default)

The `must_not_suspend` lint guards against values that shouldn't be held across suspend points
(`.await`)

## Example

```rust
#![feature(must_not_suspend)]
#![warn(must_not_suspend)]

#[must_not_suspend]
struct SyncThing {}

async fn yield_now() {}

pub async fn uhoh() {
    let guard = SyncThing {};
    yield_now().await;
    let _guard = guard;
}
```

This will produce:

```text
warning: `SyncThing` held across a suspend point, but should not be
  --> lint_example.rs:11:9
   |
11 |     let guard = SyncThing {};
   |         ^^^^^
12 |     yield_now().await;
   |                 ----- the value is held across this suspend point
   |
help: consider using a block (`{ ... }`) to shrink the value's scope, ending before the suspend point
  --> lint_example.rs:11:9
   |
11 |     let guard = SyncThing {};
   |         ^^^^^
note: the lint level is defined here
  --> lint_example.rs:2:9
   |
 2 | #![warn(must_not_suspend)]
   |         ^^^^^^^^^^^^^^^^
```

## Explanation

The `must_not_suspend` lint detects values that are marked with the `#[must_not_suspend]`
attribute being held across suspend points. A "suspend" point is usually a `.await` in an async
function.

This attribute can be used to mark values that are semantically incorrect across suspends
(like certain types of timers), values that have async alternatives, and values that
regularly cause problems with the `Send`-ness of async fn's returned futures (like
`MutexGuard`'s)

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#must-not-suspend).
