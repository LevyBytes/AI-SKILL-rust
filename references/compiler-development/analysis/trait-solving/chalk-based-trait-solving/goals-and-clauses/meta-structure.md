# Goals and clauses: the meta structure

In logic programming terms, a **goal** is something that you must
prove and a **clause** is something that you know is true. As
described in the [lowering to logic](../lowering-to-logic/rust-traits-as-inference-rules.md)
chapter, Rust's trait solver is based on an extension of hereditary
harrop (HH) clauses, which extend traditional Prolog Horn clauses with
a few new superpowers.

## Goals and clauses meta structure

In Rust's solver, **goals** and **clauses** have the following forms
(note that the two definitions reference one another):

```text
Goal = DomainGoal           // defined in the section below
        | Goal && Goal
        | Goal || Goal
        | exists<K> { Goal }   // existential quantification
        | forall<K> { Goal }   // universal quantification
        | if (Clause) { Goal } // implication
        | true                 // something that's trivially true
        | ambiguous            // something that's never provable

Clause = DomainGoal
        | Clause :- Goal     // if can prove Goal, then Clause is true
        | Clause && Clause
        | forall<K> { Clause }

K = <type>     // a "kind"
    | <lifetime>
```

The proof procedure for these sorts of goals is actually quite
straightforward.  Essentially, it's a form of depth-first search. The
paper
["A Proof Procedure for the Logic of Hereditary Harrop Formulas"](https://rust-lang.github.io/chalk/book/bibliography.html#pphhf)
gives the details.

In terms of code, these types are defined in
[`rustc_middle/src/traits/mod.rs`](https://github.com/rust-lang/rust/blob/HEAD/compiler/rustc_middle/src/traits/mod.rs) in rustc, and in
[`chalk-ir/src/lib.rs`](https://github.com/rust-lang/chalk/blob/master/chalk-ir/src/lib.rs) in chalk.

## Incomplete chapter

Some topics yet to be written:

- Elaborate on the proof procedure
- SLG solving – introduce negative reasoning

Source: [`goals-and-clauses`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/traits/goals-and-clauses.md).
