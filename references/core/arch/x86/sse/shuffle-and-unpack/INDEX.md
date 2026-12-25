# SSE shuffles, interleaving and moves

- Open when choosing any two lanes from each of two `__m128` vectors, or when building the immediate for a shuffle or permute. [SSE: shuffling floats with `_mm_shuffle_ps` and the control helper `_MM_SHUFFLE`](shuffle-ps-and-mm-shuffle.md).
- Open when the upper or lower halves of two vectors are zipped lane by lane. [SSE: interleaving floats with `_mm_unpackhi_ps` and `_mm_unpacklo_ps`](unpackhi-ps-and-unpacklo-ps.md).
- Open when the upper two or lower two floats of two vectors form one result. [SSE: combining vector halves with `_mm_movehl_ps` and `_mm_movelh_ps`](movehl-ps-and-movelh-ps.md).
- Open when the first lane comes from one vector and the other three from another. [SSE: replacing the lowest float with `_mm_move_ss`](move-ss.md).
- Open when four `__m128` rows become columns in place. [SSE: transposing a 4x4 matrix with `_MM_TRANSPOSE4_PS`](mm-transpose4-ps.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
