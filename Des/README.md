# Simplified DES-Style Cipher

## Theory

DES is a Feistel block cipher. In a Feistel round, a state is split into left and right halves. The round function transforms the right half using a round key, and the halves are combined as

```text
L_next = R
R_next = L XOR F(R, round_key)
```

The swap and XOR structure makes decryption possible with the same round function and the round keys applied in reverse order.

In this project's simplified design, a 12-bit block is split into two 6-bit halves. The round function expands and reorders bits from the 6-bit right half to 8 bits, XORs the 8-bit round key, splits the result into two 4-bit values, and sends those values through two S-boxes. Each S-box maps 4 bits to 3 bits; the two 3-bit outputs form the 6-bit function result.

For example, with right half `R = 23` (`010111`) and round key `164` (`10100100`), the implemented expansion produces `01101011`. XOR with the round key gives `11001111`. The S-box inputs are `1100` and `1111`; the two table outputs are `000` and `100`, so `F(23, 164) = 000100` (`4`). The state update for this round is therefore `L_next = R` and `R_next = L XOR 4`.

## Round count and scope

Standard DES uses 16 rounds. This project implements the assignment's four-round simplified DES-style cipher; its full configuration uses **four rounds**. The function also accepts one, two, or three rounds for demonstrations and cryptanalysis exercises. It operates on 12-bit blocks with an 8-bit key and a simplified key schedule, not DES's standard 64-bit block and key schedule. Four rounds here are the required configuration for this toy design, not a claim that four rounds provide modern security.

## Files and tests

- `EncryptDes.py` — round function, key schedule, and encryption
- `DecryptDes.py` — reverse-round decryption
- `test_des.py` — tests for the round function, round trips, and supported round counts

Run the test file from the repository root using the general test command in the top-level README.
