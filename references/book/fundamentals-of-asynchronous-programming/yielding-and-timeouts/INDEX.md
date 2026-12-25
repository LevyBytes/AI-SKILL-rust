# Yielding control and timeouts

- Open when one future does all its work before the other gets a turn. [Working With Any Number of Futures: Yielding Control to the Runtime: A future starved by slow synchronous work](a-future-starved-by-slow-synchronous-work.md).
- Open when adding await points between slow operations so that futures take turns. [Giving up control with `trpl::sleep`](giving-up-control-with-sleep.md).
- Open when handing control to the runtime without waiting for a timer. [Giving up control with `yield_now`](giving-up-control-with-yield-now.md).
- Open when deciding the parameters and the `Result` of a wrapper that limits waiting time. [Building Our Own Async Abstractions: the interface of a `timeout` function](the-interface-of-a-timeout-function.md).
- Open when writing the body that races a future against a timer. [Building `timeout` from `select` and `sleep`](building-timeout-from-select-and-sleep.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
