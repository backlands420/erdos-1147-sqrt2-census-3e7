# Erdős #1147: α=√2 recurrence-set and representation census, extended from 2·10^6 to 3·10^7

Finite computational partial result. #1147 is disproved (Konieczny 2016); this is not evidence about
the basis question. It extends David Balsa's repository (erdos-1147-sqrt2-recurrence-basis-census).

A = {n >= 2 : ||√2·n²|| < 1/ln n}. r(m) = #{(a,b) in A²: a+b=m} (ordered).

## Results (exact)
- |A ∩ [2,10^k]| = 62, 363, 2458, 19511, 157807 (k=2..6, his values) and **1,329,904** for k=7;
  |A ∩ [2,3·10^7]| = **3,717,288**. Maximum gap in A up to 3·10^7 is 90 (1578669 → 1578759), unchanged.
- r(m) >= 1 for every m with 4 <= m <= 3·10^7 (no nonrepresentable m; his range was 2·10^6).
- Interval extremes (smallest m with that value). Rows up to 2·10^6 reproduce his table exactly:

| m range | min r | at m | max r | at m |
|---|---|---|---|---|
| 100–1000 | 30 | 111 | 180 | 985 |
| 1000–10^4 | 14 | 1189 | 1472 | 6930 |
| 10^4–10^5 | 8 | 40391 | 4866 | 78472 |
| 10^5–10^6 | 2752 | 114243 | 37566 | 901273 |
| 10^6–2·10^6 | 8 | 1372105 | 49700 | 1293633 |
| 2·10^6–10^7 (new) | 16 | 3998607 | 726166 | 7997214 |
| 10^7–3·10^7 (new) | 106534 | 11995821 | 571568 | 21306286 |

- Closest case to the threshold up to 3·10^7: n = 2532684, margin 1.63·10^-8 (117 values within 10^-6, all decided exactly).
- SHA-256 of the 0/1 membership byte array (index n, length 3·10^7+1): 15342adc1b0c86b55d9896b8b17a857a09cdce0e9a64a26cb3c8cb543f35b21c.

## Method
src/a1147.c: floor(√2 n²) = isqrt(2n⁴) in 128-bit integers; the fractional part is the exact remainder
r=2n⁴−s² divided by (x+s) in long double; compare with 1/ln n. src/r1147.py: r(m) by FFT (length 2^26),
max deviation from an integer 3.5·10^-10; 2004 random m recomputed exactly by set lookup: 0 mismatches.

## Verification
review/rev1147.py is an independent implementation: exact 64-bit fraction from isqrt(2n⁴·2^128), and a
60-digit Decimal recheck of every n within 10^-7 of the threshold. It reproduced the membership of every
n in [2, 3·10^7] (mismatches 0; counts per chunk 1,017,039 + 924,683 + 897,044 + 878,522 = 3,717,288).

## Second check before publishing
A second Claude session wrote a separate plain Python check (membership from isqrt(2n⁴·2^160), an 80-bit fraction, no borderline case within 10^-12) for every n ≤ 4·10^6. It reproduced |A ∩ [2,10^k]| for k = 2..6, r(m) at m = 111, 985, 1189, 6930, 40391, 78472, 1372105 and 3998607 (the table's extremes, by direct lookup), and r(m) ≥ 1 for every 4 ≤ m ≤ 10^5. David Balsa's submission on this site (u7p0by, VERIFIED, up to 2·10^6) is the previous census.
