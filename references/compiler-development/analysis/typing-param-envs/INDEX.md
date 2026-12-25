# Typing and parameter environments

- Open when type system code needs an environment before an `InferCtxt` exists, or behaves differently in coherence, analysis or codegen. [`TypingEnv` and `TypingMode`](typing-env-and-typing-mode.md).
- Open when the where clauses in scope decide whether a trait goal holds or an alias normalizes. [What a `ParamEnv` is](what-is-a-param-env.md).
- Open when a compiler function takes a parameter environment, and an existing field, the `param_env` query or `ParamEnv::empty` could supply it. [Acquiring a `ParamEnv`](acquiring-a-param-env.md).
- Open when supertraits or unnormalized aliases are missing from an environment built by hand. [How `ParamEnv`s are constructed: elaboration and normalization](how-param-envs-are-constructed.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
