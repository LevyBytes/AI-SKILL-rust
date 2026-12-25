# Binders and higher ranked regions

- Open when a type or where clause introduces a lifetime with `for<'a>`, or `ty::Bound` and de Bruijn indices appear in debug output. [`Binder` and higher ranked regions](binder-and-higher-ranked-regions.md).
- Open when reading the inside of a binder, for example to call a function pointer or use a higher ranked where clause. [Instantiating `Binder`s with inference variables](instantiating-with-inference-variables.md).
- Open when proving something for every possible lifetime, or `Placeholder` types such as `'!1` show up in errors. [Instantiating `Binder`s with placeholders and universes](instantiating-with-placeholders.md).
- Open when working inside a function body or closure whose own late bound lifetimes must be named. [Instantiating `Binder`s with `ReLateParam`](instantiating-with-re-late-param.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
