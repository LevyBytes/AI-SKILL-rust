# Type inference

- Open when starting with `infcx`, or asking what "bound region" and "free region" refer to. [Type inference: terminology and creating an `InferCtxt`](inference-context.md).
- Open when asking which kinds of unknowns, such as `?T` or the type of a literal `22`, an inference context stores. [Inference variables: type, integral, float and region](inference-variables.md).
- Open when two types must be unified in the type checker, or `?T <: &'a i32` has to be generalized. [Enforcing equality and subtyping: `infcx.at(...).eq`](equality-and-subtyping.md).
- Open when testing or probing a possibility must leave no inference side effects behind. [Trying equality with `can_eq`, and snapshots](can-eq-and-snapshots.md).
- Open when an `'a: 'b` requirement is recorded during typeck and resolved lexically or by NLL. [Region constraints: collecting and solving them](region-constraints.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
