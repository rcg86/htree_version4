set_db timing_enable_simultaneous_setup_hold_mode false
# htree4 logical changes: Innovus script, source it to reproduce them.

# ============================================================
# Step 1: Create all nets
# ============================================================

create_net -name mgt_clk_spine_ver_main_L1_inv1_Y
create_net -name mgt_clk_spine_ver_main_L1_inv2_Y
create_net -name mgt_clk_spine_ver_main_L1_inv3_Y
create_net -name mgt_clk_spine_ver_main_L2_inv1_Y
create_net -name mgt_clk_spine_ver_main_L3_inv1_Y
create_net -name mgt_clk_spine_ver_main_L3_inv2_Y
create_net -name mgt_clk_spine_ver_main_L4_inv1_Y
create_net -name mgt_clk_spine_ver_main_L4_inv2_Y
create_net -name mgt_clk_spine_ver_main_L4_inv3_Y
create_net -name mgt_clk_spine_ver_main_L4_inv4_Y
create_net -name mgt_clk_spine_ver_main_mirror_L1_inv1_Y
create_net -name mgt_clk_spine_ver_main_mirror_L1_inv2_Y
create_net -name mgt_clk_spine_ver_main_mirror_L1_inv3_Y
create_net -name mgt_clk_spine_ver_main_mirror_L2_inv1_Y
create_net -name mgt_clk_spine_ver_main_mirror_L3_inv1_Y
create_net -name mgt_clk_spine_ver_main_mirror_L3_inv2_Y
create_net -name mgt_clk_spine_ver_main_mirror_L4_inv1_Y
create_net -name mgt_clk_spine_ver_main_mirror_L4_inv2_Y
create_net -name mgt_clk_spine_ver_main_mirror_L4_inv3_Y
create_net -name mgt_clk_spine_ver_main_mirror_L4_inv4_Y

create_net -name mgt_clk_spine_bot_L1_inv1_Y
create_net -name mgt_clk_spine_bot_L2_inv1_Y
create_net -name mgt_clk_spine_bot_L3_inv1_Y
create_net -name mgt_clk_spine_bot_L3_inv2_Y
create_net -name mgt_clk_spine_bot_mirror_L1_inv1_Y
create_net -name mgt_clk_spine_bot_mirror_L2_inv1_Y
create_net -name mgt_clk_spine_bot_mirror_L3_inv1_Y
create_net -name mgt_clk_spine_bot_mirror_L3_inv2_Y

create_net -name mgt_clk_spine_top_L1_inv1_Y
create_net -name mgt_clk_spine_top_L2_inv1_Y
create_net -name mgt_clk_spine_top_L3_inv1_Y
create_net -name mgt_clk_spine_top_L3_inv2_Y
create_net -name mgt_clk_spine_top_mirror_L1_inv1_Y
create_net -name mgt_clk_spine_top_mirror_L2_inv1_Y
create_net -name mgt_clk_spine_top_mirror_L3_inv1_Y
create_net -name mgt_clk_spine_top_mirror_L3_inv2_Y

create_net -name mgt_clk_hor1_L1_inv1_Y
create_net -name mgt_clk_hor1_L2_inv1_Y
create_net -name mgt_clk_hor1_L3_inv1_Y
create_net -name mgt_clk_hor1_L3_inv2_Y
create_net -name mgt_clk_hor1_mirror_L1_inv1_Y
create_net -name mgt_clk_hor1_mirror_L2_inv1_Y
create_net -name mgt_clk_hor1_mirror_L3_inv1_Y
create_net -name mgt_clk_hor1_mirror_L3_inv2_Y

