# Defining a dataflow analysis: the `Analysis` trait

A dataflow analysis is defined by the [`Analysis`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_mir_dataflow/trait.Analysis.html) trait.
In addition to the type of the dataflow state, this trait defines the initial value of that state
at entry to each block, as well as the direction of the analysis, either forward or backward.
The domain of your dataflow analysis must be a [lattice](<https:/en.wikipedia.org/wiki/Lattice_(order)>)
(strictly speaking a join-semilattice) with a well-behaved `join` operator.
See documentation for the [`lattice`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_mir_dataflow/lattice/index.html) module, as well as the [`JoinSemiLattice`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_mir_dataflow/lattice/trait.JoinSemiLattice.html)
trait, for more information.

## Transfer Functions and Effects

The dataflow framework in `rustc` allows each statement (and terminator) inside
a basic block to define its own transfer function.
For brevity, these individual transfer functions are known as "effects".
Each effect is applied successively in dataflow order,
and together they define the transfer function for the entire basic block.
It's also possible to define an effect for
particular outgoing edges of some terminators (e.g.
[`apply_call_return_effect`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_mir_dataflow/trait.Analysis.html#tymethod.apply_call_return_effect) for the `success` edge of a `Call` terminator).
Collectively, these are referred to as "per-edge effects".

## "Before" Effects

Observant readers of the documentation may notice that there are actually *two*
possible effects for each statement and terminator, the "before" effect and the
unprefixed (or "primary") effect.
The "before" effects are applied immediately
before the unprefixed effect **regardless of the direction of the analysis**.
In other words, a backward analysis will apply the "before" effect and then the
"primary" effect when computing the transfer function for a basic block, just
like a forward analysis.

The vast majority of analyses should use only the unprefixed effects: Having
multiple effects for each statement makes it difficult for consumers to know
where they should be looking.
However, the "before" variants can be useful in
some scenarios, such as when the effect of the right-hand side of an assignment
statement must be considered separately from the left-hand side.

## Convergence

Your analysis must converge to "fixpoint", otherwise it will run forever.
Converging to fixpoint is just another way of saying "reaching equilibrium".
In order to reach equilibrium, your analysis must obey some laws.
One of the laws it must obey is that the bottom value[^bottom-purpose] joined with some
other value equals the second value.
Or, as an equation:

> *bottom* join *x* = *x*

Another law is that your analysis must have a "top value" such that

> *top* join *x* = *top*

Having a top value ensures that your semilattice has a finite height, and the
law state above ensures that once the dataflow state reaches top, it will no
longer change (the fixpoint will be top).

[^bottom-purpose]: The bottom value's primary purpose is as the initial dataflow state. Each basic block's entry state is initialized to bottom before the analysis starts.

Source: [`dataflow`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/mir/dataflow.md#defining-a-dataflow-analysis).
