# `async_fn_in_trait` lint (warn by default)

The `async_fn_in_trait` lint detects use of `async fn` in the
definition of a publicly-reachable trait.

## Example

```rust
pub trait Trait {
    async fn method(&self);
}
# fn main() {}
```

This will produce:

```text
warning: use of `async fn` in public traits is discouraged as auto trait bounds cannot be specified
 --> lint_example.rs:2:5
  |
2 |     async fn method(&self);
  |     ^^^^^
  |
  = note: you can suppress this lint if you plan to use the trait only in your own code, or do not care about auto traits like `Send` on the `Future`
  = note: `#[warn(async_fn_in_trait)]` on by default
help: you can alternatively desugar to a normal `fn` that returns `impl Future` and add any desired bounds such as `Send`, but these cannot be relaxed without a breaking API change
  |
2 -     async fn method(&self);
2 +     fn method(&self) -> impl std::future::Future<Output = ()> + Send;
  |
```

## Explanation

When `async fn` is used in a trait definition, the trait does not
promise that the opaque [`Future`](../../../core/future/future-trait.md) returned by the associated function
or method will implement any [auto traits](../../../language/special-types-and-traits/send-sync-auto-traits-and-sized.md#auto-traits) such as [`Send`](../../../core/marker/send-trait.md). This may
be surprising and may make the associated functions or methods on the
trait less useful than intended. On traits exposed publicly from a
crate, this may affect downstream crates whose authors cannot alter
the trait definition.

For example, this code is invalid:

```rust,compile_fail
pub trait Trait {
    async fn method(&self) {}
}

fn test<T: Trait>(x: T) {
    fn spawn<T: Send>(_: T) {}
    spawn(x.method()); // Not OK.
}
```

This lint exists to warn authors of publicly-reachable traits that
they may want to consider desugaring the `async fn` to a normal `fn`
that returns an opaque `impl Future<..> + Send` type.

For example, instead of:

```rust
pub trait Trait {
    async fn method(&self) {}
}
```

The author of the trait may want to write:

```rust
use core::future::Future;
pub trait Trait {
    fn method(&self) -> impl Future<Output = ()> + Send { async {} }
}
```

This still allows the use of `async fn` within impls of the trait.
However, it also means that the trait will never be compatible with
impls where the returned [`Future`](../../../core/future/future-trait.md) of the method does not implement
`Send`.

Conversely, if the trait is used only locally, if it is never used in
generic functions, or if it is only used in single-threaded contexts
that do not care whether the returned [`Future`](../../../core/future/future-trait.md) implements [`Send`](../../../core/marker/send-trait.md),
then the lint may be suppressed.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#async-fn-in-trait).