# connect_pin: net mgt_clk_ione_ctm2_clk_out_31_2_clock of port mgt_clk_ione_ctm2_clk_out_31_2_clock must exist in the design
create_net -name mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_1_Y
create_net -name mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_2_Y
create_net -name mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_3_Y
create_net -name mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_4_Y
create_net -name mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_5_Y
create_net -name mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_6_Y
create_net -name mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_7_Y
create_net -name mgt_spine_connect_bot_mgt_clk_spine_bot_Y
create_net -name mgt_spine_connect_bot_mid_buffer_1_Y
create_net -name mgt_spine_connect_top_mgt_clk_spine_top_Y
create_net -name mgt_spine_connect_top_mid_buffer_1_Y
create_net -name mid_buffer_3_Y
create_net -name mgt_clk_hor1_fwd_clk_mgt_clk_hor1_Y

# ============================================================
# Step 2: Place and connect spine mgt_clk_spine_ver_main level L1
# ============================================================

# mgt_clk_spine_ver_main_L1_inv1  lower-left (5695.32, 5640.86) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_L1_inv1
place_inst mgt_clk_spine_ver_main_L1_inv1 5695.32 5640.86 R0
connect mgt_clk_spine_ver_main_L1_inv1/A -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_7_Y
connect mgt_clk_spine_ver_main_L1_inv1/Y -net mgt_clk_spine_ver_main_L1_inv1_Y

# mgt_clk_spine_ver_main_L1_inv2  lower-left (5695.32, 6837.454) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_L1_inv2
place_inst mgt_clk_spine_ver_main_L1_inv2 5695.32 6837.454 MX
connect mgt_clk_spine_ver_main_L1_inv2/A -net mgt_clk_spine_ver_main_L1_inv1_Y
connect mgt_clk_spine_ver_main_L1_inv2/Y -net mgt_clk_spine_ver_main_L1_inv2_Y

# mgt_clk_spine_ver_main_L1_inv3  lower-left (5689.44, 8044.462) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_L1_inv3
place_inst mgt_clk_spine_ver_main_L1_inv3 5689.44 8044.462 MX
connect mgt_clk_spine_ver_main_L1_inv3/A -net mgt_clk_spine_ver_main_L1_inv2_Y
connect mgt_clk_spine_ver_main_L1_inv3/Y -net mgt_clk_spine_ver_main_L1_inv3_Y

# mgt_clk_spine_ver_main_mirror_L1_inv1  lower-left (5695.32, 5620.794) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_mirror_L1_inv1
place_inst mgt_clk_spine_ver_main_mirror_L1_inv1 5695.32 5620.794 MX
connect mgt_clk_spine_ver_main_mirror_L1_inv1/A -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_7_Y
connect mgt_clk_spine_ver_main_mirror_L1_inv1/Y -net mgt_clk_spine_ver_main_mirror_L1_inv1_Y

# mgt_clk_spine_ver_main_mirror_L1_inv2  lower-left (5695.32, 4424.708) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_mirror_L1_inv2
place_inst mgt_clk_spine_ver_main_mirror_L1_inv2 5695.32 4424.708 R0
connect mgt_clk_spine_ver_main_mirror_L1_inv2/A -net mgt_clk_spine_ver_main_mirror_L1_inv1_Y
connect mgt_clk_spine_ver_main_mirror_L1_inv2/Y -net mgt_clk_spine_ver_main_mirror_L1_inv2_Y

# mgt_clk_spine_ver_main_mirror_L1_inv3  lower-left (5605.08, 3313.204) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_mirror_L1_inv3
place_inst mgt_clk_spine_ver_main_mirror_L1_inv3 5605.08 3313.204 R0
connect mgt_clk_spine_ver_main_mirror_L1_inv3/A -net mgt_clk_spine_ver_main_mirror_L1_inv2_Y
connect mgt_clk_spine_ver_main_mirror_L1_inv3/Y -net mgt_clk_spine_ver_main_mirror_L1_inv3_Y

# ============================================================
# Step 3: Place and connect spine mgt_clk_spine_ver_main level L2
# ============================================================

# mgt_clk_spine_ver_main_L2_inv1  lower-left (5686.32, 8037.35) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_L2_inv1
place_inst mgt_clk_spine_ver_main_L2_inv1 5686.32 8037.35 MX
connect mgt_clk_spine_ver_main_L2_inv1/A -net mgt_clk_spine_ver_main_L1_inv2_Y
connect mgt_clk_spine_ver_main_L2_inv1/Y -net mgt_clk_spine_ver_main_L2_inv1_Y

