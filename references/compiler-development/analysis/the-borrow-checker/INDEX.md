# The borrow checker

- Open when finding where `mir_borrowck` runs type check, region inference and the walk that reports errors. [MIR borrow check: what it enforces and its major phases](mir-borrow-check.md).
- Open when borrowck decides whether a variable or field is initialized, moved out of or partly moved. [Tracking moves and initialization](tracking-moves-and-initialization/INDEX.md).
- Open when lifetime constraints are collected from MIR, or MIR typeck fails after HIR typeck succeeded. [The MIR type-check: region uniquification and user types](the-mir-type-check.md).
- Open when changing or debugging how lifetimes get their values and how region errors are found. [Region inference (NLL)](region-inference/INDEX.md).
- Open when `vec.push(vec.len())` style calls are accepted or rejected, or autoref borrows are checked. [Two-phase borrows: reservation and activation](two-phase-borrows.md).
- Open when a value is dropped while its type holds references that are no longer live. [Drop check](drop-check/INDEX.md).
- Open when `-Z dump-mir-graphviz=yes` output or the `.regioncx.all.dot` files must be read. [Debugging the borrow checker: region constraint graphs and SCCs](region-graph-dumps.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
