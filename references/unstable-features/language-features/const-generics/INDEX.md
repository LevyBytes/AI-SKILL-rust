# Unstable language features: const generics

- Open when nightly code uses the `adt_const_params` feature: allows for using more complex types for const parameters, such as structs or enums. [`adt_const_params` language feature](adt-const-params-feature.md).
- Open when nightly code uses the `generic_const_exprs` feature: allows non-trivial generic constants which have to be shown to successfully evaluate to a value. [`generic_const_exprs` language feature](generic-const-exprs-feature.md).
- Open when nightly code uses the `generic_const_items` feature: allows generic parameters and where-clauses on free & associated const items. [`generic_const_items` language feature](generic-const-items-feature.md).
- Open when a generic argument or constant must stay visible to the type system instead of becoming an opaque expression. [`gca_min_const_items` language feature: the `gca!` macro and direct const items](gca-min-const-items-feature.md).
- Open when array lengths come from trait constants: the same code with `gca!` and with `generic_const_exprs`, and const functions. [`gca_min_const_items` language feature: Examples](gca-min-const-items-examples.md).
- Open when nightly code uses the `gca_const_items` feature: allows using generics in more complex const expressions, based on definitional equality. [`gca_const_items` language feature](gca-const-items-feature.md).
- Open when nightly code uses the `gca_macroless_args` feature: enables using `#![feature(gca_min_const_items)]` without the `gca!` macro. [`gca_macroless_args` language feature](gca-macroless-args-feature.md).
- Open when nightly code uses the `gca_macroless_items` feature: enables implementing const items under `#![feature(gca_min_const_items)]` and `#![feature(gca_const_items)]`. [`gca_macroless_items` language feature](gca-macroless-items-feature.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
