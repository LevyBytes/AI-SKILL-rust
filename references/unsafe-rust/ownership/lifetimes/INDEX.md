# Lifetimes

- Open when reading desugared examples with explicit `'a` and `'b` scopes. [Lifetimes as named regions of code](lifetimes.md).
- Open when a function tries to return a reference to a local value. [Example: references that outlive referents](example-references-that-outlive-referents.md).
- Open when pushing to a vector while an element is borrowed is refused, and asking how the compiler reaches that verdict. [Example: aliasing a mutable reference](example-aliasing-a-mutable-reference.md).
- Open when a borrow ends at its last use, has gaps, or lasts longer because of a destructor. [The area covered by a lifetime](the-area-covered-by-a-lifetime.md).
- Open when correct code does not compile because a mutable borrow lives too long, as in `mutate_and_share`. [Limits of Lifetimes](limits-of-lifetimes.md).
- Open when expanding an abbreviated signature by the rules, including `impl` headers. [Lifetime Elision](lifetime-elision.md).
- Open when dereferencing a raw pointer yields a reference with any lifetime the caller wants. [Unbounded Lifetimes](unbounded-lifetimes.md).
- Open when desugaring `F: Fn(&(u8, u16)) -> &u8` finds no lifetime that can be named. [Higher-Rank Trait Bounds (HRTBs): The lifetime problem in a closure bound](the-lifetime-problem-in-a-closure-bound.md).
- Open when a closure must work for every lifetime. [Writing `for<'a>` in a trait bound](writing-for-a-in-a-trait-bound.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
