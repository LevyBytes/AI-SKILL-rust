# Universal regions: lifetime parameters and `'static`

- Open when code needs the free regions of a MIR body and the `'a: 'b` relations known from where clauses. [`UniversalRegions` and `UniversalRegionRelations`](universal-regions-struct.md).
- Open when asking why every lifetime is an `ReVar` and what the inferred value of a lifetime parameter stands for. [Universal regions as region variables: index range, `end('a)` and liveness](values-and-liveness.md).
- Open when a function body needs `'a: 'b` but its signature does not declare it. [Detecting undeclared outlives relations: `check_universal_regions`](detecting-errors.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
