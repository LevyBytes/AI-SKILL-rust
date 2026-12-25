# SSE2 intrinsics

- Open when integers or `f64` values move between memory and a 128-bit vector, whole, in part, reversed, masked or non-temporal. [SSE2 loads and stores](load-and-store/INDEX.md).
- Open when a `__m128i` or `__m128d` is built from scalars or zeros, or reinterpreted as another vector type. [SSE2 vector construction and casts](set-and-cast/INDEX.md).
- Open when adding, subtracting, multiplying, averaging or finding extremes of packed integers. [SSE2 integer arithmetic](integer-arithmetic/INDEX.md).
- Open when adding, subtracting, multiplying, dividing, taking roots or finding extremes of double-precision lanes. [SSE2 `f64` arithmetic](float-arithmetic/INDEX.md).
- Open when combining vectors bit by bit, or shifting packed integers or the whole 128-bit register. [SSE2 bitwise logic and shifts](logical-and-shift/INDEX.md).
- Open when comparing packed integers or `f64` lanes, or turning a lane mask into an integer. [SSE2 compares](compare/INDEX.md).
- Open when lanes change between integer and floating point, between `f32` and `f64`, or are narrowed with saturation. [SSE2 conversions](convert/INDEX.md).
- Open when 128-bit vector lanes change position, are zipped, or one lane is read or replaced. [SSE2 shuffles, interleaving and lane access](shuffle-and-unpack/INDEX.md).
- Open when a busy loop waits on another thread and should run faster and use less power. [SSE2: spin-wait hint `_mm_pause`](mm-pause.md).
- Open when data must leave every cache level, and the pointer has to meet the safety rules for that. [SSE2: flushing a cache line with `_mm_clflush`](mm-clflush.md).
- Open when loads, or loads and stores, must complete before later instructions. [SSE2: load and memory fences `_mm_lfence` and `_mm_mfence`](mm-lfence-and-mm-mfence.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
