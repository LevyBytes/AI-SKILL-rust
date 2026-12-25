# `core::autodiff` module: automatic differentiation

- Open when a function should get a generated derivative, or a debug build, `dyn Trait` argument or missing `lto="fat"` makes that fail. [`core::autodiff` module: general usage and current limitations](autodiff-module-and-general-usage.md).
- Open when a trait method or its implementation should get a derivative. [`core::autodiff`: using the macros with traits and impls](traits-and-impls.md).
- Open when a second derivative such as a Hessian is needed, one macro applied over the other. [`core::autodiff`: higher-order derivatives](higher-order-derivatives.md).
- Open when using `autodiff_forward`: this macro uses forward-mode automatic differentiation to generate a new function. [`core::autodiff::autodiff_forward` macro](autodiff-forward-macro.md).
- Open when using `autodiff_reverse`: this macro uses reverse-mode automatic differentiation to generate a new function. [`core::autodiff::autodiff_reverse` macro](autodiff-reverse-macro.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
