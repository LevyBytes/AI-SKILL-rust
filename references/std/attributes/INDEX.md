# Built-in attributes

- Open when a lint warning or error should be silenced for one item, a module or the crate. [Attribute `allow`](allow-attribute.md).
- Open when a lint that is allowed by default should report without stopping the build. [Attribute `warn`](warn-attribute.md).
- Open when a lint should stop the build, while an inner `allow` or `warn` may still relax it. [Attribute `deny`](deny-attribute.md).
- Open when a lint such as `unsafe_code` should stop the build and nothing inside may relax it. [Attribute `forbid`](forbid-attribute.md).
- Open when ignoring a return value or a type should give a warning, or that warning appears and the value is ignored on purpose. [Attribute `must_use`](must-use-attribute.md).
- Open when users of an item should be warned, with the version in `since` and a hint in `note`. [Attribute `deprecated`](deprecated-attribute.md).
- Open when an item should be compiled only for an operating system, pointer width or combination made with `all`, `any` and `not`. [Attribute `cfg`](cfg-attribute.md).
- Open when a crate must build with `core` alone, add `alloc`, or define its own panic handler and entry point. [Attribute `no_std`](no-std-attribute.md).
- Open when a small function should be inlined into other crates, or choosing whether the hint is worth it. [Attribute `inline`](inline-attribute.md).
- Open when an error or panic path is rarely called and the compiler should optimize for the other case. [Attribute `cold`](cold-attribute.md).
- Open when a panic message should point at the call site and not at the line inside a helper function. [Attribute `track_caller`](track-caller-attribute.md).
- Open when writing a macro crate whose function takes and returns a `TokenStream` and is called as `name!(...)`. [Attribute `proc_macro`](proc-macro-attribute.md).
- Open when a static or function must be placed in a named section of the object file. [Attribute `link_section`](link-section-attribute.md).
- Open when a library wants to add enum variants or struct fields later without breaking code in other crates. [Attribute `non_exhaustive`](non-exhaustive-attribute.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
