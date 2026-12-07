<!---

This file is used to generate your project datasheet. Please fill in the information below and delete any unused
sections.

You can also include images in this folder and reference them in the markdown. Each image must be less than
512 kb in size, and the combined size of all images must be less than 1 MB.
-->

## How it works

The D flip-flop is a sequential logic circuit that
stores one bit of data. On the rising edge of the
clock, the output Q captures the value of input D
and retains that value until the next rising edge.

An asynchronous active-low reset clears the output
to zero independently of the clock.

## How to test

Apply different values to input D and verify that
Q updates on the rising edge of the clock.

Verify that Q retains its previous value between
rising clock edges and resets to zero when rst_n
is low.

| D | Present Q | Next Q |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 1 |
| 1 | 1 | 1 |

The state table assumes reset is inactive and a
rising clock edge occurs.

## External hardware

None.
