# `std::mem::Assume` struct, its fields and constants

- Open when a `TransmuteFrom` bound fails and one of the compiler's checks must be taken over by the caller. [`std::mem::Assume` struct and its `alignment`, `lifetimes` and `safety` fields](assume-struct-and-fields.md).
- Open when transmuting into a type with its own invariant or with invalid bit patterns, after checking the source value. [`Assume`: overriding the `safety` and `validity` checks](safety-and-validity-examples.md).
- Open when naming a single assumption, or none, as the const argument of a transmute. [`Assume`: `NOTHING`, `ALIGNMENT`, `LIFETIMES`, `SAFETY` and `VALIDITY`](preset-constants.md).
- Open when several assumptions must be merged, or one removed from a set in a generic bound. [`Assume`: combining with `and` and `but_not`](and-and-but-not.md).
- Open when a bound or conversion depends on which traits `Assume` implements. [Traits implemented by `Assume`](implemented-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
