# Intrinsics that guard types and switch runtime checks

- Open when a function such as `zeroed` or `uninitialized` must panic for a type that has no values or forbids that bit pattern. [Type validity guards: `assert_inhabited`, `assert_zero_valid` and `assert_mem_uninitialized_valid`](assert-inhabited-and-valid-initialization.md).
- Open when an unsafe precondition should be asserted only if the user's crate enables such checks. [`std::intrinsics::ub_checks`: whether undefined behavior is checked](ub-checks-function.md).
- Open when library arithmetic should panic on overflow only if the user's crate enables that. [`std::intrinsics::overflow_checks`: whether overflow is checked](overflow-checks-function.md).
- Open when the code that `#[requires]` and `#[ensures]` expand to must test a pre-condition or a post-condition. [Contract intrinsics: `contract_check_requires` and `contract_check_ensures`](contract-check-requires-and-ensures.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
