# SSE MXCSR control and status register

- Open when code would change or read MXCSR and must know why a change is immediate Undefined Behavior and what the value guarantees. [`_mm_setcsr` and `_mm_getcsr`: writing and reading the MXCSR register](mm-setcsr-and-mm-getcsr.md).
- Open when checking whether an operation overflowed, divided by zero or lost precision, or when clearing the record of it. [MXCSR exception flags `_MM_EXCEPT_*` with `_MM_GET_EXCEPTION_STATE` and `_MM_SET_EXCEPTION_STATE`](exception-flags-get-and-set-exception-state.md).
- Open when unmasking a floating-point exception, or when a process ends with `SIGFPE` after one was unmasked. [MXCSR masking flags `_MM_MASK_*` with `_MM_GET_EXCEPTION_MASK` and `_MM_SET_EXCEPTION_MASK`](masking-flags-get-and-set-exception-mask.md).
- Open when results should go to the nearest value, down, up or toward zero, or when asking which is the default. [MXCSR rounding mode `_MM_ROUND_*` with `_MM_GET_ROUNDING_MODE` and `_MM_SET_ROUNDING_MODE`](rounding-mode-get-and-set.md).
- Open when values too small to be normalized should become zero, or when this is switched off again. [MXCSR denormals-are-zero/flush-to-zero mode with `_MM_GET_FLUSH_ZERO_MODE` and `_MM_SET_FLUSH_ZERO_MODE`](denormals-are-zero-and-flush-to-zero-mode.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
