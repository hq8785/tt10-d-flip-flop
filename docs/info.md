## How it works

This project implements a rising-edge D flip-flop using
Verilog HDL and the Tiny Tapeout ASIC design flow.

The D flip-flop stores one bit of data. The output Q
captures the input D on the rising edge of the clock
and retains its value until the next rising edge.

An active-low asynchronous reset clears Q to zero.

## How to test

Apply the following conditions and verify the output.

| Reset_n | Clock | D | Q |
|---------|-------|---|---|
| 0 | Any | X | 0 |
| 1 | Rising edge | 0 | 0 |
| 1 | Rising edge | 1 | 1 |
| 1 | No rising edge | X | Previous Q |

## External hardware

None.

## Pinout

| Pin | Function |
|-----|----------|
| ui_in[0] | Data input (D) |
| uo_out[0] | Output (Q) |
| clk | Clock |
| rst_n | Active-low reset |
