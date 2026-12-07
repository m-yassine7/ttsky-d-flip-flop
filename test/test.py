import cocotb
from cocotb.triggers import Timer

@cocotb.test()
async def test_project(dut):

    dut.ena.value = 1
    dut.clk.value = 0
    dut.rst_n.value = 0
    dut.ui_in.value = 0
    dut.uio_in.value = 0

    await Timer(50, unit="ns")
    assert int(dut.uo_out.value) == 0

    dut.rst_n.value = 1

    # Test all present-state/input combinations
    for d in [0, 1, 1, 0, 1]:

        dut.clk.value = 0
        previous_q = int(dut.uo_out.value)

        dut.ui_in.value = d

        await Timer(50, unit="ns")

        # Verify output holds before rising edge
        assert int(dut.uo_out.value) == previous_q

        dut.clk.value = 1

        await Timer(50, unit="ns")

        # Verify output captures D
        assert int(dut.uo_out.value) == d

        dut._log.info(
            f"D={d}, Previous Q={previous_q}, "
            f"Next Q={d}: PASS"
        )

    # Test asynchronous reset
    dut.clk.value = 0
    dut.rst_n.value = 0

    await Timer(50, unit="ns")

    assert int(dut.uo_out.value) == 0

    dut._log.info("Asynchronous reset: PASS")
    dut._log.info("All D flip-flop tests passed.")
