# CSLR32 Digital Laboratory - practical notes

Typical experiment list:
1. Verification of logic gates and universality of NAND/NOR.
2. Boolean function realisation from SOP/POS after K-map minimisation.
3. Half/full adder and subtractor using gates; 4-bit ripple adder with IC 7483;
   2's complement subtraction with the same IC.
4. Code converters: binary to gray, gray to binary, BCD to excess-3.
5. Multiplexer (74151) and demultiplexer/decoder (74138, 74139): function realisation.
6. Magnitude comparator (7485); parity generator/checker.
7. Flip-flops SR, D, JK, T using gates and ICs (7474, 7476); verify truth tables.
8. Shift registers: SISO/SIPO/PIPO with 7495; ring and Johnson counters.
9. Asynchronous ripple counter (7490/7493: mod-10, mod-16, mod-n with reset logic);
   synchronous up/down counter design.
10. Sequence detector FSM design and hardware/Verilog implementation.

Common viva points: fan-in/fan-out, propagation delay, TTL vs CMOS levels,
active-low enables on 74138, why master-slave JK avoids race-around,
difference between latch and flip-flop, don't-care usage in counter design,
glitch/hazard causes.
