# Retired error codes: async code and coroutines

- Open when older compiler output shows E0698 for an awaited generic `async fn` whose type parameter nothing determines. [Retired error code E0698: a type not known inside a coroutine](e0698.md).
- Open when older compiler output shows E0706 for an `async fn` declared in a trait, which those versions did not support. [Retired error code E0706: `async fn` in traits](e0706.md).
- Open when older compiler output shows E0708 for an `async |x|` closure that lacks `move`. [Retired error code E0708: `async` closures with parameters but without `move`](e0708.md).
- Open when older compiler output shows E0744 for `.await` in a `const`, `static` or `const fn`. [Retired error code E0744: `.await` in a const context](e0744.md).
- Open when older compiler output shows E0760 for an `async fn` that returns `Self` or a projection that hides a lifetime. [Retired error code E0760: `Self` with a borrowed lifetime as an async return type](e0760.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
