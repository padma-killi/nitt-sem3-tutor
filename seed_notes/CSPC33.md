# CSPC33 Digital Systems Design - core notes

## Number systems and codes
Binary, octal, hex conversions. Signed representations: sign-magnitude, 1's complement,
2's complement (range -2^(n-1) to 2^(n-1)-1); subtraction via 2's complement addition,
overflow detection (carry into vs out of MSB). BCD, Excess-3, Gray code (binary<->gray
conversion), ASCII. Error detection: parity; Hamming code for single-error correction
(parity bits at powers of 2, syndrome gives error position).

## Boolean algebra and minimisation
Axioms, De Morgan's theorems, duality. SOP and POS forms; minterms and maxterms;
canonical forms. Karnaugh maps up to 5 variables: grouping powers of 2, wrap-around,
don't cares. Prime implicants, essential prime implicants. Quine-McCluskey tabular
method for larger functions. NAND/NOR as universal gates; two-level implementations.

## Combinational circuits
Half/full adder, ripple-carry adder, carry-lookahead adder (generate g=ab,
propagate p=a xor b; c_{i+1} = g_i + p_i c_i). Subtractor via 2's complement.
BCD adder (correct by +6 when sum>9). Magnitude comparator. Multiplexers (function
implementation with MUX: n-var function on 2^(n-1):1 MUX), demultiplexers,
decoders (function realisation with decoder + OR), encoders and priority encoders,
code converters, parity generator/checker.

## Sequential circuits
Latches vs flip-flops; SR, D, JK (toggle when J=K=1), T. Characteristic and excitation
tables. Master-slave, edge triggering; setup/hold time, propagation delay,
race-around in level-triggered JK.
Registers: SISO, SIPO, PISO, PIPO shift registers; universal shift register.
Counters: asynchronous (ripple) vs synchronous; mod-n design; ring and Johnson counters;
up/down counters. Design procedure for synchronous counters: state table -> excitation
table (using FF excitation) -> K-maps -> logic.
FSM design: Mealy (output on transitions, depends on input) vs Moore (output on states).
Steps: state diagram -> state table -> state reduction (equivalent states) ->
state assignment -> excitation equations -> circuit. Sequence detectors (overlapping vs
non-overlapping).

## Memory and programmable logic
RAM organisation, ROM as truth-table storage. PLA (programmable AND + OR),
PAL (programmable AND, fixed OR), PROM comparisons; realising functions with each.
CPLD/FPGA overview: LUTs, configurable logic blocks.

## Hazards and asynchronous circuits
Static-1/static-0 hazards in combinational logic; remove with redundant K-map groups.
Fundamental-mode asynchronous circuits: flow tables, races (critical vs non-critical),
essential hazards (concept level).

## HDL
Verilog basics: modules, dataflow (assign), behavioural (always blocks; blocking =
vs non-blocking <=), structural instantiation; testbenches for adders, counters, FSMs.