# mgt_clk_spine_ver_main_mirror_L2_inv1  lower-left (5600.28, 3306.092) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_mirror_L2_inv1
place_inst mgt_clk_spine_ver_main_mirror_L2_inv1 5600.28 3306.092 R0
connect mgt_clk_spine_ver_main_mirror_L2_inv1/A -net mgt_clk_spine_ver_main_mirror_L1_inv2_Y
connect mgt_clk_spine_ver_main_mirror_L2_inv1/Y -net mgt_clk_spine_ver_main_mirror_L2_inv1_Y

# ============================================================
# Step 4: Place and connect spine mgt_clk_spine_ver_main level L3
# ============================================================

# mgt_clk_spine_ver_main_L3_inv1  lower-left (5686.68, 9240.802) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_L3_inv1
place_inst mgt_clk_spine_ver_main_L3_inv1 5686.68 9240.802 MX
connect mgt_clk_spine_ver_main_L3_inv1/A -net mgt_clk_spine_ver_main_L1_inv3_Y
connect mgt_clk_spine_ver_main_L3_inv1/Y -net mgt_clk_spine_ver_main_L3_inv1_Y

# mgt_clk_spine_ver_main_L3_inv2  lower-left (5686.68, 6844.312) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_L3_inv2
place_inst mgt_clk_spine_ver_main_L3_inv2 5686.68 6844.312 R0
connect mgt_clk_spine_ver_main_L3_inv2/A -net mgt_clk_spine_ver_main_L2_inv1_Y
connect mgt_clk_spine_ver_main_L3_inv2/Y -net mgt_clk_spine_ver_main_L3_inv2_Y

# mgt_clk_spine_ver_main_mirror_L3_inv1  lower-left (5597.4, 2108.736) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_mirror_L3_inv1
place_inst mgt_clk_spine_ver_main_mirror_L3_inv1 5597.4 2108.736 R0
connect mgt_clk_spine_ver_main_mirror_L3_inv1/A -net mgt_clk_spine_ver_main_mirror_L1_inv3_Y
connect mgt_clk_spine_ver_main_mirror_L3_inv1/Y -net mgt_clk_spine_ver_main_mirror_L3_inv1_Y

# mgt_clk_spine_ver_main_mirror_L3_inv2  lower-left (5686.68, 4417.85) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_mirror_L3_inv2
place_inst mgt_clk_spine_ver_main_mirror_L3_inv2 5686.68 4417.85 MX
connect mgt_clk_spine_ver_main_mirror_L3_inv2/A -net mgt_clk_spine_ver_main_mirror_L2_inv1_Y
connect mgt_clk_spine_ver_main_mirror_L3_inv2/Y -net mgt_clk_spine_ver_main_mirror_L3_inv2_Y

# ============================================================
# Step 5: Place and connect spine mgt_clk_spine_ver_main level L4
# ============================================================

# mgt_clk_spine_ver_main_L4_inv1  lower-left (5683.8, 9841.258) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_L4_inv1
place_inst mgt_clk_spine_ver_main_L4_inv1 5683.8 9841.258 MX
connect mgt_clk_spine_ver_main_L4_inv1/A -net mgt_clk_spine_ver_main_L3_inv1_Y
connect mgt_clk_spine_ver_main_L4_inv1/Y -net mgt_clk_spine_ver_main_L4_inv1_Y

# mgt_clk_spine_ver_main_L4_inv2  lower-left (5683.8, 8641.108) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_L4_inv2
place_inst mgt_clk_spine_ver_main_L4_inv2 5683.8 8641.108 R0
connect mgt_clk_spine_ver_main_L4_inv2/A -net mgt_clk_spine_ver_main_L3_inv1_Y
connect mgt_clk_spine_ver_main_L4_inv2/Y -net mgt_clk_spine_ver_main_L4_inv2_Y

