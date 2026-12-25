# `if_let_rescope` lint (allowed by default): meaning and explanation

## if-let-rescope

The `if_let_rescope` lint detects cases where a temporary value with
significant drop is generated on the right hand side of `if let`
and suggests a rewrite into `match` when possible.

## Explanation

With Edition 2024, temporaries generated while evaluating `if let`s
will be dropped before the `else` block.
This lint captures a possible change in runtime behaviour due to
a change in sequence of calls to significant `Drop::drop` destructors.

A significant [`Drop::drop`](../../../core/ops/drop-trait/drop-trait.md)
destructor here refers to an explicit, arbitrary implementation of the `Drop` trait on the type
with exceptions including `Vec`, `Box`, `Rc`, `BTreeMap` and `HashMap`
that are marked by the compiler otherwise so long that the generic types have
no significant destructor recursively.
In other words, a type has a significant drop destructor when it has a `Drop` implementation
or its destructor invokes a significant destructor on a type.
Since we cannot completely reason about the change by just inspecting the existence of
a significant destructor, this lint remains only a suggestion and is set to `allow` by default.

Whenever possible, a rewrite into an equivalent `match` expression that
observe the same order of calls to such destructors is proposed by this lint.
Authors may take their own discretion whether the rewrite suggestion shall be
accepted, or rejected to continue the use of the `if let` expression.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#if-let-rescope).
