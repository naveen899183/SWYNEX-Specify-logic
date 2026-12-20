`timescale 1ns/1ps

module tb_digital_controller;
    reg reset;
    reg enable;
    reg input_a;
    reg input_b;
    wire y;

    integer i;
    reg expected;

    digital_controller dut (
        .reset(reset),
        .enable(enable),
        .input_a(input_a),
        .input_b(input_b),
        .y(y)
    );

    initial begin
        $display("SWYNEX Digital Controller - exhaustive test");
        for (i = 0; i < 16; i = i + 1) begin
            {reset, enable, input_a, input_b} = i[3:0];
            #10;
            expected = (~reset) & enable & input_a & input_b;
            if (y !== expected) begin
                $display("FAIL: R=%b E=%b A=%b B=%b Y=%b expected=%b",
                         reset, enable, input_a, input_b, y, expected);
                $fatal(1);
            end
        end
        $display("PASS: all 16 input combinations verified.");
        $finish;
    end
endmodule