# mgt_clk_spine_ver_main_L4_inv3  lower-left (5683.8, 7440.958) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_L4_inv3
place_inst mgt_clk_spine_ver_main_L4_inv3 5683.8 7440.958 MX
connect mgt_clk_spine_ver_main_L4_inv3/A -net mgt_clk_spine_ver_main_L3_inv2_Y
connect mgt_clk_spine_ver_main_L4_inv3/Y -net mgt_clk_spine_ver_main_L4_inv3_Y

# mgt_clk_spine_ver_main_L4_inv4  lower-left (5683.8, 6240.808) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_L4_inv4
place_inst mgt_clk_spine_ver_main_L4_inv4 5683.8 6240.808 R0
connect mgt_clk_spine_ver_main_L4_inv4/A -net mgt_clk_spine_ver_main_L3_inv2_Y
connect mgt_clk_spine_ver_main_L4_inv4/Y -net mgt_clk_spine_ver_main_L4_inv4_Y

# mgt_clk_spine_ver_main_mirror_L4_inv1  lower-left (5594.52, 1508.788) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_mirror_L4_inv1
place_inst mgt_clk_spine_ver_main_mirror_L4_inv1 5594.52 1508.788 R0
connect mgt_clk_spine_ver_main_mirror_L4_inv1/A -net mgt_clk_spine_ver_main_mirror_L3_inv1_Y
connect mgt_clk_spine_ver_main_mirror_L4_inv1/Y -net mgt_clk_spine_ver_main_mirror_L4_inv1_Y

# mgt_clk_spine_ver_main_mirror_L4_inv2  lower-left (5594.52, 2708.938) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_mirror_L4_inv2
place_inst mgt_clk_spine_ver_main_mirror_L4_inv2 5594.52 2708.938 MX
connect mgt_clk_spine_ver_main_mirror_L4_inv2/A -net mgt_clk_spine_ver_main_mirror_L3_inv1_Y
connect mgt_clk_spine_ver_main_mirror_L4_inv2/Y -net mgt_clk_spine_ver_main_mirror_L4_inv2_Y

# mgt_clk_spine_ver_main_mirror_L4_inv3  lower-left (5683.8, 3821.204) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_mirror_L4_inv3
place_inst mgt_clk_spine_ver_main_mirror_L4_inv3 5683.8 3821.204 R0
connect mgt_clk_spine_ver_main_mirror_L4_inv3/A -net mgt_clk_spine_ver_main_mirror_L3_inv2_Y
connect mgt_clk_spine_ver_main_mirror_L4_inv3/Y -net mgt_clk_spine_ver_main_mirror_L4_inv3_Y

# mgt_clk_spine_ver_main_mirror_L4_inv4  lower-left (5683.8, 5020.846) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_mirror_L4_inv4
place_inst mgt_clk_spine_ver_main_mirror_L4_inv4 5683.8 5020.846 MX
connect mgt_clk_spine_ver_main_mirror_L4_inv4/A -net mgt_clk_spine_ver_main_mirror_L3_inv2_Y
connect mgt_clk_spine_ver_main_mirror_L4_inv4/Y -net mgt_clk_spine_ver_main_mirror_L4_inv4_Y

# ============================================================
# Step 6: Place and connect spine mgt_clk_spine_bot level L1
# ============================================================

# mgt_clk_spine_bot_L1_inv1  lower-left (5585.88, 2986.052) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_bot_L1_inv1
place_inst mgt_clk_spine_bot_L1_inv1 5585.88 2986.052 R0
connect mgt_clk_spine_bot_L1_inv1/A -net mgt_spine_connect_bot_mid_buffer_1_Y
connect mgt_clk_spine_bot_L1_inv1/Y -net mgt_clk_spine_bot_L1_inv1_Y

