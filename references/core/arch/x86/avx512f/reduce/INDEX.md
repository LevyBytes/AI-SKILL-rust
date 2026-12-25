# AVX-512F: reducing a vector to one value

- Open when a horizontal sum of a 512-bit vector is needed as one scalar, for all lanes or the ones a mask selects. [AVX-512F: summing all lanes with `reduce_add_epi32`, `reduce_add_epi64`, `reduce_add_ps` and `reduce_add_pd`](reduce-add.md).
- Open when the horizontal product of a 512-bit vector is needed as one scalar, for all lanes or the ones a mask selects. [AVX-512F: multiplying all lanes with `reduce_mul_epi32`, `reduce_mul_epi64`, `reduce_mul_ps` and `reduce_mul_pd`](reduce-mul.md).
- Open when the bits of every integer lane are combined into one `i32` or `i64`, for all lanes or the ones a mask selects. [AVX-512F: bitwise AND and OR of all lanes with `reduce_and_epi32`, `reduce_and_epi64`, `reduce_or_epi32` and `reduce_or_epi64`](reduce-and-with-reduce-or.md).
- Open when the highest signed or unsigned value of a whole 512-bit integer vector is needed as a scalar. [AVX-512F: largest integer lane with `reduce_max_epi32`, `reduce_max_epu32`, `reduce_max_epi64` and `reduce_max_epu64`](reduce-max-integers.md).
- Open when the lowest signed or unsigned value of a whole 512-bit integer vector is needed as a scalar. [AVX-512F: smallest integer lane with `reduce_min_epi32`, `reduce_min_epu32`, `reduce_min_epi64` and `reduce_min_epu64`](reduce-min-integers.md).
- Open when the extreme `f32` or `f64` value of a whole 512-bit vector is needed as a scalar. [AVX-512F: largest and smallest float lane with `reduce_max_ps`, `reduce_max_pd`, `reduce_min_ps` and `reduce_min_pd`](reduce-max-and-reduce-min-floats.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
