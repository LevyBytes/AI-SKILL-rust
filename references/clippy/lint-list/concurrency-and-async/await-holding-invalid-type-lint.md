# `clippy::await_holding_invalid_type` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.62.0.

Message: holding a type across an await point which is not allowed to be held as per the configuration

## What it does

Allows users to configure types which should not be held across await
suspension points.

## Why is this bad?

There are some types which are perfectly safe to use concurrently from
a memory access perspective, but that will cause bugs at runtime if
they are held in such a way.

## Example

```toml
await-holding-invalid-types = [
  # You can specify a type name
  "CustomLockType",
  # You can (optionally) specify a reason
  { path = "OtherCustomLockType", reason = "Relies on a thread local" }
]
```

```rust,no_run
# async fn baz() {}
struct CustomLockType;
struct OtherCustomLockType;
async fn foo() {
  let _x = CustomLockType;
  let _y = OtherCustomLockType;
  baz().await; // Lint violation
}
```

## Configuration

- [`await-holding-invalid-types`](../../configuration/lint-configuration/send-await-mutability-and-unsafe-macro-options.md#await-holding-invalid-types): The list of types which may not be held across an await point. (default: `[]`)

Source: [`await_holding_invalid.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/await_holding_invalid.rs#L13).