# mgt_clk_spine_bot_mirror_L1_inv1  lower-left (5585.88, 2965.986) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_bot_mirror_L1_inv1
place_inst mgt_clk_spine_bot_mirror_L1_inv1 5585.88 2965.986 MX
connect mgt_clk_spine_bot_mirror_L1_inv1/A -net mgt_spine_connect_bot_mid_buffer_1_Y
connect mgt_clk_spine_bot_mirror_L1_inv1/Y -net mgt_clk_spine_bot_mirror_L1_inv1_Y

# ============================================================
# Step 7: Place and connect spine mgt_clk_spine_bot level L2
# ============================================================

# mgt_clk_spine_bot_L2_inv1  lower-left (5675.16, 4193.822) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_bot_L2_inv1
place_inst mgt_clk_spine_bot_L2_inv1 5675.16 4193.822 MX
connect mgt_clk_spine_bot_L2_inv1/A -net mgt_clk_spine_bot_L1_inv1_Y
connect mgt_clk_spine_bot_L2_inv1/Y -net mgt_clk_spine_bot_L2_inv1_Y

# mgt_clk_spine_bot_mirror_L2_inv1  lower-left (5583, 1666.268) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_bot_mirror_L2_inv1
place_inst mgt_clk_spine_bot_mirror_L2_inv1 5583 1666.268 R0
connect mgt_clk_spine_bot_mirror_L2_inv1/A -net mgt_clk_spine_bot_mirror_L1_inv1_Y
connect mgt_clk_spine_bot_mirror_L2_inv1/Y -net mgt_clk_spine_bot_mirror_L2_inv1_Y

# ============================================================
# Step 8: Place and connect spine mgt_clk_spine_bot level L3
# ============================================================

# mgt_clk_spine_bot_L3_inv1  lower-left (5672.28, 4844.062) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_bot_L3_inv1
place_inst mgt_clk_spine_bot_L3_inv1 5672.28 4844.062 MX
connect mgt_clk_spine_bot_L3_inv1/A -net mgt_clk_spine_bot_L2_inv1_Y
connect mgt_clk_spine_bot_L3_inv1/Y -net mgt_clk_spine_bot_L3_inv1_Y

# mgt_clk_spine_bot_L3_inv2  lower-left (5672.28, 3543.836) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_bot_L3_inv2
place_inst mgt_clk_spine_bot_L3_inv2 5672.28 3543.836 R0
connect mgt_clk_spine_bot_L3_inv2/A -net mgt_clk_spine_bot_L2_inv1_Y
connect mgt_clk_spine_bot_L3_inv2/Y -net mgt_clk_spine_bot_L3_inv2_Y

# mgt_clk_spine_bot_mirror_L3_inv1  lower-left (5580.12, 1016.028) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_bot_mirror_L3_inv1
place_inst mgt_clk_spine_bot_mirror_L3_inv1 5580.12 1016.028 R0
connect mgt_clk_spine_bot_mirror_L3_inv1/A -net mgt_clk_spine_bot_mirror_L2_inv1_Y
connect mgt_clk_spine_bot_mirror_L3_inv1/Y -net mgt_clk_spine_bot_mirror_L3_inv1_Y

# mgt_clk_spine_bot_mirror_L3_inv2  lower-left (5580.12, 2316.254) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_bot_mirror_L3_inv2
place_inst mgt_clk_spine_bot_mirror_L3_inv2 5580.12 2316.254 MX
connect mgt_clk_spine_bot_mirror_L3_inv2/A -net mgt_clk_spine_bot_mirror_L2_inv1_Y
connect mgt_clk_spine_bot_mirror_L3_inv2/Y -net mgt_clk_spine_bot_mirror_L3_inv2_Y

# ============================================================
# Step 9: Place and connect spine mgt_clk_spine_top level L1
# ============================================================

# mgt_clk_spine_top_L1_inv1  lower-left (5678.04, 11054.108) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_top_L1_inv1
place_inst mgt_clk_spine_top_L1_inv1 5678.04 11054.108 R0
connect mgt_clk_spine_top_L1_inv1/A -net mgt_spine_connect_top_mid_buffer_1_Y
connect mgt_clk_spine_top_L1_inv1/Y -net mgt_clk_spine_top_L1_inv1_Y

