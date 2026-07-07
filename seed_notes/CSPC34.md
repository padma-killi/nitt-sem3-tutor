# CSPC34 Computer Organization - core notes

## Basic structure
Functional units: input, output, memory, ALU, control. Von Neumann model, stored program
concept. Bus structures (single vs multiple). Performance: T = (N x S)/R; CPU time =
IC x CPI x clock period; MIPS and its limitations; Amdahl's law
speedup = 1/((1-f) + f/s).

## Machine instructions and addressing
Instruction formats: 3-, 2-, 1-, 0-address (stack). RISC vs CISC characteristics.
Addressing modes: immediate, register, absolute/direct, indirect, register indirect,
index, base+index, relative, autoincrement/decrement - with effective address examples.
Assembly concepts: assembler directives, subroutine linkage, parameter passing via
registers/stack, stack frames.

## ALU / arithmetic
Fast adders (carry lookahead). Multiplication: shift-and-add; Booth's algorithm
(recode runs of 1s; handles signed operands; examples with 4-bit operands).
Bit-pair recoding. Division: restoring and non-restoring algorithms.
Floating point IEEE 754: single (1 sign, 8 exponent bias 127, 23 fraction),
double (11 exp bias 1023, 52 fraction); normalised form 1.f x 2^(E-bias);
special values (0, inf, NaN, denormals); rounding; FP add (align exponents) and
multiply (add exponents, multiply mantissas) steps; guard/round/sticky bits.

## Processor / control unit
Single-bus processor organisation; instruction execution phases: fetch, decode, operand
fetch, execute, writeback. Register transfer notation. Multi-bus organisation.
Hardwired control: step counter + decoders + control signal logic.
Microprogrammed control: control word, microroutine, microinstruction sequencing;
horizontal vs vertical microinstructions.

## Pipelining
Ideal speedup = number of stages. Hazards: structural, data (RAW; forwarding/bypassing;
load-use stall), control (branch penalty; static/dynamic prediction, delayed branch).
Instruction-level parallelism basics: superscalar concept, out-of-order idea.

## Memory hierarchy
SRAM vs DRAM; DRAM refresh; synchronous DRAM; memory interleaving.
Cache: mapping - direct (line = addr mod lines), fully associative, k-way set associative;
address split into tag | index | offset with worked examples. Replacement: LRU, FIFO,
random. Write policies: write-through (+buffer) vs write-back (dirty bit); write allocate.
Average access time = h*Tc + (1-h)*Tm; multi-level caches. Locality of reference.
Virtual memory: paging, page tables, TLB, page faults, replacement (LRU, clock);
segmentation vs paging.

## I/O organisation
Programmed I/O, interrupt-driven I/O (vectored interrupts, priority, daisy chaining,
nesting), DMA (cycle stealing vs burst; DMA controller registers). Buses: synchronous vs
asynchronous handshake; standard interfaces (PCIe, USB - concept level).
