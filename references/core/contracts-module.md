# `core::contracts`: `requires`, `ensures` and `build_check_ensures`

## `contracts` module

Module `core::contracts`. Nightly-only: `contracts`.

Unstable module containing the unstable contracts lang items and attribute macros.

## `build_check_ensures`

```rust
pub const fn build_check_ensures<Ret, C>(cond: C) -> C
where
    C: Fn(&Ret) -> bool + Copy + 'static,
```

`core::contracts::build_check_ensures`. Nightly-only: `contracts_internals`; const is nightly-only: `contracts`.

This is an identity function used as part of the desugaring of the `#[ensures]` attribute.

This is an existing hack to allow users to omit the type of the return value in their ensures
attribute.

Ideally, rustc should be able to generate the type annotation.
The existing lowering logic makes it rather hard to add the explicit type annotation,
while the function call is fairly straight forward.

## `ensures!`

```rust
#[contracts_ensures]
```

`core::contracts::ensures`. Nightly-only: `contracts`.

Attribute macro applied to a function to give it a post-condition.

The attribute carries an argument token-tree which is
eventually parsed as a unary closure expression that is
invoked on a reference to the return value.

## `requires!`

```rust
#[contracts_requires]
```

`core::contracts::requires`. Nightly-only: `contracts`.

Attribute macro applied to a function to give it a precondition.

The attribute carries an argument token-tree which is
eventually parsed as an boolean expression with access to the
function's formal parameters

Source: [`contracts.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/contracts.rs), [`macros`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/macros/mod.rs).