# mgt_clk_spine_top_mirror_L1_inv1  lower-left (5678.04, 11034.042) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_top_mirror_L1_inv1
place_inst mgt_clk_spine_top_mirror_L1_inv1 5678.04 11034.042 MX
connect mgt_clk_spine_top_mirror_L1_inv1/A -net mgt_spine_connect_top_mid_buffer_1_Y
connect mgt_clk_spine_top_mirror_L1_inv1/Y -net mgt_clk_spine_top_mirror_L1_inv1_Y

# ============================================================
# Step 10: Place and connect spine mgt_clk_spine_top level L2
# ============================================================

# mgt_clk_spine_top_L2_inv1  lower-left (5675.16, 12354.334) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_top_L2_inv1
place_inst mgt_clk_spine_top_L2_inv1 5675.16 12354.334 MX
connect mgt_clk_spine_top_L2_inv1/A -net mgt_clk_spine_top_L1_inv1_Y
connect mgt_clk_spine_top_L2_inv1/Y -net mgt_clk_spine_top_L2_inv1_Y

# mgt_clk_spine_top_mirror_L2_inv1  lower-left (5675.16, 9734.324) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_top_mirror_L2_inv1
place_inst mgt_clk_spine_top_mirror_L2_inv1 5675.16 9734.324 R0
connect mgt_clk_spine_top_mirror_L2_inv1/A -net mgt_clk_spine_top_mirror_L1_inv1_Y
connect mgt_clk_spine_top_mirror_L2_inv1/Y -net mgt_clk_spine_top_mirror_L2_inv1_Y

# ============================================================
# Step 11: Place and connect spine mgt_clk_spine_top level L3
# ============================================================

# mgt_clk_spine_top_L3_inv1  lower-left (5672.28, 13004.066) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_top_L3_inv1
place_inst mgt_clk_spine_top_L3_inv1 5672.28 13004.066 MX
connect mgt_clk_spine_top_L3_inv1/A -net mgt_clk_spine_top_L2_inv1_Y
connect mgt_clk_spine_top_L3_inv1/Y -net mgt_clk_spine_top_L3_inv1_Y

# mgt_clk_spine_top_L3_inv2  lower-left (5672.28, 11704.348) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_top_L3_inv2
place_inst mgt_clk_spine_top_L3_inv2 5672.28 11704.348 R0
connect mgt_clk_spine_top_L3_inv2/A -net mgt_clk_spine_top_L2_inv1_Y
connect mgt_clk_spine_top_L3_inv2/Y -net mgt_clk_spine_top_L3_inv2_Y

# mgt_clk_spine_top_mirror_L3_inv1  lower-left (5672.28, 9084.084) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_top_mirror_L3_inv1
place_inst mgt_clk_spine_top_mirror_L3_inv1 5672.28 9084.084 R0
connect mgt_clk_spine_top_mirror_L3_inv1/A -net mgt_clk_spine_top_mirror_L2_inv1_Y
connect mgt_clk_spine_top_mirror_L3_inv1/Y -net mgt_clk_spine_top_mirror_L3_inv1_Y

# mgt_clk_spine_top_mirror_L3_inv2  lower-left (5672.28, 10384.31) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_top_mirror_L3_inv2
place_inst mgt_clk_spine_top_mirror_L3_inv2 5672.28 10384.31 MX
connect mgt_clk_spine_top_mirror_L3_inv2/A -net mgt_clk_spine_top_mirror_L2_inv1_Y
connect mgt_clk_spine_top_mirror_L3_inv2/Y -net mgt_clk_spine_top_mirror_L3_inv2_Y

# ============================================================
# Step 12: Place and connect spine mgt_clk_hor1 level L1
# ============================================================

# mgt_clk_hor1_L1_inv1  lower-left (2708.46, 10078.24) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor1_L1_inv1
place_inst mgt_clk_hor1_L1_inv1 2708.46 10078.24 R0
connect mgt_clk_hor1_L1_inv1/A -net mid_buffer_3_Y
connect mgt_clk_hor1_L1_inv1/Y -net mgt_clk_hor1_L1_inv1_Y

