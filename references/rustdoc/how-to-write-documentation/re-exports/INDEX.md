# Documenting re-exports

- Open when asking what `pub use` does for users of a library and how the page lists it. [How re-exports appear in the documentation](how-re-exports-appear.md).
- Open when private modules, `#[doc(hidden)]` ancestors or glob imports decide whether a full copy or a `pub use` line is shown. [When a re-export is inlined](inlining-rules.md).
- Open when the default choice for a `pub use` is wrong and has to be overridden. [Forcing or preventing inlining: `#[doc(inline)]` and `#[doc(no_inline)]`](doc-inline-and-doc-no-inline.md).
- Open when comments on the item and on its `pub use` are combined, or a `cfg` or link in them resolves unexpectedly. [Which attributes and comments an inlined item keeps](attributes-and-doc-comments.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
