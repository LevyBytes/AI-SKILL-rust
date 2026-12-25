# `std::task::Poll` enum and its methods

- Open when a hand-written future returns `Ready` or `Pending` and must arrange its own wakeup. [`std::task::Poll` enum](poll-enum.md).
- Open when the finished value of a poll result should be converted. [`Poll`: `map`](map.md).
- Open when a test or combinator only asks whether a value has arrived. [`Poll`: `is_ready` and `is_pending`](is-ready-and-is-pending.md).
- Open when a hand-written future or stream changes only the success value of its poll result. [`Poll`: `map_ok` for a `Result` and for an optional `Result`](map-ok.md).
- Open when a hand-written future or stream converts the error of its poll result. [`Poll`: `map_err` for a `Result` and for an optional `Result`](map-err.md).
- Open when a plain value should become `Poll::Ready` with `into`. [`Poll` implementations of `From`](impl-from.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