# mgt_clk_hor1_mirror_L1_inv1  lower-left (2688.42, 10078.24) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor1_mirror_L1_inv1
place_inst mgt_clk_hor1_mirror_L1_inv1 2688.42 10078.24 MY
connect mgt_clk_hor1_mirror_L1_inv1/A -net mid_buffer_3_Y
connect mgt_clk_hor1_mirror_L1_inv1/Y -net mgt_clk_hor1_mirror_L1_inv1_Y

# ============================================================
# Step 13: Place and connect spine mgt_clk_hor1 level L2
# ============================================================

# mgt_clk_hor1_L2_inv1  lower-left (4008.42, 10080.78) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor1_L2_inv1
place_inst mgt_clk_hor1_L2_inv1 4008.42 10080.78 R0
connect mgt_clk_hor1_L2_inv1/A -net mgt_clk_hor1_L1_inv1_Y
connect mgt_clk_hor1_L2_inv1/Y -net mgt_clk_hor1_L2_inv1_Y

# mgt_clk_hor1_mirror_L2_inv1  lower-left (1388.46, 10080.78) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor1_mirror_L2_inv1
place_inst mgt_clk_hor1_mirror_L2_inv1 1388.46 10080.78 MY
connect mgt_clk_hor1_mirror_L2_inv1/A -net mgt_clk_hor1_mirror_L1_inv1_Y
connect mgt_clk_hor1_mirror_L2_inv1/Y -net mgt_clk_hor1_mirror_L2_inv1_Y

# ============================================================
# Step 14: Place and connect spine mgt_clk_hor1 level L3
# ============================================================

# mgt_clk_hor1_L3_inv1  lower-left (4658.46, 10083.828) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor1_L3_inv1
place_inst mgt_clk_hor1_L3_inv1 4658.46 10083.828 R0
connect mgt_clk_hor1_L3_inv1/A -net mgt_clk_hor1_L2_inv1_Y
connect mgt_clk_hor1_L3_inv1/Y -net mgt_clk_hor1_L3_inv1_Y

# mgt_clk_hor1_L3_inv2  lower-left (3358.44, 10083.828) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor1_L3_inv2
place_inst mgt_clk_hor1_L3_inv2 3358.44 10083.828 R0
connect mgt_clk_hor1_L3_inv2/A -net mgt_clk_hor1_L2_inv1_Y
connect mgt_clk_hor1_L3_inv2/Y -net mgt_clk_hor1_L3_inv2_Y

# mgt_clk_hor1_mirror_L3_inv1  lower-left (738.42, 10083.828) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor1_mirror_L3_inv1
place_inst mgt_clk_hor1_mirror_L3_inv1 738.42 10083.828 MY
connect mgt_clk_hor1_mirror_L3_inv1/A -net mgt_clk_hor1_mirror_L2_inv1_Y
connect mgt_clk_hor1_mirror_L3_inv1/Y -net mgt_clk_hor1_mirror_L3_inv1_Y

# mgt_clk_hor1_mirror_L3_inv2  lower-left (2038.44, 10083.828) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor1_mirror_L3_inv2
place_inst mgt_clk_hor1_mirror_L3_inv2 2038.44 10083.828 MY
connect mgt_clk_hor1_mirror_L3_inv2/A -net mgt_clk_hor1_mirror_L2_inv1_Y
connect mgt_clk_hor1_mirror_L3_inv2/Y -net mgt_clk_hor1_mirror_L3_inv2_Y

# ============================================================
# Step 15: Other instances (create_inst)
# ============================================================

# mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_1  lower-left (5696.88, 13612.396) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_1
place_inst mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_1 5696.88 13612.396 R0
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_1/A -net mgt_clk_ione_ctm2_clk_out_31_2_clock
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_1/Y -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_1_Y

# mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_2  lower-left (5696.88, 12412.5) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_2
place_inst mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_2 5696.88 12412.5 R0
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_2/A -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_1_Y
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_2/Y -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_2_Y

# mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_3  lower-left (5696.88, 11212.604) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_3
place_inst mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_3 5696.88 11212.604 R0
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_3/A -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_2_Y
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_3/Y -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_3_Y

# mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_4  lower-left (5696.88, 10012.708) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_4
place_inst mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_4 5696.88 10012.708 R0
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_4/A -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_3_Y
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_4/Y -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_4_Y

# mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_5  lower-left (5696.88, 8812.812) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_5
place_inst mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_5 5696.88 8812.812 R0
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_5/A -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_4_Y
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_5/Y -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_5_Y

# mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_6  lower-left (5696.88, 7612.408) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_6
place_inst mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_6 5696.88 7612.408 R0
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_6/A -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_5_Y
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_6/Y -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_6_Y

# mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_7  lower-left (5696.88, 6412.512) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_7
place_inst mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_7 5696.88 6412.512 R0
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_7/A -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_6_Y
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_7/Y -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_7_Y

# mgt_spine_connect_bot_mgt_clk_spine_bot  lower-left (5590.02, 908.84) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_spine_connect_bot_mgt_clk_spine_bot
place_inst mgt_spine_connect_bot_mgt_clk_spine_bot 5590.02 908.84 R0
connect mgt_spine_connect_bot_mgt_clk_spine_bot/A -net mgt_clk_spine_ver_main_mirror_L4_inv1_Y
connect mgt_spine_connect_bot_mgt_clk_spine_bot/Y -net mgt_spine_connect_bot_mgt_clk_spine_bot_Y

# mgt_spine_connect_bot_mid_buffer_1  lower-left (5584.56, 1487.706) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_spine_connect_bot_mid_buffer_1
place_inst mgt_spine_connect_bot_mid_buffer_1 5584.56 1487.706 MX
connect mgt_spine_connect_bot_mid_buffer_1/A -net mgt_spine_connect_bot_mgt_clk_spine_bot_Y
connect mgt_spine_connect_bot_mid_buffer_1/Y -net mgt_spine_connect_bot_mid_buffer_1_Y

# mgt_spine_connect_top_mgt_clk_spine_top  lower-left (5680.98, 10443.238) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_spine_connect_top_mgt_clk_spine_top
place_inst mgt_spine_connect_top_mgt_clk_spine_top 5680.98 10443.238 MX
connect mgt_spine_connect_top_mgt_clk_spine_top/A -net mgt_clk_spine_ver_main_L4_inv1_Y
connect mgt_spine_connect_top_mgt_clk_spine_top/Y -net mgt_spine_connect_top_mgt_clk_spine_top_Y

# mgt_spine_connect_top_mid_buffer_1  lower-left (5679.6, 11944.886) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_spine_connect_top_mid_buffer_1
place_inst mgt_spine_connect_top_mid_buffer_1 5679.6 11944.886 MX
connect mgt_spine_connect_top_mid_buffer_1/A -net mgt_spine_connect_top_mgt_clk_spine_top_Y
connect mgt_spine_connect_top_mid_buffer_1/Y -net mgt_spine_connect_top_mid_buffer_1_Y

# mid_buffer_3  lower-left (4179.42, 10080.78) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mid_buffer_3
place_inst mid_buffer_3 4179.42 10080.78 R0
connect mid_buffer_3/A -net mgt_clk_hor1_fwd_clk_mgt_clk_hor1_Y
connect mid_buffer_3/Y -net mid_buffer_3_Y

# mgt_clk_hor1_fwd_clk_mgt_clk_hor1  lower-left (5677.74, 10078.494) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor1_fwd_clk_mgt_clk_hor1
place_inst mgt_clk_hor1_fwd_clk_mgt_clk_hor1 5677.74 10078.494 MX
connect mgt_clk_hor1_fwd_clk_mgt_clk_hor1/Y -net mgt_clk_hor1_fwd_clk_mgt_clk_hor1_Y

set_db timing_enable_simultaneous_setup_hold_mode true
