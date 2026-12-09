import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles


@cocotb.test()
async def test_project(dut):

    clock = Clock(dut.clk, 10, units="us")
    cocotb.start_soon(clock.start())

    # Initialize and reset
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 10)

    # Test D = 0
    dut.rst_n.value = 1
    await ClockCycles(dut.clk, 20)
    assert int(dut.uo_out.value) == 0

    # Test reset with D = 1
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 10)

    dut.ui_in.value = 1
    await ClockCycles(dut.clk, 20)
    assert int(dut.uo_out.value) == 0

    # Release reset
    dut.rst_n.value = 1
    await ClockCycles(dut.clk, 18)
    assert int(dut.uo_out.value) == 1

    # Change data input
    dut.ui_in.value = 0
    await ClockCycles(dut.clk, 1)

    dut.ui_in.value = 1
    await ClockCycles(dut.clk, 20)
    assert int(dut.uo_out.value) == 1

    dut.ui_in.value = 0
    await ClockCycles(dut.clk, 10)
    assert int(dut.uo_out.value) == 0
