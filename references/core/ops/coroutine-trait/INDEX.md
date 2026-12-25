# Coroutines: `Coroutine` and `CoroutineState`

- Open when a `#[coroutine]` closure is written or a bound must name what it yields and finally returns. [`std::ops::Coroutine` trait with its `Yield` and `Return` types](coroutine-trait-with-yield-and-return.md).
- Open when a coroutine is started or continued with an argument, and resuming after completion may panic. [`Coroutine`: `resume`](resume.md).
- Open when code must tell a yielded value from the final return value after resuming. [`std::ops::CoroutineState` enum](coroutine-state-enum.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
