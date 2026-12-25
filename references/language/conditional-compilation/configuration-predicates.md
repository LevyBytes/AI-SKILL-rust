# Conditional compilation: configuration predicates with `all`, `any` and `not`

r[cfg]

r[cfg.syntax]

```grammar,configuration
ConfigurationPredicate ->
      ConfigurationOption
    | ConfigurationAll
    | ConfigurationAny
    | ConfigurationNot
    | `true`
    | `false`

ConfigurationOption ->
    IDENTIFIER ( `=` ( STRING_LITERAL | RAW_STRING_LITERAL ) )?

ConfigurationAll ->
    `all` `(` ConfigurationPredicateList? `)`

ConfigurationAny ->
    `any` `(` ConfigurationPredicateList? `)`

ConfigurationNot ->
    `not` `(` ConfigurationPredicate `)`

ConfigurationPredicateList ->
    ConfigurationPredicate (`,` ConfigurationPredicate)* `,`?
```

r[cfg.intro]
*Conditionally compiled source code* is source code that is compiled only under certain conditions.

r[cfg.attributes-macro]
Source code can be made conditionally compiled using the [`cfg`](the-cfg-attribute.md) and [`cfg_attr`](the-cfg-attr-attribute.md#the-cfg_attr-attribute) [attributes](../attributes/attributes.md) and the built-in [`cfg!`](the-cfg-macro.md#the-cfg-macro) and [`cfg_select!`](the-cfg-select-macro.md#the-cfg_select-macro) [macros](../macros/macros-and-macro-rules-syntax.md).

r[cfg.conditional]
Whether to compile can depend on the target architecture of the compiled crate, arbitrary values passed to the compiler, and other things further described below.

r[cfg.predicate]
Each form of conditional compilation takes a _configuration predicate_ that evaluates to true or false. The predicate is one of the following:

r[cfg.predicate-option]

* A configuration option. The predicate is true if the option is set, and false if it is unset.

r[cfg.predicate-all]

* `all()` with a comma-separated list of configuration predicates. It is true if all of the given predicates are true, or if the list is empty.

r[cfg.predicate-any]

* `any()` with a comma-separated list of configuration predicates. It is true if at least one of the given predicates is true. If there are no predicates, it is false.

r[cfg.predicate-not]

* `not()` with a configuration predicate. It is true if its predicate is false and false if its predicate is true.

r[cfg.predicate-literal]

* `true` or `false` literals, which are always true or false respectively.

r[cfg.option-spec]
_Configuration options_ are either names or key-value pairs, and are either set or unset.

r[cfg.option-name]
Names are written as a single identifier, such as `unix`.

r[cfg.option-key-value]
Key-value pairs are written as an identifier, `=`, and then a string, such as `target_arch = "x86_64"`.

> [!NOTE]
> Whitespace around the `=` is ignored, so `foo="bar"` and `foo = "bar"` are equivalent.

r[cfg.option-key-uniqueness]
Keys do not need to be unique. For example, both `feature = "std"` and `feature = "serde"` can be set at the same time.

Source: [`conditional-compilation`](https://doc.rust-lang.org/1.100.1/reference/conditional-compilation.html).
