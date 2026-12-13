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

create_net -name soc_clk_spine_ver_main_L1_inv1_Y
create_net -name soc_clk_spine_ver_main_L1_inv2_Y
create_net -name soc_clk_spine_ver_main_L1_inv3_Y
create_net -name soc_clk_spine_ver_main_L2_inv1_Y
create_net -name soc_clk_spine_ver_main_L3_inv1_Y
create_net -name soc_clk_spine_ver_main_L3_inv2_Y
create_net -name soc_clk_spine_ver_main_L4_inv1_Y
create_net -name soc_clk_spine_ver_main_L4_inv2_Y
create_net -name soc_clk_spine_ver_main_L4_inv3_Y
create_net -name soc_clk_spine_ver_main_L4_inv4_Y
create_net -name soc_clk_spine_ver_main_mirror_L1_inv1_Y
create_net -name soc_clk_spine_ver_main_mirror_L1_inv2_Y
create_net -name soc_clk_spine_ver_main_mirror_L1_inv3_Y
create_net -name soc_clk_spine_ver_main_mirror_L2_inv1_Y
create_net -name soc_clk_spine_ver_main_mirror_L3_inv1_Y
create_net -name soc_clk_spine_ver_main_mirror_L3_inv2_Y
create_net -name soc_clk_spine_ver_main_mirror_L4_inv1_Y
create_net -name soc_clk_spine_ver_main_mirror_L4_inv2_Y
create_net -name soc_clk_spine_ver_main_mirror_L4_inv3_Y
create_net -name soc_clk_spine_ver_main_mirror_L4_inv4_Y

create_net -name soc_clk_bot_L1_inv1_Y
create_net -name soc_clk_bot_L2_inv1_Y
create_net -name soc_clk_bot_L3_inv1_Y
create_net -name soc_clk_bot_L3_inv2_Y
create_net -name soc_clk_bot_mirror_L1_inv1_Y
create_net -name soc_clk_bot_mirror_L2_inv1_Y
create_net -name soc_clk_bot_mirror_L3_inv1_Y
create_net -name soc_clk_bot_mirror_L3_inv2_Y

create_net -name soc_clk_top_L1_inv1_Y
create_net -name soc_clk_top_L2_inv1_Y
create_net -name soc_clk_top_L3_inv1_Y
create_net -name soc_clk_top_L3_inv2_Y
create_net -name soc_clk_top_mirror_L1_inv1_Y
create_net -name soc_clk_top_mirror_L2_inv1_Y
create_net -name soc_clk_top_mirror_L3_inv1_Y
create_net -name soc_clk_top_mirror_L3_inv2_Y

create_net -name mgt_clk_hor1_L1_inv1_Y
create_net -name mgt_clk_hor1_L2_inv1_Y
create_net -name mgt_clk_hor1_L3_inv1_Y
create_net -name mgt_clk_hor1_L3_inv2_Y
create_net -name mgt_clk_hor1_mirror_L1_inv1_Y
create_net -name mgt_clk_hor1_mirror_L2_inv1_Y
create_net -name mgt_clk_hor1_mirror_L3_inv1_Y
create_net -name mgt_clk_hor1_mirror_L3_inv2_Y

create_net -name mgt_clk_hor2_L1_inv1_Y
create_net -name mgt_clk_hor2_L2_inv1_Y
create_net -name mgt_clk_hor2_L3_inv1_Y
create_net -name mgt_clk_hor2_L3_inv2_Y
create_net -name mgt_clk_hor2_mirror_L1_inv1_Y
create_net -name mgt_clk_hor2_mirror_L2_inv1_Y
create_net -name mgt_clk_hor2_mirror_L3_inv1_Y
create_net -name mgt_clk_hor2_mirror_L3_inv2_Y

create_net -name mgt_clk_hor3_L1_inv1_Y
create_net -name mgt_clk_hor3_L2_inv1_Y
create_net -name mgt_clk_hor3_L3_inv1_Y
create_net -name mgt_clk_hor3_L3_inv2_Y
create_net -name mgt_clk_hor3_mirror_L1_inv1_Y
create_net -name mgt_clk_hor3_mirror_L2_inv1_Y
create_net -name mgt_clk_hor3_mirror_L3_inv1_Y
create_net -name mgt_clk_hor3_mirror_L3_inv2_Y

create_net -name mgt_clk_hor4_L1_inv1_Y
create_net -name mgt_clk_hor4_L2_inv1_Y
create_net -name mgt_clk_hor4_L3_inv1_Y
create_net -name mgt_clk_hor4_L3_inv2_Y
create_net -name mgt_clk_hor4_mirror_L1_inv1_Y
create_net -name mgt_clk_hor4_mirror_L2_inv1_Y
create_net -name mgt_clk_hor4_mirror_L3_inv1_Y
create_net -name mgt_clk_hor4_mirror_L3_inv2_Y

create_net -name mgt_clk_hor5_L1_inv1_Y
create_net -name mgt_clk_hor5_L2_inv1_Y
create_net -name mgt_clk_hor5_L3_inv1_Y
create_net -name mgt_clk_hor5_L3_inv2_Y
create_net -name mgt_clk_hor5_mirror_L1_inv1_Y
create_net -name mgt_clk_hor5_mirror_L2_inv1_Y
create_net -name mgt_clk_hor5_mirror_L3_inv1_Y
create_net -name mgt_clk_hor5_mirror_L3_inv2_Y

create_net -name soc_clk_hor1_L1_inv1_Y
create_net -name soc_clk_hor1_L2_inv1_Y
create_net -name soc_clk_hor1_L3_inv1_Y
create_net -name soc_clk_hor1_L3_inv2_Y
create_net -name soc_clk_hor1_mirror_L1_inv1_Y
create_net -name soc_clk_hor1_mirror_L2_inv1_Y
create_net -name soc_clk_hor1_mirror_L3_inv1_Y
create_net -name soc_clk_hor1_mirror_L3_inv2_Y

create_net -name soc_clk_hor2_L1_inv1_Y
create_net -name soc_clk_hor2_L2_inv1_Y
create_net -name soc_clk_hor2_L3_inv1_Y
create_net -name soc_clk_hor2_L3_inv2_Y
create_net -name soc_clk_hor2_mirror_L1_inv1_Y
create_net -name soc_clk_hor2_mirror_L2_inv1_Y
create_net -name soc_clk_hor2_mirror_L3_inv1_Y
create_net -name soc_clk_hor2_mirror_L3_inv2_Y

create_net -name soc_clk_hor3_L1_inv1_Y
create_net -name soc_clk_hor3_L2_inv1_Y
create_net -name soc_clk_hor3_L3_inv1_Y
create_net -name soc_clk_hor3_L3_inv2_Y
create_net -name soc_clk_hor3_mirror_L1_inv1_Y
create_net -name soc_clk_hor3_mirror_L2_inv1_Y
create_net -name soc_clk_hor3_mirror_L3_inv1_Y
create_net -name soc_clk_hor3_mirror_L3_inv2_Y

create_net -name soc_clk_hor4_L1_inv1_Y
create_net -name soc_clk_hor4_L2_inv1_Y
create_net -name soc_clk_hor4_L3_inv1_Y
create_net -name soc_clk_hor4_L3_inv2_Y
create_net -name soc_clk_hor4_mirror_L1_inv1_Y
create_net -name soc_clk_hor4_mirror_L2_inv1_Y
create_net -name soc_clk_hor4_mirror_L3_inv1_Y
create_net -name soc_clk_hor4_mirror_L3_inv2_Y

create_net -name soc_clk_hor5_L1_inv1_Y
create_net -name soc_clk_hor5_L2_inv1_Y
create_net -name soc_clk_hor5_L3_inv1_Y
create_net -name soc_clk_hor5_L3_inv2_Y
create_net -name soc_clk_hor5_mirror_L1_inv1_Y
create_net -name soc_clk_hor5_mirror_L2_inv1_Y
create_net -name soc_clk_hor5_mirror_L3_inv1_Y
create_net -name soc_clk_hor5_mirror_L3_inv2_Y

# connect_pin: net ref_clk_ctm3_gpp_local_clk_31 of port ref_clk_ctm3_gpp_local_clk_31 must exist in the design
# connect_pin: net ref_clk_ctm3_iose_local_clk_29 of port ref_clk_ctm3_iose_local_clk_29 must exist in the design
# connect_pin: net ref_clk_ione_ctm3_clk_out_31_3_clock of port ref_clk_ione_ctm3_clk_out_31_3_clock must exist in the design
# connect_pin: net ref_clk_ctm3_tlp_clk_out_31_clock of port ref_clk_ctm3_tlp_clk_out_31_clock must exist in the design
# connect_pin: net ref_clk_ctm3_scp_clk_out_29_clock of port ref_clk_ctm3_scp_clk_out_29_clock must exist in the design
# connect_pin: net ref_clk_ctm3_scp_local_clk_28 of port ref_clk_ctm3_scp_local_clk_28 must exist in the design
# connect_pin: net ref_clk_ctm3_eyp0_clk_out_30_clock of port ref_clk_ctm3_eyp0_clk_out_30_clock must exist in the design
# connect_pin: net mgt_clk_ctm2_iose_local_clk_25 of port mgt_clk_ctm2_iose_local_clk_25 must exist in the design
# connect_pin: net mgt_clk_ctm2_upb_local_clk_14 of port mgt_clk_ctm2_upb_local_clk_14 must exist in the design
# connect_pin: net mgt_clk_ctm2_txp1_local_clk_16 of port mgt_clk_ctm2_txp1_local_clk_16 must exist in the design
# connect_pin: net mgt_clk_ctm2_txp0_local_clk_17 of port mgt_clk_ctm2_txp0_local_clk_17 must exist in the design
# connect_pin: net mgt_clk_ctm2_tlp_local_clk_19 of port mgt_clk_ctm2_tlp_local_clk_19 must exist in the design
# connect_pin: net mgt_clk_ctm2_tlp_clk_out_31_clock of port mgt_clk_ctm2_tlp_clk_out_31_clock must exist in the design
# connect_pin: net mgt_clk_ctm2_scp_local_clk_20 of port mgt_clk_ctm2_scp_local_clk_20 must exist in the design
# connect_pin: net mgt_clk_ctm2_scp_clk_out_29_clock of port mgt_clk_ctm2_scp_clk_out_29_clock must exist in the design
# connect_pin: net mgt_clk_ctm2_llq3_local_clk_21 of port mgt_clk_ctm2_llq3_local_clk_21 must exist in the design
# connect_pin: net mgt_clk_ctm2_llq1_local_clk_22 of port mgt_clk_ctm2_llq1_local_clk_22 must exist in the design
# connect_pin: net mgt_clk_ctm2_llp2_local_clk_23 of port mgt_clk_ctm2_llp2_local_clk_23 must exist in the design
# connect_pin: net mgt_clk_ctm2_llp0_local_clk_24 of port mgt_clk_ctm2_llp0_local_clk_24 must exist in the design
# connect_pin: net mgt_clk_ctm2_gpp_local_clk_27 of port mgt_clk_ctm2_gpp_local_clk_27 must exist in the design
# connect_pin: net mgt_clk_ctm2_eyp1_local_clk_28 of port mgt_clk_ctm2_eyp1_local_clk_28 must exist in the design
# connect_pin: net mgt_clk_ctm2_eyp0_local_clk_29 of port mgt_clk_ctm2_eyp0_local_clk_29 must exist in the design
# connect_pin: net mgt_clk_ctm2_eyp0_clk_out_30_clock of port mgt_clk_ctm2_eyp0_clk_out_30_clock must exist in the design
# connect_pin: net mgt_clk_ctm2_dmu_local_clk_30 of port mgt_clk_ctm2_dmu_local_clk_30 must exist in the design
# connect_pin: net mgt_clk_ctm2_app_local_clk_31 of port mgt_clk_ctm2_app_local_clk_31 must exist in the design
# connect_pin: net mgt_clk_ctm2_upa_local_clk_15 of port mgt_clk_ctm2_upa_local_clk_15 must exist in the design
# connect_pin: net mgt_clk_ctm2_tlq_local_clk_18 of port mgt_clk_ctm2_tlq_local_clk_18 must exist in the design
# connect_pin: net mgt_clk_ctm2_ione_local_clk_26 of port mgt_clk_ctm2_ione_local_clk_26 must exist in the design
# connect_pin: net soc_clk_ctm4_upb_local_clk_14 of port soc_clk_ctm4_upb_local_clk_14 must exist in the design
# connect_pin: net soc_clk_ctm4_upa_local_clk_15 of port soc_clk_ctm4_upa_local_clk_15 must exist in the design
# connect_pin: net soc_clk_ctm4_txp1_local_clk_16 of port soc_clk_ctm4_txp1_local_clk_16 must exist in the design
# connect_pin: net soc_clk_ctm4_txp0_local_clk_17 of port soc_clk_ctm4_txp0_local_clk_17 must exist in the design
# connect_pin: net soc_clk_ctm4_tlq_local_clk_18 of port soc_clk_ctm4_tlq_local_clk_18 must exist in the design
# connect_pin: net soc_clk_ctm4_tlp_local_clk_19 of port soc_clk_ctm4_tlp_local_clk_19 must exist in the design
# connect_pin: net soc_clk_ctm4_tlp_clk_out_31_clock of port soc_clk_ctm4_tlp_clk_out_31_clock must exist in the design
# connect_pin: net soc_clk_ctm4_scp_local_clk_20 of port soc_clk_ctm4_scp_local_clk_20 must exist in the design
# connect_pin: net soc_clk_ctm4_scp_clk_out_29_clock of port soc_clk_ctm4_scp_clk_out_29_clock must exist in the design
# connect_pin: net soc_clk_ctm4_llq3_local_clk_21 of port soc_clk_ctm4_llq3_local_clk_21 must exist in the design
# connect_pin: net soc_clk_ctm4_llq1_local_clk_22 of port soc_clk_ctm4_llq1_local_clk_22 must exist in the design
# connect_pin: net soc_clk_ctm4_llp2_local_clk_23 of port soc_clk_ctm4_llp2_local_clk_23 must exist in the design
# connect_pin: net soc_clk_ctm4_llp0_local_clk_24 of port soc_clk_ctm4_llp0_local_clk_24 must exist in the design
# connect_pin: net soc_clk_ctm4_ione_local_clk_26 of port soc_clk_ctm4_ione_local_clk_26 must exist in the design
# connect_pin: net soc_clk_ctm4_gpp_local_clk_27 of port soc_clk_ctm4_gpp_local_clk_27 must exist in the design
# connect_pin: net soc_clk_ctm4_eyp1_local_clk_28 of port soc_clk_ctm4_eyp1_local_clk_28 must exist in the design
# connect_pin: net soc_clk_ctm4_eyp0_local_clk_29 of port soc_clk_ctm4_eyp0_local_clk_29 must exist in the design
# connect_pin: net soc_clk_ctm4_eyp0_clk_out_30_clock of port soc_clk_ctm4_eyp0_clk_out_30_clock must exist in the design
# connect_pin: net soc_clk_ctm4_dmu_local_clk_30 of port soc_clk_ctm4_dmu_local_clk_30 must exist in the design
# connect_pin: net soc_clk_ctm4_app_local_clk_31 of port soc_clk_ctm4_app_local_clk_31 must exist in the design
# connect_pin: net soc_clk_ctm4_iose_local_clk_25 of port soc_clk_ctm4_iose_local_clk_25 must exist in the design
# connect_pin: net soc_clk_ione_ctm4_clk_out_31_4_clock of port soc_clk_ione_ctm4_clk_out_31_4_clock must exist in the design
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
create_net -name mgt_spine_connect_bot_mid_buffer_2_Y
create_net -name mgt_spine_connect_top_mgt_clk_spine_top_Y
create_net -name mgt_spine_connect_top_mid_buffer_1_Y
create_net -name mgt_spine_connect_top_mid_buffer_2_Y
create_net -name soc_clk_ione_ctm4_clk_out_31_4_clock_buf_1_Y
create_net -name soc_clk_ione_ctm4_clk_out_31_4_clock_buf_2_Y
create_net -name soc_clk_ione_ctm4_clk_out_31_4_clock_buf_3_Y
create_net -name soc_clk_ione_ctm4_clk_out_31_4_clock_buf_4_Y
create_net -name soc_clk_ione_ctm4_clk_out_31_4_clock_buf_5_Y
create_net -name soc_clk_ione_ctm4_clk_out_31_4_clock_buf_6_Y
create_net -name soc_clk_ione_ctm4_clk_out_31_4_clock_buf_7_Y
create_net -name spine_connect_bot_soc_clk_bot_Y
create_net -name spine_connect_bot_soc_clk_bot_mid_buffer1_Y
create_net -name spine_connect_bot_soc_clk_bot_mid_buffer2_Y
create_net -name spine_connect_top_soc_clk_top_Y
create_net -name mid_buffer_1_Y
create_net -name mid_buffer_2_Y
create_net -name mgt_clk_fwd_spine_connect_mid_buffer_2_Y
create_net -name mgt_clk_fwd_spine_connect_mid_buffer_1_Y
create_net -name mgt_clk_hor1_fwd_clk_mgt_clk_hor1_Y
create_net -name mgt_clk_hor2_mgt_clk_fwd_spine_connect_mid_buffer_2_Y
create_net -name mgt_clk_hor2_mgt_clk_fwd_spine_connect_mid_buffer_1_Y
create_net -name mgt_clk_hor2_fwd_clk_mgt_clk_hor2_Y
create_net -name mgt_clk_hor3_mgt_clk_fwd_spine_connect_mid_buffer_2_Y
create_net -name mgt_clk_hor3_mgt_clk_fwd_spine_connect_mid_buffer_1_Y
create_net -name mgt_clk_hor3_fwd_clk_mgt_clk_hor3_Y
create_net -name mgt_clk_hor4_mgt_clk_fwd_spine_connect_mid_buffer_2_Y
create_net -name mgt_clk_hor4_mgt_clk_fwd_spine_connect_mid_buffer_1_Y
create_net -name mgt_clk_hor4_fwd_clk_mgt_clk_hor4_Y
create_net -name mgt_clk_hor5_mgt_clk_fwd_spine_connect_mid_buffer_2_Y
create_net -name mgt_clk_hor5_mgt_clk_fwd_spine_connect_mid_buffer_1_Y
create_net -name mgt_clk_hor5_fwd_clk_mgt_clk_hor5_Y
create_net -name soc_clk_hor1_fwd_mid_buffer_2_Y
create_net -name soc_clk_hor1_fwd_mid_buffer_1_Y
create_net -name soc_clk_hor1_fwd_clk_soc_clk_hor1_Y
create_net -name soc_clk_hor2_fwd_mid_buffer_2_Y
create_net -name soc_clk_hor2_fwd_mid_buffer_1_Y
create_net -name soc_clk_hor2_fwd_clk_soc_clk_hor2_Y
create_net -name soc_clk_hor3_fwd_mid_buffer_2_Y
create_net -name soc_clk_hor3_fwd_mid_buffer_1_Y
create_net -name soc_clk_hor3_fwd_clk_soc_clk_hor3_Y
create_net -name soc_clk_hor4_fwd_mid_buffer_2_Y
create_net -name soc_clk_hor4_fwd_mid_buffer_1_Y
create_net -name soc_clk_hor4_fwd_clk_soc_clk_hor4_Y
create_net -name soc_clk_fwd_mid_buffer_2_Y
create_net -name soc_clk_fwd_mid_buffer_1_Y
create_net -name soc_clk_hor5_fwd_clk_soc_clk_hor5_Y
create_net -name buffer_tree_vertical_ref_clk_1_Y
create_net -name buffer_tree_vertical_ref_clk_2_Y
create_net -name buffer_tree_vertical_ref_clk_3_Y
create_net -name buffer_tree_vertical_ref_clk_4_Y
create_net -name buffer_tree_vertical_ref_clk_5_Y
create_net -name buffer_tree_vertical_ref_clk_6_Y
create_net -name buffer_tree_vertical_ref_clk_7_Y
create_net -name buffer_tree_vertical_ref_clk_8_Y
create_net -name buffer_tree_vertical_ref_clk_9_Y
create_net -name buffer_tree_vertical_ref_clk_10_Y
create_net -name buffer_tree_vertical_ref_clk_11_Y
create_net -name buffer_tree_vertical_ref_clk_12_Y
create_net -name buffer_tree_vertical_ref_clk_13_Y
create_net -name buffer_tree_vertical_ref_clk_14_Y
create_net -name buffer_tree_vertical_ref_clk_15_Y
create_net -name buffer_tree_vertical_ref_clk_16_Y
create_net -name ref_clk_branch1_hor1_start_Y
create_net -name buffer_tree_horizontal_ref_clk_1_Y
create_net -name buffer_tree_horizontal_ref_clk_2_Y
create_net -name buffer_tree_horizontal_ref_clk_3_Y
create_net -name buffer_tree_horizontal_ref_clk_4_Y
create_net -name buffer_tree_horizontal_ref_clk_5_Y
create_net -name buffer_tree_horizontal_ref_clk_6_Y
create_net -name ref_clk_branch2_hor4_start_Y
create_net -name buffer_tree_horizontal_hor4_ref_clk_1_Y
create_net -name buffer_tree_horizontal_hor4_ref_clk_2_Y
create_net -name buffer_tree_horizontal_hor4_ref_clk_3_Y
create_net -name buffer_tree_horizontal_hor4_ref_clk_4_Y
create_net -name buffer_tree_horizontal_hor4_ref_clk_5_Y
create_net -name buffer_tree_horizontal_hor4_ref_clk_6_Y
create_net -name buffer_tree_horizontal_hor4_ref_clk_7_Y
create_net -name buffer_tree_horizontal_hor4_ref_clk_8_Y
create_net -name ref_clk_branch3_hor5_start_Y
create_net -name buffer_tree_horizontal_hor5_ref_clk_1_Y
create_net -name buffer_tree_horizontal_hor5_ref_clk_2_Y
create_net -name buffer_tree_horizontal_hor5_ref_clk_3_Y
create_net -name buffer_tree_horizontal_hor5_ref_clk_4_Y
create_net -name buffer_tree_horizontal_hor5_ref_clk_5_Y
create_net -name buffer_tree_horizontal_hor5_ref_clk_6_Y
create_net -name buffer_tree_horizontal_hor5_ref_clk_7_Y
create_net -name soc_clk_ione_ctm4_clk_out_31_4_clock_buf_1_eco_1_Y
create_net -name mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_1_eco_1_Y

# ============================================================
# Step 2: Place and connect spine mgt_clk_spine_ver_main level L1
# ============================================================

# mgt_clk_spine_ver_main_L1_inv1  lower-left (5695.32, 5640.86) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_L1_inv1
place_inst mgt_clk_spine_ver_main_L1_inv1 5695.32 5640.86 R0
set_db inst:mgt_clk_spine_ver_main_L1_inv1 .place_status fixed
connect mgt_clk_spine_ver_main_L1_inv1/A -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_7_Y
connect mgt_clk_spine_ver_main_L1_inv1/Y -net mgt_clk_spine_ver_main_L1_inv1_Y

# mgt_clk_spine_ver_main_L1_inv2  lower-left (5695.32, 6837.454) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_L1_inv2
place_inst mgt_clk_spine_ver_main_L1_inv2 5695.32 6837.454 MX
set_db inst:mgt_clk_spine_ver_main_L1_inv2 .place_status fixed
connect mgt_clk_spine_ver_main_L1_inv2/A -net mgt_clk_spine_ver_main_L1_inv1_Y
connect mgt_clk_spine_ver_main_L1_inv2/Y -net mgt_clk_spine_ver_main_L1_inv2_Y

# mgt_clk_spine_ver_main_L1_inv3  lower-left (5689.44, 8044.462) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_L1_inv3
place_inst mgt_clk_spine_ver_main_L1_inv3 5689.44 8044.462 MX
set_db inst:mgt_clk_spine_ver_main_L1_inv3 .place_status fixed
connect mgt_clk_spine_ver_main_L1_inv3/A -net mgt_clk_spine_ver_main_L1_inv2_Y
connect mgt_clk_spine_ver_main_L1_inv3/Y -net mgt_clk_spine_ver_main_L1_inv3_Y

# mgt_clk_spine_ver_main_mirror_L1_inv1  lower-left (5695.32, 5620.794) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_mirror_L1_inv1
place_inst mgt_clk_spine_ver_main_mirror_L1_inv1 5695.32 5620.794 MX
set_db inst:mgt_clk_spine_ver_main_mirror_L1_inv1 .place_status fixed
connect mgt_clk_spine_ver_main_mirror_L1_inv1/A -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_7_Y
connect mgt_clk_spine_ver_main_mirror_L1_inv1/Y -net mgt_clk_spine_ver_main_mirror_L1_inv1_Y

# mgt_clk_spine_ver_main_mirror_L1_inv2  lower-left (5695.32, 4424.708) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_mirror_L1_inv2
place_inst mgt_clk_spine_ver_main_mirror_L1_inv2 5695.32 4424.708 R0
set_db inst:mgt_clk_spine_ver_main_mirror_L1_inv2 .place_status fixed
connect mgt_clk_spine_ver_main_mirror_L1_inv2/A -net mgt_clk_spine_ver_main_mirror_L1_inv1_Y
connect mgt_clk_spine_ver_main_mirror_L1_inv2/Y -net mgt_clk_spine_ver_main_mirror_L1_inv2_Y

# mgt_clk_spine_ver_main_mirror_L1_inv3  lower-left (5605.08, 3313.204) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_mirror_L1_inv3
place_inst mgt_clk_spine_ver_main_mirror_L1_inv3 5605.08 3313.204 R0
set_db inst:mgt_clk_spine_ver_main_mirror_L1_inv3 .place_status fixed
connect mgt_clk_spine_ver_main_mirror_L1_inv3/A -net mgt_clk_spine_ver_main_mirror_L1_inv2_Y
connect mgt_clk_spine_ver_main_mirror_L1_inv3/Y -net mgt_clk_spine_ver_main_mirror_L1_inv3_Y

# ============================================================
# Step 3: Place and connect spine mgt_clk_spine_ver_main level L2
# ============================================================

# mgt_clk_spine_ver_main_L2_inv1  lower-left (5686.32, 8037.35) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_L2_inv1
place_inst mgt_clk_spine_ver_main_L2_inv1 5686.32 8037.35 MX
set_db inst:mgt_clk_spine_ver_main_L2_inv1 .place_status fixed
connect mgt_clk_spine_ver_main_L2_inv1/A -net mgt_clk_spine_ver_main_L1_inv2_Y
connect mgt_clk_spine_ver_main_L2_inv1/Y -net mgt_clk_spine_ver_main_L2_inv1_Y

# mgt_clk_spine_ver_main_mirror_L2_inv1  lower-left (5600.28, 3306.092) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_mirror_L2_inv1
place_inst mgt_clk_spine_ver_main_mirror_L2_inv1 5600.28 3306.092 R0
set_db inst:mgt_clk_spine_ver_main_mirror_L2_inv1 .place_status fixed
connect mgt_clk_spine_ver_main_mirror_L2_inv1/A -net mgt_clk_spine_ver_main_mirror_L1_inv2_Y
connect mgt_clk_spine_ver_main_mirror_L2_inv1/Y -net mgt_clk_spine_ver_main_mirror_L2_inv1_Y

# ============================================================
# Step 4: Place and connect spine mgt_clk_spine_ver_main level L3
# ============================================================

# mgt_clk_spine_ver_main_L3_inv1  lower-left (5686.68, 9240.802) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_L3_inv1
place_inst mgt_clk_spine_ver_main_L3_inv1 5686.68 9240.802 MX
set_db inst:mgt_clk_spine_ver_main_L3_inv1 .place_status fixed
connect mgt_clk_spine_ver_main_L3_inv1/A -net mgt_clk_spine_ver_main_L1_inv3_Y
connect mgt_clk_spine_ver_main_L3_inv1/Y -net mgt_clk_spine_ver_main_L3_inv1_Y

# mgt_clk_spine_ver_main_L3_inv2  lower-left (5686.68, 6844.312) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_L3_inv2
place_inst mgt_clk_spine_ver_main_L3_inv2 5686.68 6844.312 R0
set_db inst:mgt_clk_spine_ver_main_L3_inv2 .place_status fixed
connect mgt_clk_spine_ver_main_L3_inv2/A -net mgt_clk_spine_ver_main_L2_inv1_Y
connect mgt_clk_spine_ver_main_L3_inv2/Y -net mgt_clk_spine_ver_main_L3_inv2_Y

# mgt_clk_spine_ver_main_mirror_L3_inv1  lower-left (5597.4, 2108.736) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_mirror_L3_inv1
place_inst mgt_clk_spine_ver_main_mirror_L3_inv1 5597.4 2108.736 R0
set_db inst:mgt_clk_spine_ver_main_mirror_L3_inv1 .place_status fixed
connect mgt_clk_spine_ver_main_mirror_L3_inv1/A -net mgt_clk_spine_ver_main_mirror_L1_inv3_Y
connect mgt_clk_spine_ver_main_mirror_L3_inv1/Y -net mgt_clk_spine_ver_main_mirror_L3_inv1_Y

# mgt_clk_spine_ver_main_mirror_L3_inv2  lower-left (5686.68, 4417.85) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_mirror_L3_inv2
place_inst mgt_clk_spine_ver_main_mirror_L3_inv2 5686.68 4417.85 MX
set_db inst:mgt_clk_spine_ver_main_mirror_L3_inv2 .place_status fixed
connect mgt_clk_spine_ver_main_mirror_L3_inv2/A -net mgt_clk_spine_ver_main_mirror_L2_inv1_Y
connect mgt_clk_spine_ver_main_mirror_L3_inv2/Y -net mgt_clk_spine_ver_main_mirror_L3_inv2_Y

# ============================================================
# Step 5: Place and connect spine mgt_clk_spine_ver_main level L4
# ============================================================

# mgt_clk_spine_ver_main_L4_inv1  lower-left (5683.8, 9841.258) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_L4_inv1
place_inst mgt_clk_spine_ver_main_L4_inv1 5683.8 9841.258 MX
set_db inst:mgt_clk_spine_ver_main_L4_inv1 .place_status fixed
connect mgt_clk_spine_ver_main_L4_inv1/A -net mgt_clk_spine_ver_main_L3_inv1_Y
connect mgt_clk_spine_ver_main_L4_inv1/Y -net mgt_clk_spine_ver_main_L4_inv1_Y

# mgt_clk_spine_ver_main_L4_inv2  lower-left (5683.8, 8641.108) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_L4_inv2
place_inst mgt_clk_spine_ver_main_L4_inv2 5683.8 8641.108 R0
set_db inst:mgt_clk_spine_ver_main_L4_inv2 .place_status fixed
connect mgt_clk_spine_ver_main_L4_inv2/A -net mgt_clk_spine_ver_main_L3_inv1_Y
connect mgt_clk_spine_ver_main_L4_inv2/Y -net mgt_clk_spine_ver_main_L4_inv2_Y

# mgt_clk_spine_ver_main_L4_inv3  lower-left (5683.8, 7440.958) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_L4_inv3
place_inst mgt_clk_spine_ver_main_L4_inv3 5683.8 7440.958 MX
set_db inst:mgt_clk_spine_ver_main_L4_inv3 .place_status fixed
connect mgt_clk_spine_ver_main_L4_inv3/A -net mgt_clk_spine_ver_main_L3_inv2_Y
connect mgt_clk_spine_ver_main_L4_inv3/Y -net mgt_clk_spine_ver_main_L4_inv3_Y

# mgt_clk_spine_ver_main_L4_inv4  lower-left (5683.8, 6240.808) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_L4_inv4
place_inst mgt_clk_spine_ver_main_L4_inv4 5683.8 6240.808 R0
set_db inst:mgt_clk_spine_ver_main_L4_inv4 .place_status fixed
connect mgt_clk_spine_ver_main_L4_inv4/A -net mgt_clk_spine_ver_main_L3_inv2_Y
connect mgt_clk_spine_ver_main_L4_inv4/Y -net mgt_clk_spine_ver_main_L4_inv4_Y

# mgt_clk_spine_ver_main_mirror_L4_inv1  lower-left (5594.52, 1508.788) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_mirror_L4_inv1
place_inst mgt_clk_spine_ver_main_mirror_L4_inv1 5594.52 1508.788 R0
set_db inst:mgt_clk_spine_ver_main_mirror_L4_inv1 .place_status fixed
connect mgt_clk_spine_ver_main_mirror_L4_inv1/A -net mgt_clk_spine_ver_main_mirror_L3_inv1_Y
connect mgt_clk_spine_ver_main_mirror_L4_inv1/Y -net mgt_clk_spine_ver_main_mirror_L4_inv1_Y

# mgt_clk_spine_ver_main_mirror_L4_inv2  lower-left (5594.52, 2708.938) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_mirror_L4_inv2
place_inst mgt_clk_spine_ver_main_mirror_L4_inv2 5594.52 2708.938 MX
set_db inst:mgt_clk_spine_ver_main_mirror_L4_inv2 .place_status fixed
connect mgt_clk_spine_ver_main_mirror_L4_inv2/A -net mgt_clk_spine_ver_main_mirror_L3_inv1_Y
connect mgt_clk_spine_ver_main_mirror_L4_inv2/Y -net mgt_clk_spine_ver_main_mirror_L4_inv2_Y

# mgt_clk_spine_ver_main_mirror_L4_inv3  lower-left (5683.8, 3821.204) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_mirror_L4_inv3
place_inst mgt_clk_spine_ver_main_mirror_L4_inv3 5683.8 3821.204 R0
set_db inst:mgt_clk_spine_ver_main_mirror_L4_inv3 .place_status fixed
connect mgt_clk_spine_ver_main_mirror_L4_inv3/A -net mgt_clk_spine_ver_main_mirror_L3_inv2_Y
connect mgt_clk_spine_ver_main_mirror_L4_inv3/Y -net mgt_clk_spine_ver_main_mirror_L4_inv3_Y

# mgt_clk_spine_ver_main_mirror_L4_inv4  lower-left (5683.8, 5020.846) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_ver_main_mirror_L4_inv4
place_inst mgt_clk_spine_ver_main_mirror_L4_inv4 5683.8 5020.846 MX
set_db inst:mgt_clk_spine_ver_main_mirror_L4_inv4 .place_status fixed
connect mgt_clk_spine_ver_main_mirror_L4_inv4/A -net mgt_clk_spine_ver_main_mirror_L3_inv2_Y
connect mgt_clk_spine_ver_main_mirror_L4_inv4/Y -net mgt_clk_spine_ver_main_mirror_L4_inv4_Y

# ============================================================
# Step 6: Place and connect spine mgt_clk_spine_bot level L1
# ============================================================

# mgt_clk_spine_bot_L1_inv1  lower-left (5585.88, 2986.052) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_bot_L1_inv1
place_inst mgt_clk_spine_bot_L1_inv1 5585.88 2986.052 R0
set_db inst:mgt_clk_spine_bot_L1_inv1 .place_status fixed
connect mgt_clk_spine_bot_L1_inv1/A -net mgt_spine_connect_bot_mid_buffer_2_Y
connect mgt_clk_spine_bot_L1_inv1/Y -net mgt_clk_spine_bot_L1_inv1_Y

# mgt_clk_spine_bot_mirror_L1_inv1  lower-left (5585.88, 2965.986) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_bot_mirror_L1_inv1
place_inst mgt_clk_spine_bot_mirror_L1_inv1 5585.88 2965.986 MX
set_db inst:mgt_clk_spine_bot_mirror_L1_inv1 .place_status fixed
connect mgt_clk_spine_bot_mirror_L1_inv1/A -net mgt_spine_connect_bot_mid_buffer_2_Y
connect mgt_clk_spine_bot_mirror_L1_inv1/Y -net mgt_clk_spine_bot_mirror_L1_inv1_Y

# ============================================================
# Step 7: Place and connect spine mgt_clk_spine_bot level L2
# ============================================================

# mgt_clk_spine_bot_L2_inv1  lower-left (5675.16, 4193.822) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_bot_L2_inv1
place_inst mgt_clk_spine_bot_L2_inv1 5675.16 4193.822 MX
set_db inst:mgt_clk_spine_bot_L2_inv1 .place_status fixed
connect mgt_clk_spine_bot_L2_inv1/A -net mgt_clk_spine_bot_L1_inv1_Y
connect mgt_clk_spine_bot_L2_inv1/Y -net mgt_clk_spine_bot_L2_inv1_Y

# mgt_clk_spine_bot_mirror_L2_inv1  lower-left (5583, 1666.268) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_bot_mirror_L2_inv1
place_inst mgt_clk_spine_bot_mirror_L2_inv1 5583 1666.268 R0
set_db inst:mgt_clk_spine_bot_mirror_L2_inv1 .place_status fixed
connect mgt_clk_spine_bot_mirror_L2_inv1/A -net mgt_clk_spine_bot_mirror_L1_inv1_Y
connect mgt_clk_spine_bot_mirror_L2_inv1/Y -net mgt_clk_spine_bot_mirror_L2_inv1_Y

# ============================================================
# Step 8: Place and connect spine mgt_clk_spine_bot level L3
# ============================================================

# mgt_clk_spine_bot_L3_inv1  lower-left (5672.28, 4844.062) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_bot_L3_inv1
place_inst mgt_clk_spine_bot_L3_inv1 5672.28 4844.062 MX
set_db inst:mgt_clk_spine_bot_L3_inv1 .place_status fixed
connect mgt_clk_spine_bot_L3_inv1/A -net mgt_clk_spine_bot_L2_inv1_Y
connect mgt_clk_spine_bot_L3_inv1/Y -net mgt_clk_spine_bot_L3_inv1_Y

# mgt_clk_spine_bot_L3_inv2  lower-left (5672.28, 3543.836) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_bot_L3_inv2
place_inst mgt_clk_spine_bot_L3_inv2 5672.28 3543.836 R0
set_db inst:mgt_clk_spine_bot_L3_inv2 .place_status fixed
connect mgt_clk_spine_bot_L3_inv2/A -net mgt_clk_spine_bot_L2_inv1_Y
connect mgt_clk_spine_bot_L3_inv2/Y -net mgt_clk_spine_bot_L3_inv2_Y

# mgt_clk_spine_bot_mirror_L3_inv1  lower-left (5580.12, 1016.028) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_bot_mirror_L3_inv1
place_inst mgt_clk_spine_bot_mirror_L3_inv1 5580.12 1016.028 R0
set_db inst:mgt_clk_spine_bot_mirror_L3_inv1 .place_status fixed
connect mgt_clk_spine_bot_mirror_L3_inv1/A -net mgt_clk_spine_bot_mirror_L2_inv1_Y
connect mgt_clk_spine_bot_mirror_L3_inv1/Y -net mgt_clk_spine_bot_mirror_L3_inv1_Y

# mgt_clk_spine_bot_mirror_L3_inv2  lower-left (5580.12, 2316.254) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_bot_mirror_L3_inv2
place_inst mgt_clk_spine_bot_mirror_L3_inv2 5580.12 2316.254 MX
set_db inst:mgt_clk_spine_bot_mirror_L3_inv2 .place_status fixed
connect mgt_clk_spine_bot_mirror_L3_inv2/A -net mgt_clk_spine_bot_mirror_L2_inv1_Y
connect mgt_clk_spine_bot_mirror_L3_inv2/Y -net mgt_clk_spine_bot_mirror_L3_inv2_Y

# ============================================================
# Step 9: Place and connect spine mgt_clk_spine_top level L1
# ============================================================

# mgt_clk_spine_top_L1_inv1  lower-left (5678.04, 11054.108) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_top_L1_inv1
place_inst mgt_clk_spine_top_L1_inv1 5678.04 11054.108 R0
set_db inst:mgt_clk_spine_top_L1_inv1 .place_status fixed
connect mgt_clk_spine_top_L1_inv1/A -net mgt_spine_connect_top_mid_buffer_2_Y
connect mgt_clk_spine_top_L1_inv1/Y -net mgt_clk_spine_top_L1_inv1_Y

# mgt_clk_spine_top_mirror_L1_inv1  lower-left (5678.04, 11034.042) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_top_mirror_L1_inv1
place_inst mgt_clk_spine_top_mirror_L1_inv1 5678.04 11034.042 MX
set_db inst:mgt_clk_spine_top_mirror_L1_inv1 .place_status fixed
connect mgt_clk_spine_top_mirror_L1_inv1/A -net mgt_spine_connect_top_mid_buffer_2_Y
connect mgt_clk_spine_top_mirror_L1_inv1/Y -net mgt_clk_spine_top_mirror_L1_inv1_Y

# ============================================================
# Step 10: Place and connect spine mgt_clk_spine_top level L2
# ============================================================

# mgt_clk_spine_top_L2_inv1  lower-left (5675.16, 12354.334) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_top_L2_inv1
place_inst mgt_clk_spine_top_L2_inv1 5675.16 12354.334 MX
set_db inst:mgt_clk_spine_top_L2_inv1 .place_status fixed
connect mgt_clk_spine_top_L2_inv1/A -net mgt_clk_spine_top_L1_inv1_Y
connect mgt_clk_spine_top_L2_inv1/Y -net mgt_clk_spine_top_L2_inv1_Y

# mgt_clk_spine_top_mirror_L2_inv1  lower-left (5675.16, 9734.324) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_top_mirror_L2_inv1
place_inst mgt_clk_spine_top_mirror_L2_inv1 5675.16 9734.324 R0
set_db inst:mgt_clk_spine_top_mirror_L2_inv1 .place_status fixed
connect mgt_clk_spine_top_mirror_L2_inv1/A -net mgt_clk_spine_top_mirror_L1_inv1_Y
connect mgt_clk_spine_top_mirror_L2_inv1/Y -net mgt_clk_spine_top_mirror_L2_inv1_Y

# ============================================================
# Step 11: Place and connect spine mgt_clk_spine_top level L3
# ============================================================

# mgt_clk_spine_top_L3_inv1  lower-left (5672.28, 13004.066) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_top_L3_inv1
place_inst mgt_clk_spine_top_L3_inv1 5672.28 13004.066 MX
set_db inst:mgt_clk_spine_top_L3_inv1 .place_status fixed
connect mgt_clk_spine_top_L3_inv1/A -net mgt_clk_spine_top_L2_inv1_Y
connect mgt_clk_spine_top_L3_inv1/Y -net mgt_clk_spine_top_L3_inv1_Y

# mgt_clk_spine_top_L3_inv2  lower-left (5672.28, 11704.348) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_top_L3_inv2
place_inst mgt_clk_spine_top_L3_inv2 5672.28 11704.348 R0
set_db inst:mgt_clk_spine_top_L3_inv2 .place_status fixed
connect mgt_clk_spine_top_L3_inv2/A -net mgt_clk_spine_top_L2_inv1_Y
connect mgt_clk_spine_top_L3_inv2/Y -net mgt_clk_spine_top_L3_inv2_Y

# mgt_clk_spine_top_mirror_L3_inv1  lower-left (5672.28, 9084.084) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_top_mirror_L3_inv1
place_inst mgt_clk_spine_top_mirror_L3_inv1 5672.28 9084.084 R0
set_db inst:mgt_clk_spine_top_mirror_L3_inv1 .place_status fixed
connect mgt_clk_spine_top_mirror_L3_inv1/A -net mgt_clk_spine_top_mirror_L2_inv1_Y
connect mgt_clk_spine_top_mirror_L3_inv1/Y -net mgt_clk_spine_top_mirror_L3_inv1_Y

# mgt_clk_spine_top_mirror_L3_inv2  lower-left (5672.28, 10384.31) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_top_mirror_L3_inv2
place_inst mgt_clk_spine_top_mirror_L3_inv2 5672.28 10384.31 MX
set_db inst:mgt_clk_spine_top_mirror_L3_inv2 .place_status fixed
connect mgt_clk_spine_top_mirror_L3_inv2/A -net mgt_clk_spine_top_mirror_L2_inv1_Y
connect mgt_clk_spine_top_mirror_L3_inv2/Y -net mgt_clk_spine_top_mirror_L3_inv2_Y

# ============================================================
# Step 12: Place and connect spine soc_clk_spine_ver_main level L1
# ============================================================

# soc_clk_spine_ver_main_L1_inv1  lower-left (5660.76, 5675.404) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_spine_ver_main_L1_inv1
place_inst soc_clk_spine_ver_main_L1_inv1 5660.76 5675.404 R0
set_db inst:soc_clk_spine_ver_main_L1_inv1 .place_status fixed
connect soc_clk_spine_ver_main_L1_inv1/A -net soc_clk_ione_ctm4_clk_out_31_4_clock_buf_7_Y
connect soc_clk_spine_ver_main_L1_inv1/Y -net soc_clk_spine_ver_main_L1_inv1_Y

# soc_clk_spine_ver_main_L1_inv2  lower-left (5660.76, 6871.998) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_spine_ver_main_L1_inv2
place_inst soc_clk_spine_ver_main_L1_inv2 5660.76 6871.998 MX
set_db inst:soc_clk_spine_ver_main_L1_inv2 .place_status fixed
connect soc_clk_spine_ver_main_L1_inv2/A -net soc_clk_spine_ver_main_L1_inv1_Y
connect soc_clk_spine_ver_main_L1_inv2/Y -net soc_clk_spine_ver_main_L1_inv2_Y

# soc_clk_spine_ver_main_L1_inv3  lower-left (5654.88, 8079.006) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_spine_ver_main_L1_inv3
place_inst soc_clk_spine_ver_main_L1_inv3 5654.88 8079.006 MX
set_db inst:soc_clk_spine_ver_main_L1_inv3 .place_status fixed
connect soc_clk_spine_ver_main_L1_inv3/A -net soc_clk_spine_ver_main_L1_inv2_Y
connect soc_clk_spine_ver_main_L1_inv3/Y -net soc_clk_spine_ver_main_L1_inv3_Y

# soc_clk_spine_ver_main_mirror_L1_inv1  lower-left (5660.76, 5655.338) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_spine_ver_main_mirror_L1_inv1
place_inst soc_clk_spine_ver_main_mirror_L1_inv1 5660.76 5655.338 MX
set_db inst:soc_clk_spine_ver_main_mirror_L1_inv1 .place_status fixed
connect soc_clk_spine_ver_main_mirror_L1_inv1/A -net soc_clk_ione_ctm4_clk_out_31_4_clock_buf_7_Y
connect soc_clk_spine_ver_main_mirror_L1_inv1/Y -net soc_clk_spine_ver_main_mirror_L1_inv1_Y

# soc_clk_spine_ver_main_mirror_L1_inv2  lower-left (5660.76, 4459.252) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_spine_ver_main_mirror_L1_inv2
place_inst soc_clk_spine_ver_main_mirror_L1_inv2 5660.76 4459.252 R0
set_db inst:soc_clk_spine_ver_main_mirror_L1_inv2 .place_status fixed
connect soc_clk_spine_ver_main_mirror_L1_inv2/A -net soc_clk_spine_ver_main_mirror_L1_inv1_Y
connect soc_clk_spine_ver_main_mirror_L1_inv2/Y -net soc_clk_spine_ver_main_mirror_L1_inv2_Y

# soc_clk_spine_ver_main_mirror_L1_inv3  lower-left (5570.52, 3347.748) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_spine_ver_main_mirror_L1_inv3
place_inst soc_clk_spine_ver_main_mirror_L1_inv3 5570.52 3347.748 R0
set_db inst:soc_clk_spine_ver_main_mirror_L1_inv3 .place_status fixed
connect soc_clk_spine_ver_main_mirror_L1_inv3/A -net soc_clk_spine_ver_main_mirror_L1_inv2_Y
connect soc_clk_spine_ver_main_mirror_L1_inv3/Y -net soc_clk_spine_ver_main_mirror_L1_inv3_Y

# ============================================================
# Step 13: Place and connect spine soc_clk_spine_ver_main level L2
# ============================================================

# soc_clk_spine_ver_main_L2_inv1  lower-left (5651.76, 8071.894) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_spine_ver_main_L2_inv1
place_inst soc_clk_spine_ver_main_L2_inv1 5651.76 8071.894 MX
set_db inst:soc_clk_spine_ver_main_L2_inv1 .place_status fixed
connect soc_clk_spine_ver_main_L2_inv1/A -net soc_clk_spine_ver_main_L1_inv2_Y
connect soc_clk_spine_ver_main_L2_inv1/Y -net soc_clk_spine_ver_main_L2_inv1_Y

# soc_clk_spine_ver_main_mirror_L2_inv1  lower-left (5565.72, 3340.636) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_spine_ver_main_mirror_L2_inv1
place_inst soc_clk_spine_ver_main_mirror_L2_inv1 5565.72 3340.636 R0
set_db inst:soc_clk_spine_ver_main_mirror_L2_inv1 .place_status fixed
connect soc_clk_spine_ver_main_mirror_L2_inv1/A -net soc_clk_spine_ver_main_mirror_L1_inv2_Y
connect soc_clk_spine_ver_main_mirror_L2_inv1/Y -net soc_clk_spine_ver_main_mirror_L2_inv1_Y

# ============================================================
# Step 14: Place and connect spine soc_clk_spine_ver_main level L3
# ============================================================

# soc_clk_spine_ver_main_L3_inv1  lower-left (5652.12, 9275.346) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_spine_ver_main_L3_inv1
place_inst soc_clk_spine_ver_main_L3_inv1 5652.12 9275.346 MX
set_db inst:soc_clk_spine_ver_main_L3_inv1 .place_status fixed
connect soc_clk_spine_ver_main_L3_inv1/A -net soc_clk_spine_ver_main_L1_inv3_Y
connect soc_clk_spine_ver_main_L3_inv1/Y -net soc_clk_spine_ver_main_L3_inv1_Y

# soc_clk_spine_ver_main_L3_inv2  lower-left (5652.12, 6878.856) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_spine_ver_main_L3_inv2
place_inst soc_clk_spine_ver_main_L3_inv2 5652.12 6878.856 R0
set_db inst:soc_clk_spine_ver_main_L3_inv2 .place_status fixed
connect soc_clk_spine_ver_main_L3_inv2/A -net soc_clk_spine_ver_main_L2_inv1_Y
connect soc_clk_spine_ver_main_L3_inv2/Y -net soc_clk_spine_ver_main_L3_inv2_Y

# soc_clk_spine_ver_main_mirror_L3_inv1  lower-left (5562.84, 2143.28) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_spine_ver_main_mirror_L3_inv1
place_inst soc_clk_spine_ver_main_mirror_L3_inv1 5562.84 2143.28 R0
set_db inst:soc_clk_spine_ver_main_mirror_L3_inv1 .place_status fixed
connect soc_clk_spine_ver_main_mirror_L3_inv1/A -net soc_clk_spine_ver_main_mirror_L1_inv3_Y
connect soc_clk_spine_ver_main_mirror_L3_inv1/Y -net soc_clk_spine_ver_main_mirror_L3_inv1_Y

# soc_clk_spine_ver_main_mirror_L3_inv2  lower-left (5652.12, 4452.394) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_spine_ver_main_mirror_L3_inv2
place_inst soc_clk_spine_ver_main_mirror_L3_inv2 5652.12 4452.394 MX
set_db inst:soc_clk_spine_ver_main_mirror_L3_inv2 .place_status fixed
connect soc_clk_spine_ver_main_mirror_L3_inv2/A -net soc_clk_spine_ver_main_mirror_L2_inv1_Y
connect soc_clk_spine_ver_main_mirror_L3_inv2/Y -net soc_clk_spine_ver_main_mirror_L3_inv2_Y

# ============================================================
# Step 15: Place and connect spine soc_clk_spine_ver_main level L4
# ============================================================

# soc_clk_spine_ver_main_L4_inv1  lower-left (5649.24, 9875.802) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_spine_ver_main_L4_inv1
place_inst soc_clk_spine_ver_main_L4_inv1 5649.24 9875.802 MX
set_db inst:soc_clk_spine_ver_main_L4_inv1 .place_status fixed
connect soc_clk_spine_ver_main_L4_inv1/A -net soc_clk_spine_ver_main_L3_inv1_Y
connect soc_clk_spine_ver_main_L4_inv1/Y -net soc_clk_spine_ver_main_L4_inv1_Y

# soc_clk_spine_ver_main_L4_inv2  lower-left (5649.24, 8675.652) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_spine_ver_main_L4_inv2
place_inst soc_clk_spine_ver_main_L4_inv2 5649.24 8675.652 R0
set_db inst:soc_clk_spine_ver_main_L4_inv2 .place_status fixed
connect soc_clk_spine_ver_main_L4_inv2/A -net soc_clk_spine_ver_main_L3_inv1_Y
connect soc_clk_spine_ver_main_L4_inv2/Y -net soc_clk_spine_ver_main_L4_inv2_Y

# soc_clk_spine_ver_main_L4_inv3  lower-left (5649.24, 7475.502) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_spine_ver_main_L4_inv3
place_inst soc_clk_spine_ver_main_L4_inv3 5649.24 7475.502 MX
set_db inst:soc_clk_spine_ver_main_L4_inv3 .place_status fixed
connect soc_clk_spine_ver_main_L4_inv3/A -net soc_clk_spine_ver_main_L3_inv2_Y
connect soc_clk_spine_ver_main_L4_inv3/Y -net soc_clk_spine_ver_main_L4_inv3_Y

# soc_clk_spine_ver_main_L4_inv4  lower-left (5649.24, 6275.352) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_spine_ver_main_L4_inv4
place_inst soc_clk_spine_ver_main_L4_inv4 5649.24 6275.352 R0
set_db inst:soc_clk_spine_ver_main_L4_inv4 .place_status fixed
connect soc_clk_spine_ver_main_L4_inv4/A -net soc_clk_spine_ver_main_L3_inv2_Y
connect soc_clk_spine_ver_main_L4_inv4/Y -net soc_clk_spine_ver_main_L4_inv4_Y

# soc_clk_spine_ver_main_mirror_L4_inv1  lower-left (5559.96, 1543.332) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_spine_ver_main_mirror_L4_inv1
place_inst soc_clk_spine_ver_main_mirror_L4_inv1 5559.96 1543.332 R0
set_db inst:soc_clk_spine_ver_main_mirror_L4_inv1 .place_status fixed
connect soc_clk_spine_ver_main_mirror_L4_inv1/A -net soc_clk_spine_ver_main_mirror_L3_inv1_Y
connect soc_clk_spine_ver_main_mirror_L4_inv1/Y -net soc_clk_spine_ver_main_mirror_L4_inv1_Y

# soc_clk_spine_ver_main_mirror_L4_inv2  lower-left (5559.96, 2743.482) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_spine_ver_main_mirror_L4_inv2
place_inst soc_clk_spine_ver_main_mirror_L4_inv2 5559.96 2743.482 MX
set_db inst:soc_clk_spine_ver_main_mirror_L4_inv2 .place_status fixed
connect soc_clk_spine_ver_main_mirror_L4_inv2/A -net soc_clk_spine_ver_main_mirror_L3_inv1_Y
connect soc_clk_spine_ver_main_mirror_L4_inv2/Y -net soc_clk_spine_ver_main_mirror_L4_inv2_Y

# soc_clk_spine_ver_main_mirror_L4_inv3  lower-left (5649.24, 3855.748) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_spine_ver_main_mirror_L4_inv3
place_inst soc_clk_spine_ver_main_mirror_L4_inv3 5649.24 3855.748 R0
set_db inst:soc_clk_spine_ver_main_mirror_L4_inv3 .place_status fixed
connect soc_clk_spine_ver_main_mirror_L4_inv3/A -net soc_clk_spine_ver_main_mirror_L3_inv2_Y
connect soc_clk_spine_ver_main_mirror_L4_inv3/Y -net soc_clk_spine_ver_main_mirror_L4_inv3_Y

# soc_clk_spine_ver_main_mirror_L4_inv4  lower-left (5649.24, 5055.39) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_spine_ver_main_mirror_L4_inv4
place_inst soc_clk_spine_ver_main_mirror_L4_inv4 5649.24 5055.39 MX
set_db inst:soc_clk_spine_ver_main_mirror_L4_inv4 .place_status fixed
connect soc_clk_spine_ver_main_mirror_L4_inv4/A -net soc_clk_spine_ver_main_mirror_L3_inv2_Y
connect soc_clk_spine_ver_main_mirror_L4_inv4/Y -net soc_clk_spine_ver_main_mirror_L4_inv4_Y

# ============================================================
# Step 16: Place and connect spine soc_clk_bot level L1
# ============================================================

# soc_clk_bot_L1_inv1  lower-left (5551.32, 3020.596) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_bot_L1_inv1
place_inst soc_clk_bot_L1_inv1 5551.32 3020.596 R0
set_db inst:soc_clk_bot_L1_inv1 .place_status fixed
connect soc_clk_bot_L1_inv1/A -net spine_connect_bot_soc_clk_bot_mid_buffer2_Y
connect soc_clk_bot_L1_inv1/Y -net soc_clk_bot_L1_inv1_Y

# soc_clk_bot_mirror_L1_inv1  lower-left (5551.32, 3000.53) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_bot_mirror_L1_inv1
place_inst soc_clk_bot_mirror_L1_inv1 5551.32 3000.53 MX
set_db inst:soc_clk_bot_mirror_L1_inv1 .place_status fixed
connect soc_clk_bot_mirror_L1_inv1/A -net spine_connect_bot_soc_clk_bot_mid_buffer2_Y
connect soc_clk_bot_mirror_L1_inv1/Y -net soc_clk_bot_mirror_L1_inv1_Y

# ============================================================
# Step 17: Place and connect spine soc_clk_bot level L2
# ============================================================

# soc_clk_bot_L2_inv1  lower-left (5640.6, 4228.366) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_bot_L2_inv1
place_inst soc_clk_bot_L2_inv1 5640.6 4228.366 MX
set_db inst:soc_clk_bot_L2_inv1 .place_status fixed
connect soc_clk_bot_L2_inv1/A -net soc_clk_bot_L1_inv1_Y
connect soc_clk_bot_L2_inv1/Y -net soc_clk_bot_L2_inv1_Y

# soc_clk_bot_mirror_L2_inv1  lower-left (5548.44, 1700.812) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_bot_mirror_L2_inv1
place_inst soc_clk_bot_mirror_L2_inv1 5548.44 1700.812 R0
set_db inst:soc_clk_bot_mirror_L2_inv1 .place_status fixed
connect soc_clk_bot_mirror_L2_inv1/A -net soc_clk_bot_mirror_L1_inv1_Y
connect soc_clk_bot_mirror_L2_inv1/Y -net soc_clk_bot_mirror_L2_inv1_Y

# ============================================================
# Step 18: Place and connect spine soc_clk_bot level L3
# ============================================================

# soc_clk_bot_L3_inv1  lower-left (5637.72, 4878.606) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_bot_L3_inv1
place_inst soc_clk_bot_L3_inv1 5637.72 4878.606 MX
set_db inst:soc_clk_bot_L3_inv1 .place_status fixed
connect soc_clk_bot_L3_inv1/A -net soc_clk_bot_L2_inv1_Y
connect soc_clk_bot_L3_inv1/Y -net soc_clk_bot_L3_inv1_Y

# soc_clk_bot_L3_inv2  lower-left (5637.72, 3578.38) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_bot_L3_inv2
place_inst soc_clk_bot_L3_inv2 5637.72 3578.38 R0
set_db inst:soc_clk_bot_L3_inv2 .place_status fixed
connect soc_clk_bot_L3_inv2/A -net soc_clk_bot_L2_inv1_Y
connect soc_clk_bot_L3_inv2/Y -net soc_clk_bot_L3_inv2_Y

# soc_clk_bot_mirror_L3_inv1  lower-left (5545.56, 1050.572) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_bot_mirror_L3_inv1
place_inst soc_clk_bot_mirror_L3_inv1 5545.56 1050.572 R0
set_db inst:soc_clk_bot_mirror_L3_inv1 .place_status fixed
connect soc_clk_bot_mirror_L3_inv1/A -net soc_clk_bot_mirror_L2_inv1_Y
connect soc_clk_bot_mirror_L3_inv1/Y -net soc_clk_bot_mirror_L3_inv1_Y

# soc_clk_bot_mirror_L3_inv2  lower-left (5545.56, 2350.798) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_bot_mirror_L3_inv2
place_inst soc_clk_bot_mirror_L3_inv2 5545.56 2350.798 MX
set_db inst:soc_clk_bot_mirror_L3_inv2 .place_status fixed
connect soc_clk_bot_mirror_L3_inv2/A -net soc_clk_bot_mirror_L2_inv1_Y
connect soc_clk_bot_mirror_L3_inv2/Y -net soc_clk_bot_mirror_L3_inv2_Y

# ============================================================
# Step 19: Place and connect spine soc_clk_top level L1
# ============================================================

# soc_clk_top_L1_inv1  lower-left (5643.48, 11089.16) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_top_L1_inv1
place_inst soc_clk_top_L1_inv1 5643.48 11089.16 R0
set_db inst:soc_clk_top_L1_inv1 .place_status fixed
connect soc_clk_top_L1_inv1/A -net mid_buffer_2_Y
connect soc_clk_top_L1_inv1/Y -net soc_clk_top_L1_inv1_Y

# soc_clk_top_mirror_L1_inv1  lower-left (5643.48, 11069.094) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_top_mirror_L1_inv1
place_inst soc_clk_top_mirror_L1_inv1 5643.48 11069.094 MX
set_db inst:soc_clk_top_mirror_L1_inv1 .place_status fixed
connect soc_clk_top_mirror_L1_inv1/A -net mid_buffer_2_Y
connect soc_clk_top_mirror_L1_inv1/Y -net soc_clk_top_mirror_L1_inv1_Y

# ============================================================
# Step 20: Place and connect spine soc_clk_top level L2
# ============================================================

# soc_clk_top_L2_inv1  lower-left (5640.6, 12389.386) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_top_L2_inv1
place_inst soc_clk_top_L2_inv1 5640.6 12389.386 MX
set_db inst:soc_clk_top_L2_inv1 .place_status fixed
connect soc_clk_top_L2_inv1/A -net soc_clk_top_L1_inv1_Y
connect soc_clk_top_L2_inv1/Y -net soc_clk_top_L2_inv1_Y

# soc_clk_top_mirror_L2_inv1  lower-left (5640.6, 9769.376) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_top_mirror_L2_inv1
place_inst soc_clk_top_mirror_L2_inv1 5640.6 9769.376 R0
set_db inst:soc_clk_top_mirror_L2_inv1 .place_status fixed
connect soc_clk_top_mirror_L2_inv1/A -net soc_clk_top_mirror_L1_inv1_Y
connect soc_clk_top_mirror_L2_inv1/Y -net soc_clk_top_mirror_L2_inv1_Y

# ============================================================
# Step 21: Place and connect spine soc_clk_top level L3
# ============================================================

# soc_clk_top_L3_inv1  lower-left (5637.72, 13039.118) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_top_L3_inv1
place_inst soc_clk_top_L3_inv1 5637.72 13039.118 MX
set_db inst:soc_clk_top_L3_inv1 .place_status fixed
connect soc_clk_top_L3_inv1/A -net soc_clk_top_L2_inv1_Y
connect soc_clk_top_L3_inv1/Y -net soc_clk_top_L3_inv1_Y

# soc_clk_top_L3_inv2  lower-left (5637.72, 11739.4) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_top_L3_inv2
place_inst soc_clk_top_L3_inv2 5637.72 11739.4 R0
set_db inst:soc_clk_top_L3_inv2 .place_status fixed
connect soc_clk_top_L3_inv2/A -net soc_clk_top_L2_inv1_Y
connect soc_clk_top_L3_inv2/Y -net soc_clk_top_L3_inv2_Y

# soc_clk_top_mirror_L3_inv1  lower-left (5637.72, 9119.136) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_top_mirror_L3_inv1
place_inst soc_clk_top_mirror_L3_inv1 5637.72 9119.136 R0
set_db inst:soc_clk_top_mirror_L3_inv1 .place_status fixed
connect soc_clk_top_mirror_L3_inv1/A -net soc_clk_top_mirror_L2_inv1_Y
connect soc_clk_top_mirror_L3_inv1/Y -net soc_clk_top_mirror_L3_inv1_Y

# soc_clk_top_mirror_L3_inv2  lower-left (5637.72, 10419.362) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_top_mirror_L3_inv2
place_inst soc_clk_top_mirror_L3_inv2 5637.72 10419.362 MX
set_db inst:soc_clk_top_mirror_L3_inv2 .place_status fixed
connect soc_clk_top_mirror_L3_inv2/A -net soc_clk_top_mirror_L2_inv1_Y
connect soc_clk_top_mirror_L3_inv2/Y -net soc_clk_top_mirror_L3_inv2_Y

# ============================================================
# Step 22: Place and connect spine mgt_clk_hor1 level L1
# ============================================================

# mgt_clk_hor1_L1_inv1  lower-left (2708.46, 10078.24) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor1_L1_inv1
place_inst mgt_clk_hor1_L1_inv1 2708.46 10078.24 R0
set_db inst:mgt_clk_hor1_L1_inv1 .place_status fixed
connect mgt_clk_hor1_L1_inv1/A -net mgt_clk_fwd_spine_connect_mid_buffer_2_Y
connect mgt_clk_hor1_L1_inv1/Y -net mgt_clk_hor1_L1_inv1_Y

# mgt_clk_hor1_mirror_L1_inv1  lower-left (2688.42, 10078.24) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor1_mirror_L1_inv1
place_inst mgt_clk_hor1_mirror_L1_inv1 2688.42 10078.24 MY
set_db inst:mgt_clk_hor1_mirror_L1_inv1 .place_status fixed
connect mgt_clk_hor1_mirror_L1_inv1/A -net mgt_clk_fwd_spine_connect_mid_buffer_2_Y
connect mgt_clk_hor1_mirror_L1_inv1/Y -net mgt_clk_hor1_mirror_L1_inv1_Y

# ============================================================
# Step 23: Place and connect spine mgt_clk_hor1 level L2
# ============================================================

# mgt_clk_hor1_L2_inv1  lower-left (4008.42, 10080.78) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor1_L2_inv1
place_inst mgt_clk_hor1_L2_inv1 4008.42 10080.78 R0
set_db inst:mgt_clk_hor1_L2_inv1 .place_status fixed
connect mgt_clk_hor1_L2_inv1/A -net mgt_clk_hor1_L1_inv1_Y
connect mgt_clk_hor1_L2_inv1/Y -net mgt_clk_hor1_L2_inv1_Y

# mgt_clk_hor1_mirror_L2_inv1  lower-left (1388.46, 10080.78) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor1_mirror_L2_inv1
place_inst mgt_clk_hor1_mirror_L2_inv1 1388.46 10080.78 MY
set_db inst:mgt_clk_hor1_mirror_L2_inv1 .place_status fixed
connect mgt_clk_hor1_mirror_L2_inv1/A -net mgt_clk_hor1_mirror_L1_inv1_Y
connect mgt_clk_hor1_mirror_L2_inv1/Y -net mgt_clk_hor1_mirror_L2_inv1_Y

# ============================================================
# Step 24: Place and connect spine mgt_clk_hor1 level L3
# ============================================================

# mgt_clk_hor1_L3_inv1  lower-left (4658.46, 10083.828) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor1_L3_inv1
place_inst mgt_clk_hor1_L3_inv1 4658.46 10083.828 R0
set_db inst:mgt_clk_hor1_L3_inv1 .place_status fixed
connect mgt_clk_hor1_L3_inv1/A -net mgt_clk_hor1_L2_inv1_Y
connect mgt_clk_hor1_L3_inv1/Y -net mgt_clk_hor1_L3_inv1_Y

# mgt_clk_hor1_L3_inv2  lower-left (3358.44, 10083.828) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor1_L3_inv2
place_inst mgt_clk_hor1_L3_inv2 3358.44 10083.828 R0
set_db inst:mgt_clk_hor1_L3_inv2 .place_status fixed
connect mgt_clk_hor1_L3_inv2/A -net mgt_clk_hor1_L2_inv1_Y
connect mgt_clk_hor1_L3_inv2/Y -net mgt_clk_hor1_L3_inv2_Y

# mgt_clk_hor1_mirror_L3_inv1  lower-left (738.42, 10083.828) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor1_mirror_L3_inv1
place_inst mgt_clk_hor1_mirror_L3_inv1 738.42 10083.828 MY
set_db inst:mgt_clk_hor1_mirror_L3_inv1 .place_status fixed
connect mgt_clk_hor1_mirror_L3_inv1/A -net mgt_clk_hor1_mirror_L2_inv1_Y
connect mgt_clk_hor1_mirror_L3_inv1/Y -net mgt_clk_hor1_mirror_L3_inv1_Y

# mgt_clk_hor1_mirror_L3_inv2  lower-left (2038.44, 10083.828) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor1_mirror_L3_inv2
place_inst mgt_clk_hor1_mirror_L3_inv2 2038.44 10083.828 MY
set_db inst:mgt_clk_hor1_mirror_L3_inv2 .place_status fixed
connect mgt_clk_hor1_mirror_L3_inv2/A -net mgt_clk_hor1_mirror_L2_inv1_Y
connect mgt_clk_hor1_mirror_L3_inv2/Y -net mgt_clk_hor1_mirror_L3_inv2_Y

# ============================================================
# Step 25: Place and connect spine mgt_clk_hor2 level L1
# ============================================================

# mgt_clk_hor2_L1_inv1  lower-left (2708.46, 8765.06) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor2_L1_inv1
place_inst mgt_clk_hor2_L1_inv1 2708.46 8765.06 R0
set_db inst:mgt_clk_hor2_L1_inv1 .place_status fixed
connect mgt_clk_hor2_L1_inv1/A -net mgt_clk_hor2_mgt_clk_fwd_spine_connect_mid_buffer_2_Y
connect mgt_clk_hor2_L1_inv1/Y -net mgt_clk_hor2_L1_inv1_Y

# mgt_clk_hor2_mirror_L1_inv1  lower-left (2688.42, 8765.06) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor2_mirror_L1_inv1
place_inst mgt_clk_hor2_mirror_L1_inv1 2688.42 8765.06 MY
set_db inst:mgt_clk_hor2_mirror_L1_inv1 .place_status fixed
connect mgt_clk_hor2_mirror_L1_inv1/A -net mgt_clk_hor2_mgt_clk_fwd_spine_connect_mid_buffer_2_Y
connect mgt_clk_hor2_mirror_L1_inv1/Y -net mgt_clk_hor2_mirror_L1_inv1_Y

# ============================================================
# Step 26: Place and connect spine mgt_clk_hor2 level L2
# ============================================================

# mgt_clk_hor2_L2_inv1  lower-left (4008.42, 8767.6) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor2_L2_inv1
place_inst mgt_clk_hor2_L2_inv1 4008.42 8767.6 R0
set_db inst:mgt_clk_hor2_L2_inv1 .place_status fixed
connect mgt_clk_hor2_L2_inv1/A -net mgt_clk_hor2_L1_inv1_Y
connect mgt_clk_hor2_L2_inv1/Y -net mgt_clk_hor2_L2_inv1_Y

# mgt_clk_hor2_mirror_L2_inv1  lower-left (1388.46, 8767.6) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor2_mirror_L2_inv1
place_inst mgt_clk_hor2_mirror_L2_inv1 1388.46 8767.6 MY
set_db inst:mgt_clk_hor2_mirror_L2_inv1 .place_status fixed
connect mgt_clk_hor2_mirror_L2_inv1/A -net mgt_clk_hor2_mirror_L1_inv1_Y
connect mgt_clk_hor2_mirror_L2_inv1/Y -net mgt_clk_hor2_mirror_L2_inv1_Y

# ============================================================
# Step 27: Place and connect spine mgt_clk_hor2 level L3
# ============================================================

# mgt_clk_hor2_L3_inv1  lower-left (4658.46, 8770.648) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor2_L3_inv1
place_inst mgt_clk_hor2_L3_inv1 4658.46 8770.648 R0
set_db inst:mgt_clk_hor2_L3_inv1 .place_status fixed
connect mgt_clk_hor2_L3_inv1/A -net mgt_clk_hor2_L2_inv1_Y
connect mgt_clk_hor2_L3_inv1/Y -net mgt_clk_hor2_L3_inv1_Y

# mgt_clk_hor2_L3_inv2  lower-left (3358.44, 8770.648) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor2_L3_inv2
place_inst mgt_clk_hor2_L3_inv2 3358.44 8770.648 R0
set_db inst:mgt_clk_hor2_L3_inv2 .place_status fixed
connect mgt_clk_hor2_L3_inv2/A -net mgt_clk_hor2_L2_inv1_Y
connect mgt_clk_hor2_L3_inv2/Y -net mgt_clk_hor2_L3_inv2_Y

# mgt_clk_hor2_mirror_L3_inv1  lower-left (738.42, 8770.648) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor2_mirror_L3_inv1
place_inst mgt_clk_hor2_mirror_L3_inv1 738.42 8770.648 MY
set_db inst:mgt_clk_hor2_mirror_L3_inv1 .place_status fixed
connect mgt_clk_hor2_mirror_L3_inv1/A -net mgt_clk_hor2_mirror_L2_inv1_Y
connect mgt_clk_hor2_mirror_L3_inv1/Y -net mgt_clk_hor2_mirror_L3_inv1_Y

# mgt_clk_hor2_mirror_L3_inv2  lower-left (2038.44, 8770.648) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor2_mirror_L3_inv2
place_inst mgt_clk_hor2_mirror_L3_inv2 2038.44 8770.648 MY
set_db inst:mgt_clk_hor2_mirror_L3_inv2 .place_status fixed
connect mgt_clk_hor2_mirror_L3_inv2/A -net mgt_clk_hor2_mirror_L2_inv1_Y
connect mgt_clk_hor2_mirror_L3_inv2/Y -net mgt_clk_hor2_mirror_L3_inv2_Y

# ============================================================
# Step 28: Place and connect spine mgt_clk_hor3 level L1
# ============================================================

# mgt_clk_hor3_L1_inv1  lower-left (2708.46, 6218.964) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor3_L1_inv1
place_inst mgt_clk_hor3_L1_inv1 2708.46 6218.964 R0
set_db inst:mgt_clk_hor3_L1_inv1 .place_status fixed
connect mgt_clk_hor3_L1_inv1/A -net mgt_clk_hor3_mgt_clk_fwd_spine_connect_mid_buffer_2_Y
connect mgt_clk_hor3_L1_inv1/Y -net mgt_clk_hor3_L1_inv1_Y

# mgt_clk_hor3_mirror_L1_inv1  lower-left (2688.42, 6218.964) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor3_mirror_L1_inv1
place_inst mgt_clk_hor3_mirror_L1_inv1 2688.42 6218.964 MY
set_db inst:mgt_clk_hor3_mirror_L1_inv1 .place_status fixed
connect mgt_clk_hor3_mirror_L1_inv1/A -net mgt_clk_hor3_mgt_clk_fwd_spine_connect_mid_buffer_2_Y
connect mgt_clk_hor3_mirror_L1_inv1/Y -net mgt_clk_hor3_mirror_L1_inv1_Y

# ============================================================
# Step 29: Place and connect spine mgt_clk_hor3 level L2
# ============================================================

# mgt_clk_hor3_L2_inv1  lower-left (4008.42, 6221.504) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor3_L2_inv1
place_inst mgt_clk_hor3_L2_inv1 4008.42 6221.504 R0
set_db inst:mgt_clk_hor3_L2_inv1 .place_status fixed
connect mgt_clk_hor3_L2_inv1/A -net mgt_clk_hor3_L1_inv1_Y
connect mgt_clk_hor3_L2_inv1/Y -net mgt_clk_hor3_L2_inv1_Y

# mgt_clk_hor3_mirror_L2_inv1  lower-left (1388.46, 6221.504) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor3_mirror_L2_inv1
place_inst mgt_clk_hor3_mirror_L2_inv1 1388.46 6221.504 MY
set_db inst:mgt_clk_hor3_mirror_L2_inv1 .place_status fixed
connect mgt_clk_hor3_mirror_L2_inv1/A -net mgt_clk_hor3_mirror_L1_inv1_Y
connect mgt_clk_hor3_mirror_L2_inv1/Y -net mgt_clk_hor3_mirror_L2_inv1_Y

# ============================================================
# Step 30: Place and connect spine mgt_clk_hor3 level L3
# ============================================================

# mgt_clk_hor3_L3_inv1  lower-left (4658.46, 6224.552) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor3_L3_inv1
place_inst mgt_clk_hor3_L3_inv1 4658.46 6224.552 R0
set_db inst:mgt_clk_hor3_L3_inv1 .place_status fixed
connect mgt_clk_hor3_L3_inv1/A -net mgt_clk_hor3_L2_inv1_Y
connect mgt_clk_hor3_L3_inv1/Y -net mgt_clk_hor3_L3_inv1_Y

# mgt_clk_hor3_L3_inv2  lower-left (3358.44, 6224.552) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor3_L3_inv2
place_inst mgt_clk_hor3_L3_inv2 3358.44 6224.552 R0
set_db inst:mgt_clk_hor3_L3_inv2 .place_status fixed
connect mgt_clk_hor3_L3_inv2/A -net mgt_clk_hor3_L2_inv1_Y
connect mgt_clk_hor3_L3_inv2/Y -net mgt_clk_hor3_L3_inv2_Y

# mgt_clk_hor3_mirror_L3_inv1  lower-left (738.42, 6224.552) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor3_mirror_L3_inv1
place_inst mgt_clk_hor3_mirror_L3_inv1 738.42 6224.552 MY
set_db inst:mgt_clk_hor3_mirror_L3_inv1 .place_status fixed
connect mgt_clk_hor3_mirror_L3_inv1/A -net mgt_clk_hor3_mirror_L2_inv1_Y
connect mgt_clk_hor3_mirror_L3_inv1/Y -net mgt_clk_hor3_mirror_L3_inv1_Y

# mgt_clk_hor3_mirror_L3_inv2  lower-left (2038.44, 6224.552) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor3_mirror_L3_inv2
place_inst mgt_clk_hor3_mirror_L3_inv2 2038.44 6224.552 MY
set_db inst:mgt_clk_hor3_mirror_L3_inv2 .place_status fixed
connect mgt_clk_hor3_mirror_L3_inv2/A -net mgt_clk_hor3_mirror_L2_inv1_Y
connect mgt_clk_hor3_mirror_L3_inv2/Y -net mgt_clk_hor3_mirror_L3_inv2_Y

# ============================================================
# Step 31: Place and connect spine mgt_clk_hor4 level L1
# ============================================================

# mgt_clk_hor4_L1_inv1  lower-left (2708.46, 3442.744) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor4_L1_inv1
place_inst mgt_clk_hor4_L1_inv1 2708.46 3442.744 R0
set_db inst:mgt_clk_hor4_L1_inv1 .place_status fixed
connect mgt_clk_hor4_L1_inv1/A -net mgt_clk_hor4_mgt_clk_fwd_spine_connect_mid_buffer_2_Y
connect mgt_clk_hor4_L1_inv1/Y -net mgt_clk_hor4_L1_inv1_Y

# mgt_clk_hor4_mirror_L1_inv1  lower-left (2688.42, 3442.744) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor4_mirror_L1_inv1
place_inst mgt_clk_hor4_mirror_L1_inv1 2688.42 3442.744 MY
set_db inst:mgt_clk_hor4_mirror_L1_inv1 .place_status fixed
connect mgt_clk_hor4_mirror_L1_inv1/A -net mgt_clk_hor4_mgt_clk_fwd_spine_connect_mid_buffer_2_Y
connect mgt_clk_hor4_mirror_L1_inv1/Y -net mgt_clk_hor4_mirror_L1_inv1_Y

# ============================================================
# Step 32: Place and connect spine mgt_clk_hor4 level L2
# ============================================================

# mgt_clk_hor4_L2_inv1  lower-left (4008.42, 3445.284) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor4_L2_inv1
place_inst mgt_clk_hor4_L2_inv1 4008.42 3445.284 R0
set_db inst:mgt_clk_hor4_L2_inv1 .place_status fixed
connect mgt_clk_hor4_L2_inv1/A -net mgt_clk_hor4_L1_inv1_Y
connect mgt_clk_hor4_L2_inv1/Y -net mgt_clk_hor4_L2_inv1_Y

# mgt_clk_hor4_mirror_L2_inv1  lower-left (1388.46, 3445.284) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor4_mirror_L2_inv1
place_inst mgt_clk_hor4_mirror_L2_inv1 1388.46 3445.284 MY
set_db inst:mgt_clk_hor4_mirror_L2_inv1 .place_status fixed
connect mgt_clk_hor4_mirror_L2_inv1/A -net mgt_clk_hor4_mirror_L1_inv1_Y
connect mgt_clk_hor4_mirror_L2_inv1/Y -net mgt_clk_hor4_mirror_L2_inv1_Y

# ============================================================
# Step 33: Place and connect spine mgt_clk_hor4 level L3
# ============================================================

# mgt_clk_hor4_L3_inv1  lower-left (4658.46, 3448.332) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor4_L3_inv1
place_inst mgt_clk_hor4_L3_inv1 4658.46 3448.332 R0
set_db inst:mgt_clk_hor4_L3_inv1 .place_status fixed
connect mgt_clk_hor4_L3_inv1/A -net mgt_clk_hor4_L2_inv1_Y
connect mgt_clk_hor4_L3_inv1/Y -net mgt_clk_hor4_L3_inv1_Y

# mgt_clk_hor4_L3_inv2  lower-left (3358.44, 3448.332) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor4_L3_inv2
place_inst mgt_clk_hor4_L3_inv2 3358.44 3448.332 R0
set_db inst:mgt_clk_hor4_L3_inv2 .place_status fixed
connect mgt_clk_hor4_L3_inv2/A -net mgt_clk_hor4_L2_inv1_Y
connect mgt_clk_hor4_L3_inv2/Y -net mgt_clk_hor4_L3_inv2_Y

# mgt_clk_hor4_mirror_L3_inv1  lower-left (738.42, 3448.332) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor4_mirror_L3_inv1
place_inst mgt_clk_hor4_mirror_L3_inv1 738.42 3448.332 MY
set_db inst:mgt_clk_hor4_mirror_L3_inv1 .place_status fixed
connect mgt_clk_hor4_mirror_L3_inv1/A -net mgt_clk_hor4_mirror_L2_inv1_Y
connect mgt_clk_hor4_mirror_L3_inv1/Y -net mgt_clk_hor4_mirror_L3_inv1_Y

# mgt_clk_hor4_mirror_L3_inv2  lower-left (2038.44, 3448.332) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor4_mirror_L3_inv2
place_inst mgt_clk_hor4_mirror_L3_inv2 2038.44 3448.332 MY
set_db inst:mgt_clk_hor4_mirror_L3_inv2 .place_status fixed
connect mgt_clk_hor4_mirror_L3_inv2/A -net mgt_clk_hor4_mirror_L2_inv1_Y
connect mgt_clk_hor4_mirror_L3_inv2/Y -net mgt_clk_hor4_mirror_L3_inv2_Y

# ============================================================
# Step 34: Place and connect spine mgt_clk_hor5 level L1
# ============================================================

# mgt_clk_hor5_L1_inv1  lower-left (2708.46, 896.648) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor5_L1_inv1
place_inst mgt_clk_hor5_L1_inv1 2708.46 896.648 R0
set_db inst:mgt_clk_hor5_L1_inv1 .place_status fixed
connect mgt_clk_hor5_L1_inv1/A -net mgt_clk_hor5_mgt_clk_fwd_spine_connect_mid_buffer_2_Y
connect mgt_clk_hor5_L1_inv1/Y -net mgt_clk_hor5_L1_inv1_Y

# mgt_clk_hor5_mirror_L1_inv1  lower-left (2688.42, 896.648) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor5_mirror_L1_inv1
place_inst mgt_clk_hor5_mirror_L1_inv1 2688.42 896.648 MY
set_db inst:mgt_clk_hor5_mirror_L1_inv1 .place_status fixed
connect mgt_clk_hor5_mirror_L1_inv1/A -net mgt_clk_hor5_mgt_clk_fwd_spine_connect_mid_buffer_2_Y
connect mgt_clk_hor5_mirror_L1_inv1/Y -net mgt_clk_hor5_mirror_L1_inv1_Y

# ============================================================
# Step 35: Place and connect spine mgt_clk_hor5 level L2
# ============================================================

# mgt_clk_hor5_L2_inv1  lower-left (4008.42, 899.188) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor5_L2_inv1
place_inst mgt_clk_hor5_L2_inv1 4008.42 899.188 R0
set_db inst:mgt_clk_hor5_L2_inv1 .place_status fixed
connect mgt_clk_hor5_L2_inv1/A -net mgt_clk_hor5_L1_inv1_Y
connect mgt_clk_hor5_L2_inv1/Y -net mgt_clk_hor5_L2_inv1_Y

# mgt_clk_hor5_mirror_L2_inv1  lower-left (1388.46, 899.188) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor5_mirror_L2_inv1
place_inst mgt_clk_hor5_mirror_L2_inv1 1388.46 899.188 MY
set_db inst:mgt_clk_hor5_mirror_L2_inv1 .place_status fixed
connect mgt_clk_hor5_mirror_L2_inv1/A -net mgt_clk_hor5_mirror_L1_inv1_Y
connect mgt_clk_hor5_mirror_L2_inv1/Y -net mgt_clk_hor5_mirror_L2_inv1_Y

# ============================================================
# Step 36: Place and connect spine mgt_clk_hor5 level L3
# ============================================================

# mgt_clk_hor5_L3_inv1  lower-left (4658.46, 902.236) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor5_L3_inv1
place_inst mgt_clk_hor5_L3_inv1 4658.46 902.236 R0
set_db inst:mgt_clk_hor5_L3_inv1 .place_status fixed
connect mgt_clk_hor5_L3_inv1/A -net mgt_clk_hor5_L2_inv1_Y
connect mgt_clk_hor5_L3_inv1/Y -net mgt_clk_hor5_L3_inv1_Y

# mgt_clk_hor5_L3_inv2  lower-left (3358.44, 902.236) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor5_L3_inv2
place_inst mgt_clk_hor5_L3_inv2 3358.44 902.236 R0
set_db inst:mgt_clk_hor5_L3_inv2 .place_status fixed
connect mgt_clk_hor5_L3_inv2/A -net mgt_clk_hor5_L2_inv1_Y
connect mgt_clk_hor5_L3_inv2/Y -net mgt_clk_hor5_L3_inv2_Y

# mgt_clk_hor5_mirror_L3_inv1  lower-left (738.42, 902.236) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor5_mirror_L3_inv1
place_inst mgt_clk_hor5_mirror_L3_inv1 738.42 902.236 MY
set_db inst:mgt_clk_hor5_mirror_L3_inv1 .place_status fixed
connect mgt_clk_hor5_mirror_L3_inv1/A -net mgt_clk_hor5_mirror_L2_inv1_Y
connect mgt_clk_hor5_mirror_L3_inv1/Y -net mgt_clk_hor5_mirror_L3_inv1_Y

# mgt_clk_hor5_mirror_L3_inv2  lower-left (2038.44, 902.236) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor5_mirror_L3_inv2
place_inst mgt_clk_hor5_mirror_L3_inv2 2038.44 902.236 MY
set_db inst:mgt_clk_hor5_mirror_L3_inv2 .place_status fixed
connect mgt_clk_hor5_mirror_L3_inv2/A -net mgt_clk_hor5_mirror_L2_inv1_Y
connect mgt_clk_hor5_mirror_L3_inv2/Y -net mgt_clk_hor5_mirror_L3_inv2_Y

# ============================================================
# Step 37: Place and connect spine soc_clk_hor1 level L1
# ============================================================

# soc_clk_hor1_L1_inv1  lower-left (2738.46, 10055.888) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor1_L1_inv1
place_inst soc_clk_hor1_L1_inv1 2738.46 10055.888 R0
set_db inst:soc_clk_hor1_L1_inv1 .place_status fixed
connect soc_clk_hor1_L1_inv1/A -net soc_clk_hor1_fwd_mid_buffer_2_Y
connect soc_clk_hor1_L1_inv1/Y -net soc_clk_hor1_L1_inv1_Y

# soc_clk_hor1_mirror_L1_inv1  lower-left (2718.42, 10055.888) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor1_mirror_L1_inv1
place_inst soc_clk_hor1_mirror_L1_inv1 2718.42 10055.888 MY
set_db inst:soc_clk_hor1_mirror_L1_inv1 .place_status fixed
connect soc_clk_hor1_mirror_L1_inv1/A -net soc_clk_hor1_fwd_mid_buffer_2_Y
connect soc_clk_hor1_mirror_L1_inv1/Y -net soc_clk_hor1_mirror_L1_inv1_Y

# ============================================================
# Step 38: Place and connect spine soc_clk_hor1 level L2
# ============================================================

# soc_clk_hor1_L2_inv1  lower-left (4038.42, 10053.348) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor1_L2_inv1
place_inst soc_clk_hor1_L2_inv1 4038.42 10053.348 R0
set_db inst:soc_clk_hor1_L2_inv1 .place_status fixed
connect soc_clk_hor1_L2_inv1/A -net soc_clk_hor1_L1_inv1_Y
connect soc_clk_hor1_L2_inv1/Y -net soc_clk_hor1_L2_inv1_Y

# soc_clk_hor1_mirror_L2_inv1  lower-left (1418.46, 10053.348) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor1_mirror_L2_inv1
place_inst soc_clk_hor1_mirror_L2_inv1 1418.46 10053.348 MY
set_db inst:soc_clk_hor1_mirror_L2_inv1 .place_status fixed
connect soc_clk_hor1_mirror_L2_inv1/A -net soc_clk_hor1_mirror_L1_inv1_Y
connect soc_clk_hor1_mirror_L2_inv1/Y -net soc_clk_hor1_mirror_L2_inv1_Y

# ============================================================
# Step 39: Place and connect spine soc_clk_hor1 level L3
# ============================================================

# soc_clk_hor1_L3_inv1  lower-left (4688.46, 10050.3) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor1_L3_inv1
place_inst soc_clk_hor1_L3_inv1 4688.46 10050.3 R0
set_db inst:soc_clk_hor1_L3_inv1 .place_status fixed
connect soc_clk_hor1_L3_inv1/A -net soc_clk_hor1_L2_inv1_Y
connect soc_clk_hor1_L3_inv1/Y -net soc_clk_hor1_L3_inv1_Y

# soc_clk_hor1_L3_inv2  lower-left (3388.44, 10050.3) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor1_L3_inv2
place_inst soc_clk_hor1_L3_inv2 3388.44 10050.3 R0
set_db inst:soc_clk_hor1_L3_inv2 .place_status fixed
connect soc_clk_hor1_L3_inv2/A -net soc_clk_hor1_L2_inv1_Y
connect soc_clk_hor1_L3_inv2/Y -net soc_clk_hor1_L3_inv2_Y

# soc_clk_hor1_mirror_L3_inv1  lower-left (768.42, 10050.3) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor1_mirror_L3_inv1
place_inst soc_clk_hor1_mirror_L3_inv1 768.42 10050.3 MY
set_db inst:soc_clk_hor1_mirror_L3_inv1 .place_status fixed
connect soc_clk_hor1_mirror_L3_inv1/A -net soc_clk_hor1_mirror_L2_inv1_Y
connect soc_clk_hor1_mirror_L3_inv1/Y -net soc_clk_hor1_mirror_L3_inv1_Y

# soc_clk_hor1_mirror_L3_inv2  lower-left (2068.44, 10050.3) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor1_mirror_L3_inv2
place_inst soc_clk_hor1_mirror_L3_inv2 2068.44 10050.3 MY
set_db inst:soc_clk_hor1_mirror_L3_inv2 .place_status fixed
connect soc_clk_hor1_mirror_L3_inv2/A -net soc_clk_hor1_mirror_L2_inv1_Y
connect soc_clk_hor1_mirror_L3_inv2/Y -net soc_clk_hor1_mirror_L3_inv2_Y

# ============================================================
# Step 40: Place and connect spine soc_clk_hor2 level L1
# ============================================================

# soc_clk_hor2_L1_inv1  lower-left (2738.46, 8742.708) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor2_L1_inv1
place_inst soc_clk_hor2_L1_inv1 2738.46 8742.708 R0
set_db inst:soc_clk_hor2_L1_inv1 .place_status fixed
connect soc_clk_hor2_L1_inv1/A -net soc_clk_hor2_fwd_mid_buffer_2_Y
connect soc_clk_hor2_L1_inv1/Y -net soc_clk_hor2_L1_inv1_Y

# soc_clk_hor2_mirror_L1_inv1  lower-left (2718.42, 8742.708) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor2_mirror_L1_inv1
place_inst soc_clk_hor2_mirror_L1_inv1 2718.42 8742.708 MY
set_db inst:soc_clk_hor2_mirror_L1_inv1 .place_status fixed
connect soc_clk_hor2_mirror_L1_inv1/A -net soc_clk_hor2_fwd_mid_buffer_2_Y
connect soc_clk_hor2_mirror_L1_inv1/Y -net soc_clk_hor2_mirror_L1_inv1_Y

# ============================================================
# Step 41: Place and connect spine soc_clk_hor2 level L2
# ============================================================

# soc_clk_hor2_L2_inv1  lower-left (4038.42, 8740.168) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor2_L2_inv1
place_inst soc_clk_hor2_L2_inv1 4038.42 8740.168 R0
set_db inst:soc_clk_hor2_L2_inv1 .place_status fixed
connect soc_clk_hor2_L2_inv1/A -net soc_clk_hor2_L1_inv1_Y
connect soc_clk_hor2_L2_inv1/Y -net soc_clk_hor2_L2_inv1_Y

# soc_clk_hor2_mirror_L2_inv1  lower-left (1418.46, 8740.168) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor2_mirror_L2_inv1
place_inst soc_clk_hor2_mirror_L2_inv1 1418.46 8740.168 MY
set_db inst:soc_clk_hor2_mirror_L2_inv1 .place_status fixed
connect soc_clk_hor2_mirror_L2_inv1/A -net soc_clk_hor2_mirror_L1_inv1_Y
connect soc_clk_hor2_mirror_L2_inv1/Y -net soc_clk_hor2_mirror_L2_inv1_Y

# ============================================================
# Step 42: Place and connect spine soc_clk_hor2 level L3
# ============================================================

# soc_clk_hor2_L3_inv1  lower-left (4688.46, 8737.12) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor2_L3_inv1
place_inst soc_clk_hor2_L3_inv1 4688.46 8737.12 R0
set_db inst:soc_clk_hor2_L3_inv1 .place_status fixed
connect soc_clk_hor2_L3_inv1/A -net soc_clk_hor2_L2_inv1_Y
connect soc_clk_hor2_L3_inv1/Y -net soc_clk_hor2_L3_inv1_Y

# soc_clk_hor2_L3_inv2  lower-left (3388.44, 8737.12) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor2_L3_inv2
place_inst soc_clk_hor2_L3_inv2 3388.44 8737.12 R0
set_db inst:soc_clk_hor2_L3_inv2 .place_status fixed
connect soc_clk_hor2_L3_inv2/A -net soc_clk_hor2_L2_inv1_Y
connect soc_clk_hor2_L3_inv2/Y -net soc_clk_hor2_L3_inv2_Y

# soc_clk_hor2_mirror_L3_inv1  lower-left (768.42, 8737.12) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor2_mirror_L3_inv1
place_inst soc_clk_hor2_mirror_L3_inv1 768.42 8737.12 MY
set_db inst:soc_clk_hor2_mirror_L3_inv1 .place_status fixed
connect soc_clk_hor2_mirror_L3_inv1/A -net soc_clk_hor2_mirror_L2_inv1_Y
connect soc_clk_hor2_mirror_L3_inv1/Y -net soc_clk_hor2_mirror_L3_inv1_Y

# soc_clk_hor2_mirror_L3_inv2  lower-left (2068.44, 8737.12) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor2_mirror_L3_inv2
place_inst soc_clk_hor2_mirror_L3_inv2 2068.44 8737.12 MY
set_db inst:soc_clk_hor2_mirror_L3_inv2 .place_status fixed
connect soc_clk_hor2_mirror_L3_inv2/A -net soc_clk_hor2_mirror_L2_inv1_Y
connect soc_clk_hor2_mirror_L3_inv2/Y -net soc_clk_hor2_mirror_L3_inv2_Y

# ============================================================
# Step 43: Place and connect spine soc_clk_hor3 level L1
# ============================================================

# soc_clk_hor3_L1_inv1  lower-left (2738.46, 6196.612) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor3_L1_inv1
place_inst soc_clk_hor3_L1_inv1 2738.46 6196.612 R0
set_db inst:soc_clk_hor3_L1_inv1 .place_status fixed
connect soc_clk_hor3_L1_inv1/A -net soc_clk_hor3_fwd_mid_buffer_2_Y
connect soc_clk_hor3_L1_inv1/Y -net soc_clk_hor3_L1_inv1_Y

# soc_clk_hor3_mirror_L1_inv1  lower-left (2718.42, 6196.612) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor3_mirror_L1_inv1
place_inst soc_clk_hor3_mirror_L1_inv1 2718.42 6196.612 MY
set_db inst:soc_clk_hor3_mirror_L1_inv1 .place_status fixed
connect soc_clk_hor3_mirror_L1_inv1/A -net soc_clk_hor3_fwd_mid_buffer_2_Y
connect soc_clk_hor3_mirror_L1_inv1/Y -net soc_clk_hor3_mirror_L1_inv1_Y

# ============================================================
# Step 44: Place and connect spine soc_clk_hor3 level L2
# ============================================================

# soc_clk_hor3_L2_inv1  lower-left (4038.42, 6194.072) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor3_L2_inv1
place_inst soc_clk_hor3_L2_inv1 4038.42 6194.072 R0
set_db inst:soc_clk_hor3_L2_inv1 .place_status fixed
connect soc_clk_hor3_L2_inv1/A -net soc_clk_hor3_L1_inv1_Y
connect soc_clk_hor3_L2_inv1/Y -net soc_clk_hor3_L2_inv1_Y

# soc_clk_hor3_mirror_L2_inv1  lower-left (1418.46, 6194.072) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor3_mirror_L2_inv1
place_inst soc_clk_hor3_mirror_L2_inv1 1418.46 6194.072 MY
set_db inst:soc_clk_hor3_mirror_L2_inv1 .place_status fixed
connect soc_clk_hor3_mirror_L2_inv1/A -net soc_clk_hor3_mirror_L1_inv1_Y
connect soc_clk_hor3_mirror_L2_inv1/Y -net soc_clk_hor3_mirror_L2_inv1_Y

# ============================================================
# Step 45: Place and connect spine soc_clk_hor3 level L3
# ============================================================

# soc_clk_hor3_L3_inv1  lower-left (4688.46, 6191.024) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor3_L3_inv1
place_inst soc_clk_hor3_L3_inv1 4688.46 6191.024 R0
set_db inst:soc_clk_hor3_L3_inv1 .place_status fixed
connect soc_clk_hor3_L3_inv1/A -net soc_clk_hor3_L2_inv1_Y
connect soc_clk_hor3_L3_inv1/Y -net soc_clk_hor3_L3_inv1_Y

# soc_clk_hor3_L3_inv2  lower-left (3388.44, 6191.024) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor3_L3_inv2
place_inst soc_clk_hor3_L3_inv2 3388.44 6191.024 R0
set_db inst:soc_clk_hor3_L3_inv2 .place_status fixed
connect soc_clk_hor3_L3_inv2/A -net soc_clk_hor3_L2_inv1_Y
connect soc_clk_hor3_L3_inv2/Y -net soc_clk_hor3_L3_inv2_Y

# soc_clk_hor3_mirror_L3_inv1  lower-left (768.42, 6191.024) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor3_mirror_L3_inv1
place_inst soc_clk_hor3_mirror_L3_inv1 768.42 6191.024 MY
set_db inst:soc_clk_hor3_mirror_L3_inv1 .place_status fixed
connect soc_clk_hor3_mirror_L3_inv1/A -net soc_clk_hor3_mirror_L2_inv1_Y
connect soc_clk_hor3_mirror_L3_inv1/Y -net soc_clk_hor3_mirror_L3_inv1_Y

# soc_clk_hor3_mirror_L3_inv2  lower-left (2068.44, 6191.024) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor3_mirror_L3_inv2
place_inst soc_clk_hor3_mirror_L3_inv2 2068.44 6191.024 MY
set_db inst:soc_clk_hor3_mirror_L3_inv2 .place_status fixed
connect soc_clk_hor3_mirror_L3_inv2/A -net soc_clk_hor3_mirror_L2_inv1_Y
connect soc_clk_hor3_mirror_L3_inv2/Y -net soc_clk_hor3_mirror_L3_inv2_Y

# ============================================================
# Step 46: Place and connect spine soc_clk_hor4 level L1
# ============================================================

# soc_clk_hor4_L1_inv1  lower-left (2738.46, 3420.392) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor4_L1_inv1
place_inst soc_clk_hor4_L1_inv1 2738.46 3420.392 R0
set_db inst:soc_clk_hor4_L1_inv1 .place_status fixed
connect soc_clk_hor4_L1_inv1/A -net soc_clk_hor4_fwd_mid_buffer_2_Y
connect soc_clk_hor4_L1_inv1/Y -net soc_clk_hor4_L1_inv1_Y

# soc_clk_hor4_mirror_L1_inv1  lower-left (2718.42, 3420.392) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor4_mirror_L1_inv1
place_inst soc_clk_hor4_mirror_L1_inv1 2718.42 3420.392 MY
set_db inst:soc_clk_hor4_mirror_L1_inv1 .place_status fixed
connect soc_clk_hor4_mirror_L1_inv1/A -net soc_clk_hor4_fwd_mid_buffer_2_Y
connect soc_clk_hor4_mirror_L1_inv1/Y -net soc_clk_hor4_mirror_L1_inv1_Y

# ============================================================
# Step 47: Place and connect spine soc_clk_hor4 level L2
# ============================================================

# soc_clk_hor4_L2_inv1  lower-left (4038.42, 3417.852) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor4_L2_inv1
place_inst soc_clk_hor4_L2_inv1 4038.42 3417.852 R0
set_db inst:soc_clk_hor4_L2_inv1 .place_status fixed
connect soc_clk_hor4_L2_inv1/A -net soc_clk_hor4_L1_inv1_Y
connect soc_clk_hor4_L2_inv1/Y -net soc_clk_hor4_L2_inv1_Y

# soc_clk_hor4_mirror_L2_inv1  lower-left (1418.46, 3417.852) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor4_mirror_L2_inv1
place_inst soc_clk_hor4_mirror_L2_inv1 1418.46 3417.852 MY
set_db inst:soc_clk_hor4_mirror_L2_inv1 .place_status fixed
connect soc_clk_hor4_mirror_L2_inv1/A -net soc_clk_hor4_mirror_L1_inv1_Y
connect soc_clk_hor4_mirror_L2_inv1/Y -net soc_clk_hor4_mirror_L2_inv1_Y

# ============================================================
# Step 48: Place and connect spine soc_clk_hor4 level L3
# ============================================================

# soc_clk_hor4_L3_inv1  lower-left (4688.46, 3414.804) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor4_L3_inv1
place_inst soc_clk_hor4_L3_inv1 4688.46 3414.804 R0
set_db inst:soc_clk_hor4_L3_inv1 .place_status fixed
connect soc_clk_hor4_L3_inv1/A -net soc_clk_hor4_L2_inv1_Y
connect soc_clk_hor4_L3_inv1/Y -net soc_clk_hor4_L3_inv1_Y

# soc_clk_hor4_L3_inv2  lower-left (3388.44, 3414.804) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor4_L3_inv2
place_inst soc_clk_hor4_L3_inv2 3388.44 3414.804 R0
set_db inst:soc_clk_hor4_L3_inv2 .place_status fixed
connect soc_clk_hor4_L3_inv2/A -net soc_clk_hor4_L2_inv1_Y
connect soc_clk_hor4_L3_inv2/Y -net soc_clk_hor4_L3_inv2_Y

# soc_clk_hor4_mirror_L3_inv1  lower-left (768.42, 3414.804) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor4_mirror_L3_inv1
place_inst soc_clk_hor4_mirror_L3_inv1 768.42 3414.804 MY
set_db inst:soc_clk_hor4_mirror_L3_inv1 .place_status fixed
connect soc_clk_hor4_mirror_L3_inv1/A -net soc_clk_hor4_mirror_L2_inv1_Y
connect soc_clk_hor4_mirror_L3_inv1/Y -net soc_clk_hor4_mirror_L3_inv1_Y

# soc_clk_hor4_mirror_L3_inv2  lower-left (2068.44, 3414.804) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor4_mirror_L3_inv2
place_inst soc_clk_hor4_mirror_L3_inv2 2068.44 3414.804 MY
set_db inst:soc_clk_hor4_mirror_L3_inv2 .place_status fixed
connect soc_clk_hor4_mirror_L3_inv2/A -net soc_clk_hor4_mirror_L2_inv1_Y
connect soc_clk_hor4_mirror_L3_inv2/Y -net soc_clk_hor4_mirror_L3_inv2_Y

# ============================================================
# Step 49: Place and connect spine soc_clk_hor5 level L1
# ============================================================

# soc_clk_hor5_L1_inv1  lower-left (2738.46, 874.296) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor5_L1_inv1
place_inst soc_clk_hor5_L1_inv1 2738.46 874.296 R0
set_db inst:soc_clk_hor5_L1_inv1 .place_status fixed
connect soc_clk_hor5_L1_inv1/A -net soc_clk_fwd_mid_buffer_2_Y
connect soc_clk_hor5_L1_inv1/Y -net soc_clk_hor5_L1_inv1_Y

# soc_clk_hor5_mirror_L1_inv1  lower-left (2718.42, 874.296) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor5_mirror_L1_inv1
place_inst soc_clk_hor5_mirror_L1_inv1 2718.42 874.296 MY
set_db inst:soc_clk_hor5_mirror_L1_inv1 .place_status fixed
connect soc_clk_hor5_mirror_L1_inv1/A -net soc_clk_fwd_mid_buffer_2_Y
connect soc_clk_hor5_mirror_L1_inv1/Y -net soc_clk_hor5_mirror_L1_inv1_Y

# ============================================================
# Step 50: Place and connect spine soc_clk_hor5 level L2
# ============================================================

# soc_clk_hor5_L2_inv1  lower-left (4038.42, 871.756) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor5_L2_inv1
place_inst soc_clk_hor5_L2_inv1 4038.42 871.756 R0
set_db inst:soc_clk_hor5_L2_inv1 .place_status fixed
connect soc_clk_hor5_L2_inv1/A -net soc_clk_hor5_L1_inv1_Y
connect soc_clk_hor5_L2_inv1/Y -net soc_clk_hor5_L2_inv1_Y

# soc_clk_hor5_mirror_L2_inv1  lower-left (1418.46, 871.756) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor5_mirror_L2_inv1
place_inst soc_clk_hor5_mirror_L2_inv1 1418.46 871.756 MY
set_db inst:soc_clk_hor5_mirror_L2_inv1 .place_status fixed
connect soc_clk_hor5_mirror_L2_inv1/A -net soc_clk_hor5_mirror_L1_inv1_Y
connect soc_clk_hor5_mirror_L2_inv1/Y -net soc_clk_hor5_mirror_L2_inv1_Y

# ============================================================
# Step 51: Place and connect spine soc_clk_hor5 level L3
# ============================================================

# soc_clk_hor5_L3_inv1  lower-left (4688.46, 868.708) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor5_L3_inv1
place_inst soc_clk_hor5_L3_inv1 4688.46 868.708 R0
set_db inst:soc_clk_hor5_L3_inv1 .place_status fixed
connect soc_clk_hor5_L3_inv1/A -net soc_clk_hor5_L2_inv1_Y
connect soc_clk_hor5_L3_inv1/Y -net soc_clk_hor5_L3_inv1_Y

# soc_clk_hor5_L3_inv2  lower-left (3388.44, 868.708) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor5_L3_inv2
place_inst soc_clk_hor5_L3_inv2 3388.44 868.708 R0
set_db inst:soc_clk_hor5_L3_inv2 .place_status fixed
connect soc_clk_hor5_L3_inv2/A -net soc_clk_hor5_L2_inv1_Y
connect soc_clk_hor5_L3_inv2/Y -net soc_clk_hor5_L3_inv2_Y

# soc_clk_hor5_mirror_L3_inv1  lower-left (768.42, 868.708) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor5_mirror_L3_inv1
place_inst soc_clk_hor5_mirror_L3_inv1 768.42 868.708 MY
set_db inst:soc_clk_hor5_mirror_L3_inv1 .place_status fixed
connect soc_clk_hor5_mirror_L3_inv1/A -net soc_clk_hor5_mirror_L2_inv1_Y
connect soc_clk_hor5_mirror_L3_inv1/Y -net soc_clk_hor5_mirror_L3_inv1_Y

# soc_clk_hor5_mirror_L3_inv2  lower-left (2068.44, 868.708) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor5_mirror_L3_inv2
place_inst soc_clk_hor5_mirror_L3_inv2 2068.44 868.708 MY
set_db inst:soc_clk_hor5_mirror_L3_inv2 .place_status fixed
connect soc_clk_hor5_mirror_L3_inv2/A -net soc_clk_hor5_mirror_L2_inv1_Y
connect soc_clk_hor5_mirror_L3_inv2/Y -net soc_clk_hor5_mirror_L3_inv2_Y

# ============================================================
# Step 52: Other instances (create_inst)
# ============================================================

# mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_1  lower-left (5696.88, 13612.396) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_1
place_inst mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_1 5696.88 13612.396 R0
set_db inst:mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_1 .place_status fixed
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_1/A -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_1_eco_1_Y
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_1/Y -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_1_Y

# mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_2  lower-left (5696.88, 12412.5) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_2
place_inst mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_2 5696.88 12412.5 R0
set_db inst:mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_2 .place_status fixed
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_2/A -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_1_Y
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_2/Y -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_2_Y

# mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_3  lower-left (5696.88, 11212.604) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_3
place_inst mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_3 5696.88 11212.604 R0
set_db inst:mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_3 .place_status fixed
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_3/A -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_2_Y
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_3/Y -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_3_Y

# mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_4  lower-left (5696.88, 10012.708) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_4
place_inst mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_4 5696.88 10012.708 R0
set_db inst:mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_4 .place_status fixed
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_4/A -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_3_Y
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_4/Y -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_4_Y

# mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_5  lower-left (5696.88, 8812.812) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_5
place_inst mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_5 5696.88 8812.812 R0
set_db inst:mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_5 .place_status fixed
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_5/A -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_4_Y
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_5/Y -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_5_Y

# mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_6  lower-left (5696.88, 7612.408) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_6
place_inst mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_6 5696.88 7612.408 R0
set_db inst:mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_6 .place_status fixed
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_6/A -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_5_Y
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_6/Y -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_6_Y

# mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_7  lower-left (5696.88, 6412.512) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_7
place_inst mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_7 5696.88 6412.512 R0
set_db inst:mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_7 .place_status fixed
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_7/A -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_6_Y
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_7/Y -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_7_Y

# mgt_spine_connect_bot_mgt_clk_spine_bot  lower-left (5590.02, 908.84) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_spine_connect_bot_mgt_clk_spine_bot
place_inst mgt_spine_connect_bot_mgt_clk_spine_bot 5590.02 908.84 R0
set_db inst:mgt_spine_connect_bot_mgt_clk_spine_bot .place_status fixed
connect mgt_spine_connect_bot_mgt_clk_spine_bot/A -net mgt_clk_spine_ver_main_mirror_L4_inv1_Y
connect mgt_spine_connect_bot_mgt_clk_spine_bot/Y -net mgt_spine_connect_bot_mgt_clk_spine_bot_Y

# mgt_spine_connect_bot_mid_buffer_1  lower-left (5584.56, 988.342) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_spine_connect_bot_mid_buffer_1
place_inst mgt_spine_connect_bot_mid_buffer_1 5584.56 988.342 MX
set_db inst:mgt_spine_connect_bot_mid_buffer_1 .place_status fixed
connect mgt_spine_connect_bot_mid_buffer_1/A -net mgt_spine_connect_bot_mgt_clk_spine_bot_Y
connect mgt_spine_connect_bot_mid_buffer_1/Y -net mgt_spine_connect_bot_mid_buffer_1_Y

# mgt_spine_connect_bot_mid_buffer_2  lower-left (5584.56, 1987.578) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_spine_connect_bot_mid_buffer_2
place_inst mgt_spine_connect_bot_mid_buffer_2 5584.56 1987.578 MX
set_db inst:mgt_spine_connect_bot_mid_buffer_2 .place_status fixed
connect mgt_spine_connect_bot_mid_buffer_2/A -net mgt_spine_connect_bot_mid_buffer_1_Y
connect mgt_spine_connect_bot_mid_buffer_2/Y -net mgt_spine_connect_bot_mid_buffer_2_Y

# mgt_spine_connect_top_mgt_clk_spine_top  lower-left (5680.98, 10443.238) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_spine_connect_top_mgt_clk_spine_top
place_inst mgt_spine_connect_top_mgt_clk_spine_top 5680.98 10443.238 MX
set_db inst:mgt_spine_connect_top_mgt_clk_spine_top .place_status fixed
connect mgt_spine_connect_top_mgt_clk_spine_top/A -net mgt_clk_spine_ver_main_L4_inv1_Y
connect mgt_spine_connect_top_mgt_clk_spine_top/Y -net mgt_spine_connect_top_mgt_clk_spine_top_Y

# mgt_spine_connect_top_mid_buffer_1  lower-left (5679.6, 11444.506) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_spine_connect_top_mid_buffer_1
place_inst mgt_spine_connect_top_mid_buffer_1 5679.6 11444.506 MX
set_db inst:mgt_spine_connect_top_mid_buffer_1 .place_status fixed
connect mgt_spine_connect_top_mid_buffer_1/A -net mgt_spine_connect_top_mgt_clk_spine_top_Y
connect mgt_spine_connect_top_mid_buffer_1/Y -net mgt_spine_connect_top_mid_buffer_1_Y

# mgt_spine_connect_top_mid_buffer_2  lower-left (5676.72, 12033.786) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_spine_connect_top_mid_buffer_2
place_inst mgt_spine_connect_top_mid_buffer_2 5676.72 12033.786 MX
set_db inst:mgt_spine_connect_top_mid_buffer_2 .place_status fixed
connect mgt_spine_connect_top_mid_buffer_2/A -net mgt_spine_connect_top_mid_buffer_1_Y
connect mgt_spine_connect_top_mid_buffer_2/Y -net mgt_spine_connect_top_mid_buffer_2_Y

# soc_clk_ione_ctm4_clk_out_31_4_clock_buf_1  lower-left (5665.2, 13646.94) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_ione_ctm4_clk_out_31_4_clock_buf_1
place_inst soc_clk_ione_ctm4_clk_out_31_4_clock_buf_1 5665.2 13646.94 R0
set_db inst:soc_clk_ione_ctm4_clk_out_31_4_clock_buf_1 .place_status fixed
connect soc_clk_ione_ctm4_clk_out_31_4_clock_buf_1/A -net soc_clk_ione_ctm4_clk_out_31_4_clock_buf_1_eco_1_Y
connect soc_clk_ione_ctm4_clk_out_31_4_clock_buf_1/Y -net soc_clk_ione_ctm4_clk_out_31_4_clock_buf_1_Y

# soc_clk_ione_ctm4_clk_out_31_4_clock_buf_2  lower-left (5665.2, 12447.044) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_ione_ctm4_clk_out_31_4_clock_buf_2
place_inst soc_clk_ione_ctm4_clk_out_31_4_clock_buf_2 5665.2 12447.044 R0
set_db inst:soc_clk_ione_ctm4_clk_out_31_4_clock_buf_2 .place_status fixed
connect soc_clk_ione_ctm4_clk_out_31_4_clock_buf_2/A -net soc_clk_ione_ctm4_clk_out_31_4_clock_buf_1_Y
connect soc_clk_ione_ctm4_clk_out_31_4_clock_buf_2/Y -net soc_clk_ione_ctm4_clk_out_31_4_clock_buf_2_Y

# soc_clk_ione_ctm4_clk_out_31_4_clock_buf_3  lower-left (5665.2, 11247.148) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_ione_ctm4_clk_out_31_4_clock_buf_3
place_inst soc_clk_ione_ctm4_clk_out_31_4_clock_buf_3 5665.2 11247.148 R0
set_db inst:soc_clk_ione_ctm4_clk_out_31_4_clock_buf_3 .place_status fixed
connect soc_clk_ione_ctm4_clk_out_31_4_clock_buf_3/A -net soc_clk_ione_ctm4_clk_out_31_4_clock_buf_2_Y
connect soc_clk_ione_ctm4_clk_out_31_4_clock_buf_3/Y -net soc_clk_ione_ctm4_clk_out_31_4_clock_buf_3_Y

# soc_clk_ione_ctm4_clk_out_31_4_clock_buf_4  lower-left (5665.2, 10047.252) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_ione_ctm4_clk_out_31_4_clock_buf_4
place_inst soc_clk_ione_ctm4_clk_out_31_4_clock_buf_4 5665.2 10047.252 R0
set_db inst:soc_clk_ione_ctm4_clk_out_31_4_clock_buf_4 .place_status fixed
connect soc_clk_ione_ctm4_clk_out_31_4_clock_buf_4/A -net soc_clk_ione_ctm4_clk_out_31_4_clock_buf_3_Y
connect soc_clk_ione_ctm4_clk_out_31_4_clock_buf_4/Y -net soc_clk_ione_ctm4_clk_out_31_4_clock_buf_4_Y

# soc_clk_ione_ctm4_clk_out_31_4_clock_buf_5  lower-left (5665.2, 8847.356) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_ione_ctm4_clk_out_31_4_clock_buf_5
place_inst soc_clk_ione_ctm4_clk_out_31_4_clock_buf_5 5665.2 8847.356 R0
set_db inst:soc_clk_ione_ctm4_clk_out_31_4_clock_buf_5 .place_status fixed
connect soc_clk_ione_ctm4_clk_out_31_4_clock_buf_5/A -net soc_clk_ione_ctm4_clk_out_31_4_clock_buf_4_Y
connect soc_clk_ione_ctm4_clk_out_31_4_clock_buf_5/Y -net soc_clk_ione_ctm4_clk_out_31_4_clock_buf_5_Y

# soc_clk_ione_ctm4_clk_out_31_4_clock_buf_6  lower-left (5665.2, 7646.952) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_ione_ctm4_clk_out_31_4_clock_buf_6
place_inst soc_clk_ione_ctm4_clk_out_31_4_clock_buf_6 5665.2 7646.952 R0
set_db inst:soc_clk_ione_ctm4_clk_out_31_4_clock_buf_6 .place_status fixed
connect soc_clk_ione_ctm4_clk_out_31_4_clock_buf_6/A -net soc_clk_ione_ctm4_clk_out_31_4_clock_buf_5_Y
connect soc_clk_ione_ctm4_clk_out_31_4_clock_buf_6/Y -net soc_clk_ione_ctm4_clk_out_31_4_clock_buf_6_Y

# soc_clk_ione_ctm4_clk_out_31_4_clock_buf_7  lower-left (5665.2, 6447.056) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_ione_ctm4_clk_out_31_4_clock_buf_7
place_inst soc_clk_ione_ctm4_clk_out_31_4_clock_buf_7 5665.2 6447.056 R0
set_db inst:soc_clk_ione_ctm4_clk_out_31_4_clock_buf_7 .place_status fixed
connect soc_clk_ione_ctm4_clk_out_31_4_clock_buf_7/A -net soc_clk_ione_ctm4_clk_out_31_4_clock_buf_6_Y
connect soc_clk_ione_ctm4_clk_out_31_4_clock_buf_7/Y -net soc_clk_ione_ctm4_clk_out_31_4_clock_buf_7_Y

# spine_connect_bot_soc_clk_bot  lower-left (5551.08, 2150.392) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name spine_connect_bot_soc_clk_bot
place_inst spine_connect_bot_soc_clk_bot 5551.08 2150.392 R0
set_db inst:spine_connect_bot_soc_clk_bot .place_status fixed
connect spine_connect_bot_soc_clk_bot/A -net soc_clk_spine_ver_main_mirror_L4_inv1_Y
connect spine_connect_bot_soc_clk_bot/Y -net spine_connect_bot_soc_clk_bot_Y

# spine_connect_bot_soc_clk_bot_mid_buffer1  lower-left (5552.46, 2435.634) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name spine_connect_bot_soc_clk_bot_mid_buffer1
place_inst spine_connect_bot_soc_clk_bot_mid_buffer1 5552.46 2435.634 MX
set_db inst:spine_connect_bot_soc_clk_bot_mid_buffer1 .place_status fixed
connect spine_connect_bot_soc_clk_bot_mid_buffer1/A -net spine_connect_bot_soc_clk_bot_Y
connect spine_connect_bot_soc_clk_bot_mid_buffer1/Y -net spine_connect_bot_soc_clk_bot_mid_buffer1_Y

# spine_connect_bot_soc_clk_bot_mid_buffer2  lower-left (5552.46, 2728.242) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name spine_connect_bot_soc_clk_bot_mid_buffer2
place_inst spine_connect_bot_soc_clk_bot_mid_buffer2 5552.46 2728.242 MX
set_db inst:spine_connect_bot_soc_clk_bot_mid_buffer2 .place_status fixed
connect spine_connect_bot_soc_clk_bot_mid_buffer2/A -net spine_connect_bot_soc_clk_bot_mid_buffer1_Y
connect spine_connect_bot_soc_clk_bot_mid_buffer2/Y -net spine_connect_bot_soc_clk_bot_mid_buffer2_Y

# spine_connect_top_soc_clk_top  lower-left (5648.22, 10475.75) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name spine_connect_top_soc_clk_top
place_inst spine_connect_top_soc_clk_top 5648.22 10475.75 MX
set_db inst:spine_connect_top_soc_clk_top .place_status fixed
connect spine_connect_top_soc_clk_top/A -net soc_clk_spine_ver_main_L4_inv1_Y
connect spine_connect_top_soc_clk_top/Y -net spine_connect_top_soc_clk_top_Y

# mid_buffer_1  lower-left (5647.92, 11477.526) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mid_buffer_1
place_inst mid_buffer_1 5647.92 11477.526 MX
set_db inst:mid_buffer_1 .place_status fixed
connect mid_buffer_1/A -net spine_connect_top_soc_clk_top_Y
connect mid_buffer_1/Y -net mid_buffer_1_Y

# mid_buffer_2  lower-left (5645.04, 12069.346) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mid_buffer_2
place_inst mid_buffer_2 5645.04 12069.346 MX
set_db inst:mid_buffer_2 .place_status fixed
connect mid_buffer_2/A -net mid_buffer_1_Y
connect mid_buffer_2/Y -net mid_buffer_2_Y

# mgt_clk_fwd_spine_connect_mid_buffer_2  lower-left (3649.74, 10078.24) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_fwd_spine_connect_mid_buffer_2
place_inst mgt_clk_fwd_spine_connect_mid_buffer_2 3649.74 10078.24 R0
set_db inst:mgt_clk_fwd_spine_connect_mid_buffer_2 .place_status fixed
connect mgt_clk_fwd_spine_connect_mid_buffer_2/A -net mgt_clk_fwd_spine_connect_mid_buffer_1_Y
connect mgt_clk_fwd_spine_connect_mid_buffer_2/Y -net mgt_clk_fwd_spine_connect_mid_buffer_2_Y

# mgt_clk_fwd_spine_connect_mid_buffer_1  lower-left (4614.9, 10078.24) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_fwd_spine_connect_mid_buffer_1
place_inst mgt_clk_fwd_spine_connect_mid_buffer_1 4614.9 10078.24 R0
set_db inst:mgt_clk_fwd_spine_connect_mid_buffer_1 .place_status fixed
connect mgt_clk_fwd_spine_connect_mid_buffer_1/A -net mgt_clk_hor1_fwd_clk_mgt_clk_hor1_Y
connect mgt_clk_fwd_spine_connect_mid_buffer_1/Y -net mgt_clk_fwd_spine_connect_mid_buffer_1_Y

# mgt_clk_hor1_fwd_clk_mgt_clk_hor1  lower-left (5580.6, 10078.494) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor1_fwd_clk_mgt_clk_hor1
place_inst mgt_clk_hor1_fwd_clk_mgt_clk_hor1 5580.6 10078.494 MX
set_db inst:mgt_clk_hor1_fwd_clk_mgt_clk_hor1 .place_status fixed
connect mgt_clk_hor1_fwd_clk_mgt_clk_hor1/A -net mgt_clk_spine_ver_main_L4_inv1_Y
connect mgt_clk_hor1_fwd_clk_mgt_clk_hor1/Y -net mgt_clk_hor1_fwd_clk_mgt_clk_hor1_Y

# mgt_clk_hor2_mgt_clk_fwd_spine_connect_mid_buffer_2  lower-left (3649.74, 8765.06) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor2_mgt_clk_fwd_spine_connect_mid_buffer_2
place_inst mgt_clk_hor2_mgt_clk_fwd_spine_connect_mid_buffer_2 3649.74 8765.06 R0
set_db inst:mgt_clk_hor2_mgt_clk_fwd_spine_connect_mid_buffer_2 .place_status fixed
connect mgt_clk_hor2_mgt_clk_fwd_spine_connect_mid_buffer_2/A -net mgt_clk_hor2_mgt_clk_fwd_spine_connect_mid_buffer_1_Y
connect mgt_clk_hor2_mgt_clk_fwd_spine_connect_mid_buffer_2/Y -net mgt_clk_hor2_mgt_clk_fwd_spine_connect_mid_buffer_2_Y

# mgt_clk_hor2_mgt_clk_fwd_spine_connect_mid_buffer_1  lower-left (4614.9, 8765.06) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor2_mgt_clk_fwd_spine_connect_mid_buffer_1
place_inst mgt_clk_hor2_mgt_clk_fwd_spine_connect_mid_buffer_1 4614.9 8765.06 R0
set_db inst:mgt_clk_hor2_mgt_clk_fwd_spine_connect_mid_buffer_1 .place_status fixed
connect mgt_clk_hor2_mgt_clk_fwd_spine_connect_mid_buffer_1/A -net mgt_clk_hor2_fwd_clk_mgt_clk_hor2_Y
connect mgt_clk_hor2_mgt_clk_fwd_spine_connect_mid_buffer_1/Y -net mgt_clk_hor2_mgt_clk_fwd_spine_connect_mid_buffer_1_Y

# mgt_clk_hor2_fwd_clk_mgt_clk_hor2  lower-left (5580.6, 8765.314) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor2_fwd_clk_mgt_clk_hor2
place_inst mgt_clk_hor2_fwd_clk_mgt_clk_hor2 5580.6 8765.314 MX
set_db inst:mgt_clk_hor2_fwd_clk_mgt_clk_hor2 .place_status fixed
connect mgt_clk_hor2_fwd_clk_mgt_clk_hor2/A -net mgt_clk_spine_ver_main_L4_inv2_Y
connect mgt_clk_hor2_fwd_clk_mgt_clk_hor2/Y -net mgt_clk_hor2_fwd_clk_mgt_clk_hor2_Y

# mgt_clk_hor3_mgt_clk_fwd_spine_connect_mid_buffer_2  lower-left (3649.74, 6218.964) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor3_mgt_clk_fwd_spine_connect_mid_buffer_2
place_inst mgt_clk_hor3_mgt_clk_fwd_spine_connect_mid_buffer_2 3649.74 6218.964 R0
set_db inst:mgt_clk_hor3_mgt_clk_fwd_spine_connect_mid_buffer_2 .place_status fixed
connect mgt_clk_hor3_mgt_clk_fwd_spine_connect_mid_buffer_2/A -net mgt_clk_hor3_mgt_clk_fwd_spine_connect_mid_buffer_1_Y
connect mgt_clk_hor3_mgt_clk_fwd_spine_connect_mid_buffer_2/Y -net mgt_clk_hor3_mgt_clk_fwd_spine_connect_mid_buffer_2_Y

# mgt_clk_hor3_mgt_clk_fwd_spine_connect_mid_buffer_1  lower-left (4614.9, 6218.964) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor3_mgt_clk_fwd_spine_connect_mid_buffer_1
place_inst mgt_clk_hor3_mgt_clk_fwd_spine_connect_mid_buffer_1 4614.9 6218.964 R0
set_db inst:mgt_clk_hor3_mgt_clk_fwd_spine_connect_mid_buffer_1 .place_status fixed
connect mgt_clk_hor3_mgt_clk_fwd_spine_connect_mid_buffer_1/A -net mgt_clk_hor3_fwd_clk_mgt_clk_hor3_Y
connect mgt_clk_hor3_mgt_clk_fwd_spine_connect_mid_buffer_1/Y -net mgt_clk_hor3_mgt_clk_fwd_spine_connect_mid_buffer_1_Y

# mgt_clk_hor3_fwd_clk_mgt_clk_hor3  lower-left (5580.6, 6219.218) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor3_fwd_clk_mgt_clk_hor3
place_inst mgt_clk_hor3_fwd_clk_mgt_clk_hor3 5580.6 6219.218 MX
set_db inst:mgt_clk_hor3_fwd_clk_mgt_clk_hor3 .place_status fixed
connect mgt_clk_hor3_fwd_clk_mgt_clk_hor3/A -net mgt_clk_spine_ver_main_L4_inv4_Y
connect mgt_clk_hor3_fwd_clk_mgt_clk_hor3/Y -net mgt_clk_hor3_fwd_clk_mgt_clk_hor3_Y

# mgt_clk_hor4_mgt_clk_fwd_spine_connect_mid_buffer_2  lower-left (3649.74, 3442.744) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor4_mgt_clk_fwd_spine_connect_mid_buffer_2
place_inst mgt_clk_hor4_mgt_clk_fwd_spine_connect_mid_buffer_2 3649.74 3442.744 R0
set_db inst:mgt_clk_hor4_mgt_clk_fwd_spine_connect_mid_buffer_2 .place_status fixed
connect mgt_clk_hor4_mgt_clk_fwd_spine_connect_mid_buffer_2/A -net mgt_clk_hor4_mgt_clk_fwd_spine_connect_mid_buffer_1_Y
connect mgt_clk_hor4_mgt_clk_fwd_spine_connect_mid_buffer_2/Y -net mgt_clk_hor4_mgt_clk_fwd_spine_connect_mid_buffer_2_Y

# mgt_clk_hor4_mgt_clk_fwd_spine_connect_mid_buffer_1  lower-left (4614.9, 3442.744) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor4_mgt_clk_fwd_spine_connect_mid_buffer_1
place_inst mgt_clk_hor4_mgt_clk_fwd_spine_connect_mid_buffer_1 4614.9 3442.744 R0
set_db inst:mgt_clk_hor4_mgt_clk_fwd_spine_connect_mid_buffer_1 .place_status fixed
connect mgt_clk_hor4_mgt_clk_fwd_spine_connect_mid_buffer_1/A -net mgt_clk_hor4_fwd_clk_mgt_clk_hor4_Y
connect mgt_clk_hor4_mgt_clk_fwd_spine_connect_mid_buffer_1/Y -net mgt_clk_hor4_mgt_clk_fwd_spine_connect_mid_buffer_1_Y

# mgt_clk_hor4_fwd_clk_mgt_clk_hor4  lower-left (5580.6, 3447.062) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor4_fwd_clk_mgt_clk_hor4
place_inst mgt_clk_hor4_fwd_clk_mgt_clk_hor4 5580.6 3447.062 MX
set_db inst:mgt_clk_hor4_fwd_clk_mgt_clk_hor4 .place_status fixed
connect mgt_clk_hor4_fwd_clk_mgt_clk_hor4/A -net mgt_clk_spine_ver_main_mirror_L4_inv3_Y
connect mgt_clk_hor4_fwd_clk_mgt_clk_hor4/Y -net mgt_clk_hor4_fwd_clk_mgt_clk_hor4_Y

# mgt_clk_hor5_mgt_clk_fwd_spine_connect_mid_buffer_2  lower-left (3649.74, 896.648) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor5_mgt_clk_fwd_spine_connect_mid_buffer_2
place_inst mgt_clk_hor5_mgt_clk_fwd_spine_connect_mid_buffer_2 3649.74 896.648 R0
set_db inst:mgt_clk_hor5_mgt_clk_fwd_spine_connect_mid_buffer_2 .place_status fixed
connect mgt_clk_hor5_mgt_clk_fwd_spine_connect_mid_buffer_2/A -net mgt_clk_hor5_mgt_clk_fwd_spine_connect_mid_buffer_1_Y
connect mgt_clk_hor5_mgt_clk_fwd_spine_connect_mid_buffer_2/Y -net mgt_clk_hor5_mgt_clk_fwd_spine_connect_mid_buffer_2_Y

# mgt_clk_hor5_mgt_clk_fwd_spine_connect_mid_buffer_1  lower-left (4614.9, 896.648) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor5_mgt_clk_fwd_spine_connect_mid_buffer_1
place_inst mgt_clk_hor5_mgt_clk_fwd_spine_connect_mid_buffer_1 4614.9 896.648 R0
set_db inst:mgt_clk_hor5_mgt_clk_fwd_spine_connect_mid_buffer_1 .place_status fixed
connect mgt_clk_hor5_mgt_clk_fwd_spine_connect_mid_buffer_1/A -net mgt_clk_hor5_fwd_clk_mgt_clk_hor5_Y
connect mgt_clk_hor5_mgt_clk_fwd_spine_connect_mid_buffer_1/Y -net mgt_clk_hor5_mgt_clk_fwd_spine_connect_mid_buffer_1_Y

# mgt_clk_hor5_fwd_clk_mgt_clk_hor5  lower-left (5580.6, 896.902) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor5_fwd_clk_mgt_clk_hor5
place_inst mgt_clk_hor5_fwd_clk_mgt_clk_hor5 5580.6 896.902 MX
set_db inst:mgt_clk_hor5_fwd_clk_mgt_clk_hor5 .place_status fixed
connect mgt_clk_hor5_fwd_clk_mgt_clk_hor5/A -net mgt_clk_spine_ver_main_mirror_L4_inv1_Y
connect mgt_clk_hor5_fwd_clk_mgt_clk_hor5/Y -net mgt_clk_hor5_fwd_clk_mgt_clk_hor5_Y

# soc_clk_hor1_fwd_mid_buffer_2  lower-left (3655.14, 10060.968) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor1_fwd_mid_buffer_2
place_inst soc_clk_hor1_fwd_mid_buffer_2 3655.14 10060.968 R0
set_db inst:soc_clk_hor1_fwd_mid_buffer_2 .place_status fixed
connect soc_clk_hor1_fwd_mid_buffer_2/A -net soc_clk_hor1_fwd_mid_buffer_1_Y
connect soc_clk_hor1_fwd_mid_buffer_2/Y -net soc_clk_hor1_fwd_mid_buffer_2_Y

# soc_clk_hor1_fwd_mid_buffer_1  lower-left (4600.26, 10060.968) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor1_fwd_mid_buffer_1
place_inst soc_clk_hor1_fwd_mid_buffer_1 4600.26 10060.968 R0
set_db inst:soc_clk_hor1_fwd_mid_buffer_1 .place_status fixed
connect soc_clk_hor1_fwd_mid_buffer_1/A -net soc_clk_hor1_fwd_clk_soc_clk_hor1_Y
connect soc_clk_hor1_fwd_mid_buffer_1/Y -net soc_clk_hor1_fwd_mid_buffer_1_Y

# soc_clk_hor1_fwd_clk_soc_clk_hor1  lower-left (5546.4, 10056.142) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor1_fwd_clk_soc_clk_hor1
place_inst soc_clk_hor1_fwd_clk_soc_clk_hor1 5546.4 10056.142 MX
set_db inst:soc_clk_hor1_fwd_clk_soc_clk_hor1 .place_status fixed
connect soc_clk_hor1_fwd_clk_soc_clk_hor1/A -net soc_clk_spine_ver_main_L4_inv1_Y
connect soc_clk_hor1_fwd_clk_soc_clk_hor1/Y -net soc_clk_hor1_fwd_clk_soc_clk_hor1_Y

# soc_clk_hor2_fwd_mid_buffer_2  lower-left (3655.14, 8747.788) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor2_fwd_mid_buffer_2
place_inst soc_clk_hor2_fwd_mid_buffer_2 3655.14 8747.788 R0
set_db inst:soc_clk_hor2_fwd_mid_buffer_2 .place_status fixed
connect soc_clk_hor2_fwd_mid_buffer_2/A -net soc_clk_hor2_fwd_mid_buffer_1_Y
connect soc_clk_hor2_fwd_mid_buffer_2/Y -net soc_clk_hor2_fwd_mid_buffer_2_Y

# soc_clk_hor2_fwd_mid_buffer_1  lower-left (4600.26, 8747.788) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor2_fwd_mid_buffer_1
place_inst soc_clk_hor2_fwd_mid_buffer_1 4600.26 8747.788 R0
set_db inst:soc_clk_hor2_fwd_mid_buffer_1 .place_status fixed
connect soc_clk_hor2_fwd_mid_buffer_1/A -net soc_clk_hor2_fwd_clk_soc_clk_hor2_Y
connect soc_clk_hor2_fwd_mid_buffer_1/Y -net soc_clk_hor2_fwd_mid_buffer_1_Y

# soc_clk_hor2_fwd_clk_soc_clk_hor2  lower-left (5546.4, 8742.962) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor2_fwd_clk_soc_clk_hor2
place_inst soc_clk_hor2_fwd_clk_soc_clk_hor2 5546.4 8742.962 MX
set_db inst:soc_clk_hor2_fwd_clk_soc_clk_hor2 .place_status fixed
connect soc_clk_hor2_fwd_clk_soc_clk_hor2/A -net soc_clk_spine_ver_main_L4_inv2_Y
connect soc_clk_hor2_fwd_clk_soc_clk_hor2/Y -net soc_clk_hor2_fwd_clk_soc_clk_hor2_Y

# soc_clk_hor3_fwd_mid_buffer_2  lower-left (3655.14, 6201.692) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor3_fwd_mid_buffer_2
place_inst soc_clk_hor3_fwd_mid_buffer_2 3655.14 6201.692 R0
set_db inst:soc_clk_hor3_fwd_mid_buffer_2 .place_status fixed
connect soc_clk_hor3_fwd_mid_buffer_2/A -net soc_clk_hor3_fwd_mid_buffer_1_Y
connect soc_clk_hor3_fwd_mid_buffer_2/Y -net soc_clk_hor3_fwd_mid_buffer_2_Y

# soc_clk_hor3_fwd_mid_buffer_1  lower-left (4600.26, 6201.692) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor3_fwd_mid_buffer_1
place_inst soc_clk_hor3_fwd_mid_buffer_1 4600.26 6201.692 R0
set_db inst:soc_clk_hor3_fwd_mid_buffer_1 .place_status fixed
connect soc_clk_hor3_fwd_mid_buffer_1/A -net soc_clk_hor3_fwd_clk_soc_clk_hor3_Y
connect soc_clk_hor3_fwd_mid_buffer_1/Y -net soc_clk_hor3_fwd_mid_buffer_1_Y

# soc_clk_hor3_fwd_clk_soc_clk_hor3  lower-left (5546.4, 6196.866) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor3_fwd_clk_soc_clk_hor3
place_inst soc_clk_hor3_fwd_clk_soc_clk_hor3 5546.4 6196.866 MX
set_db inst:soc_clk_hor3_fwd_clk_soc_clk_hor3 .place_status fixed
connect soc_clk_hor3_fwd_clk_soc_clk_hor3/A -net soc_clk_spine_ver_main_L4_inv4_Y
connect soc_clk_hor3_fwd_clk_soc_clk_hor3/Y -net soc_clk_hor3_fwd_clk_soc_clk_hor3_Y

# soc_clk_hor4_fwd_mid_buffer_2  lower-left (3655.14, 3425.472) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor4_fwd_mid_buffer_2
place_inst soc_clk_hor4_fwd_mid_buffer_2 3655.14 3425.472 R0
set_db inst:soc_clk_hor4_fwd_mid_buffer_2 .place_status fixed
connect soc_clk_hor4_fwd_mid_buffer_2/A -net soc_clk_hor4_fwd_mid_buffer_1_Y
connect soc_clk_hor4_fwd_mid_buffer_2/Y -net soc_clk_hor4_fwd_mid_buffer_2_Y

# soc_clk_hor4_fwd_mid_buffer_1  lower-left (4600.26, 3425.472) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor4_fwd_mid_buffer_1
place_inst soc_clk_hor4_fwd_mid_buffer_1 4600.26 3425.472 R0
set_db inst:soc_clk_hor4_fwd_mid_buffer_1 .place_status fixed
connect soc_clk_hor4_fwd_mid_buffer_1/A -net soc_clk_hor4_fwd_clk_soc_clk_hor4_Y
connect soc_clk_hor4_fwd_mid_buffer_1/Y -net soc_clk_hor4_fwd_mid_buffer_1_Y

# soc_clk_hor4_fwd_clk_soc_clk_hor4  lower-left (5546.4, 3420.646) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor4_fwd_clk_soc_clk_hor4
place_inst soc_clk_hor4_fwd_clk_soc_clk_hor4 5546.4 3420.646 MX
set_db inst:soc_clk_hor4_fwd_clk_soc_clk_hor4 .place_status fixed
connect soc_clk_hor4_fwd_clk_soc_clk_hor4/A -net soc_clk_spine_ver_main_mirror_L4_inv3_Y
connect soc_clk_hor4_fwd_clk_soc_clk_hor4/Y -net soc_clk_hor4_fwd_clk_soc_clk_hor4_Y

# soc_clk_fwd_mid_buffer_2  lower-left (3660.12, 879.376) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_fwd_mid_buffer_2
place_inst soc_clk_fwd_mid_buffer_2 3660.12 879.376 R0
set_db inst:soc_clk_fwd_mid_buffer_2 .place_status fixed
connect soc_clk_fwd_mid_buffer_2/A -net soc_clk_fwd_mid_buffer_1_Y
connect soc_clk_fwd_mid_buffer_2/Y -net soc_clk_fwd_mid_buffer_2_Y

# soc_clk_fwd_mid_buffer_1  lower-left (4610.28, 879.376) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_fwd_mid_buffer_1
place_inst soc_clk_fwd_mid_buffer_1 4610.28 879.376 R0
set_db inst:soc_clk_fwd_mid_buffer_1 .place_status fixed
connect soc_clk_fwd_mid_buffer_1/A -net soc_clk_hor5_fwd_clk_soc_clk_hor5_Y
connect soc_clk_fwd_mid_buffer_1/Y -net soc_clk_fwd_mid_buffer_1_Y

# soc_clk_hor5_fwd_clk_soc_clk_hor5  lower-left (5560.92, 875.566) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor5_fwd_clk_soc_clk_hor5
place_inst soc_clk_hor5_fwd_clk_soc_clk_hor5 5560.92 875.566 MX
set_db inst:soc_clk_hor5_fwd_clk_soc_clk_hor5 .place_status fixed
connect soc_clk_hor5_fwd_clk_soc_clk_hor5/A -net soc_clk_spine_ver_main_mirror_L4_inv1_Y
connect soc_clk_hor5_fwd_clk_soc_clk_hor5/Y -net soc_clk_hor5_fwd_clk_soc_clk_hor5_Y

# ref_clk_ver_buffer_ref_clk_ctm3_gpp_local_clk_31  lower-left (5686.98, 10226.576) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name ref_clk_ver_buffer_ref_clk_ctm3_gpp_local_clk_31
place_inst ref_clk_ver_buffer_ref_clk_ctm3_gpp_local_clk_31 5686.98 10226.576 R0
set_db inst:ref_clk_ver_buffer_ref_clk_ctm3_gpp_local_clk_31 .place_status fixed
connect ref_clk_ver_buffer_ref_clk_ctm3_gpp_local_clk_31/A -net buffer_tree_vertical_ref_clk_16_Y
connect ref_clk_ver_buffer_ref_clk_ctm3_gpp_local_clk_31/Y -net ref_clk_ctm3_gpp_local_clk_31

# ref_clk_ver_buffer_ref_clk_ctm3_iose_local_clk_29  lower-left (5561.28, 19.332) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name ref_clk_ver_buffer_ref_clk_ctm3_iose_local_clk_29
place_inst ref_clk_ver_buffer_ref_clk_ctm3_iose_local_clk_29 5561.28 19.332 R0
set_db inst:ref_clk_ver_buffer_ref_clk_ctm3_iose_local_clk_29 .place_status fixed
connect ref_clk_ver_buffer_ref_clk_ctm3_iose_local_clk_29/A -net buffer_tree_vertical_ref_clk_15_Y
connect ref_clk_ver_buffer_ref_clk_ctm3_iose_local_clk_29/Y -net ref_clk_ctm3_iose_local_clk_29

# buffer_tree_vertical_ref_clk_1  lower-left (5678.16, 13675.896) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_vertical_ref_clk_1
place_inst buffer_tree_vertical_ref_clk_1 5678.16 13675.896 R0
set_db inst:buffer_tree_vertical_ref_clk_1 .place_status fixed
connect buffer_tree_vertical_ref_clk_1/A -net ref_clk_ione_ctm3_clk_out_31_3_clock
connect buffer_tree_vertical_ref_clk_1/Y -net buffer_tree_vertical_ref_clk_1_Y

# buffer_tree_vertical_ref_clk_2  lower-left (5679.24, 12708.664) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_vertical_ref_clk_2
place_inst buffer_tree_vertical_ref_clk_2 5679.24 12708.664 R0
set_db inst:buffer_tree_vertical_ref_clk_2 .place_status fixed
connect buffer_tree_vertical_ref_clk_2/A -net buffer_tree_vertical_ref_clk_1_Y
connect buffer_tree_vertical_ref_clk_2/Y -net buffer_tree_vertical_ref_clk_2_Y

# buffer_tree_vertical_ref_clk_3  lower-left (5686.98, 11722.636) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_vertical_ref_clk_3
place_inst buffer_tree_vertical_ref_clk_3 5686.98 11722.636 R0
set_db inst:buffer_tree_vertical_ref_clk_3 .place_status fixed
connect buffer_tree_vertical_ref_clk_3/A -net buffer_tree_vertical_ref_clk_2_Y
connect buffer_tree_vertical_ref_clk_3/Y -net buffer_tree_vertical_ref_clk_3_Y

# buffer_tree_vertical_ref_clk_4  lower-left (5686.98, 10722.892) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_vertical_ref_clk_4
place_inst buffer_tree_vertical_ref_clk_4 5686.98 10722.892 R0
set_db inst:buffer_tree_vertical_ref_clk_4 .place_status fixed
connect buffer_tree_vertical_ref_clk_4/A -net buffer_tree_vertical_ref_clk_3_Y
connect buffer_tree_vertical_ref_clk_4/Y -net buffer_tree_vertical_ref_clk_4_Y

# buffer_tree_vertical_ref_clk_5  lower-left (5660.82, 9749.056) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_vertical_ref_clk_5
place_inst buffer_tree_vertical_ref_clk_5 5660.82 9749.056 R0
set_db inst:buffer_tree_vertical_ref_clk_5 .place_status fixed
connect buffer_tree_vertical_ref_clk_5/A -net buffer_tree_vertical_ref_clk_4_Y
connect buffer_tree_vertical_ref_clk_5/Y -net buffer_tree_vertical_ref_clk_5_Y

# buffer_tree_vertical_ref_clk_6  lower-left (5660.82, 8748.804) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_vertical_ref_clk_6
place_inst buffer_tree_vertical_ref_clk_6 5660.82 8748.804 R0
set_db inst:buffer_tree_vertical_ref_clk_6 .place_status fixed
connect buffer_tree_vertical_ref_clk_6/A -net buffer_tree_vertical_ref_clk_5_Y
connect buffer_tree_vertical_ref_clk_6/Y -net buffer_tree_vertical_ref_clk_6_Y

# buffer_tree_vertical_ref_clk_7  lower-left (5660.82, 7749.06) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_vertical_ref_clk_7
place_inst buffer_tree_vertical_ref_clk_7 5660.82 7749.06 R0
set_db inst:buffer_tree_vertical_ref_clk_7 .place_status fixed
connect buffer_tree_vertical_ref_clk_7/A -net buffer_tree_vertical_ref_clk_6_Y
connect buffer_tree_vertical_ref_clk_7/Y -net buffer_tree_vertical_ref_clk_7_Y

# buffer_tree_vertical_ref_clk_8  lower-left (5660.82, 6748.808) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_vertical_ref_clk_8
place_inst buffer_tree_vertical_ref_clk_8 5660.82 6748.808 R0
set_db inst:buffer_tree_vertical_ref_clk_8 .place_status fixed
connect buffer_tree_vertical_ref_clk_8/A -net buffer_tree_vertical_ref_clk_7_Y
connect buffer_tree_vertical_ref_clk_8/Y -net buffer_tree_vertical_ref_clk_8_Y

# buffer_tree_vertical_ref_clk_9  lower-left (5660.82, 5749.064) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_vertical_ref_clk_9
place_inst buffer_tree_vertical_ref_clk_9 5660.82 5749.064 R0
set_db inst:buffer_tree_vertical_ref_clk_9 .place_status fixed
connect buffer_tree_vertical_ref_clk_9/A -net buffer_tree_vertical_ref_clk_8_Y
connect buffer_tree_vertical_ref_clk_9/Y -net buffer_tree_vertical_ref_clk_9_Y

# buffer_tree_vertical_ref_clk_10  lower-left (5661.48, 4741.7) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_vertical_ref_clk_10
place_inst buffer_tree_vertical_ref_clk_10 5661.48 4741.7 R0
set_db inst:buffer_tree_vertical_ref_clk_10 .place_status fixed
connect buffer_tree_vertical_ref_clk_10/A -net buffer_tree_vertical_ref_clk_9_Y
connect buffer_tree_vertical_ref_clk_10/Y -net buffer_tree_vertical_ref_clk_10_Y

# buffer_tree_vertical_ref_clk_11  lower-left (5660.82, 3749.068) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_vertical_ref_clk_11
place_inst buffer_tree_vertical_ref_clk_11 5660.82 3749.068 R0
set_db inst:buffer_tree_vertical_ref_clk_11 .place_status fixed
connect buffer_tree_vertical_ref_clk_11/A -net buffer_tree_vertical_ref_clk_10_Y
connect buffer_tree_vertical_ref_clk_11/Y -net buffer_tree_vertical_ref_clk_11_Y

# buffer_tree_vertical_ref_clk_12  lower-left (5561.46, 2844.828) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_vertical_ref_clk_12
place_inst buffer_tree_vertical_ref_clk_12 5561.46 2844.828 R0
set_db inst:buffer_tree_vertical_ref_clk_12 .place_status fixed
connect buffer_tree_vertical_ref_clk_12/A -net buffer_tree_vertical_ref_clk_11_Y
connect buffer_tree_vertical_ref_clk_12/Y -net buffer_tree_vertical_ref_clk_12_Y

# buffer_tree_vertical_ref_clk_13  lower-left (5565.06, 1844.576) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_vertical_ref_clk_13
place_inst buffer_tree_vertical_ref_clk_13 5565.06 1844.576 R0
set_db inst:buffer_tree_vertical_ref_clk_13 .place_status fixed
connect buffer_tree_vertical_ref_clk_13/A -net buffer_tree_vertical_ref_clk_12_Y
connect buffer_tree_vertical_ref_clk_13/Y -net buffer_tree_vertical_ref_clk_13_Y

# buffer_tree_vertical_ref_clk_14  lower-left (5565.06, 844.832) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_vertical_ref_clk_14
place_inst buffer_tree_vertical_ref_clk_14 5565.06 844.832 R0
set_db inst:buffer_tree_vertical_ref_clk_14 .place_status fixed
connect buffer_tree_vertical_ref_clk_14/A -net buffer_tree_vertical_ref_clk_13_Y
connect buffer_tree_vertical_ref_clk_14/Y -net buffer_tree_vertical_ref_clk_14_Y

# buffer_tree_vertical_ref_clk_15  lower-left (5561.16, 37.62) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_vertical_ref_clk_15
place_inst buffer_tree_vertical_ref_clk_15 5561.16 37.62 R0
set_db inst:buffer_tree_vertical_ref_clk_15 .place_status fixed
connect buffer_tree_vertical_ref_clk_15/A -net buffer_tree_vertical_ref_clk_14_Y
connect buffer_tree_vertical_ref_clk_15/Y -net buffer_tree_vertical_ref_clk_15_Y

# buffer_tree_vertical_ref_clk_16  lower-left (5686.98, 10238.26) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_vertical_ref_clk_16
place_inst buffer_tree_vertical_ref_clk_16 5686.98 10238.26 R0
set_db inst:buffer_tree_vertical_ref_clk_16 .place_status fixed
connect buffer_tree_vertical_ref_clk_16/A -net buffer_tree_vertical_ref_clk_4_Y
connect buffer_tree_vertical_ref_clk_16/Y -net buffer_tree_vertical_ref_clk_16_Y

# ref_clk_hor_buffer_ref_clk_ctm3_tlp_clk_out_31_clock  lower-left (8.82, 10068.08) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name ref_clk_hor_buffer_ref_clk_ctm3_tlp_clk_out_31_clock
place_inst ref_clk_hor_buffer_ref_clk_ctm3_tlp_clk_out_31_clock 8.82 10068.08 R0
set_db inst:ref_clk_hor_buffer_ref_clk_ctm3_tlp_clk_out_31_clock .place_status fixed
connect ref_clk_hor_buffer_ref_clk_ctm3_tlp_clk_out_31_clock/A -net buffer_tree_horizontal_ref_clk_6_Y
connect ref_clk_hor_buffer_ref_clk_ctm3_tlp_clk_out_31_clock/Y -net ref_clk_ctm3_tlp_clk_out_31_clock

# ref_clk_branch1_hor1_start  lower-left (5579, 10066) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name ref_clk_branch1_hor1_start
place_inst ref_clk_branch1_hor1_start 5579 10066 R0
set_db inst:ref_clk_branch1_hor1_start .place_status fixed
connect ref_clk_branch1_hor1_start/A -net buffer_tree_vertical_ref_clk_4_Y
connect ref_clk_branch1_hor1_start/Y -net ref_clk_branch1_hor1_start_Y

# buffer_tree_horizontal_ref_clk_1  lower-left (5291.88, 10066.81) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_horizontal_ref_clk_1
place_inst buffer_tree_horizontal_ref_clk_1 5291.88 10066.81 MX
set_db inst:buffer_tree_horizontal_ref_clk_1 .place_status fixed
connect buffer_tree_horizontal_ref_clk_1/A -net ref_clk_branch1_hor1_start_Y
connect buffer_tree_horizontal_ref_clk_1/Y -net buffer_tree_horizontal_ref_clk_1_Y

# buffer_tree_horizontal_ref_clk_2  lower-left (4293.12, 10068.08) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_horizontal_ref_clk_2
place_inst buffer_tree_horizontal_ref_clk_2 4293.12 10068.08 R0
set_db inst:buffer_tree_horizontal_ref_clk_2 .place_status fixed
connect buffer_tree_horizontal_ref_clk_2/A -net buffer_tree_horizontal_ref_clk_1_Y
connect buffer_tree_horizontal_ref_clk_2/Y -net buffer_tree_horizontal_ref_clk_2_Y

# buffer_tree_horizontal_ref_clk_3  lower-left (3282.06, 10068.588) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_horizontal_ref_clk_3
place_inst buffer_tree_horizontal_ref_clk_3 3282.06 10068.588 R0
set_db inst:buffer_tree_horizontal_ref_clk_3 .place_status fixed
connect buffer_tree_horizontal_ref_clk_3/A -net buffer_tree_horizontal_ref_clk_2_Y
connect buffer_tree_horizontal_ref_clk_3/Y -net buffer_tree_horizontal_ref_clk_3_Y

# buffer_tree_horizontal_ref_clk_4  lower-left (2210.82, 10067.064) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_horizontal_ref_clk_4
place_inst buffer_tree_horizontal_ref_clk_4 2210.82 10067.064 R0
set_db inst:buffer_tree_horizontal_ref_clk_4 .place_status fixed
connect buffer_tree_horizontal_ref_clk_4/A -net buffer_tree_horizontal_ref_clk_3_Y
connect buffer_tree_horizontal_ref_clk_4/Y -net buffer_tree_horizontal_ref_clk_4_Y

# buffer_tree_horizontal_ref_clk_5  lower-left (1579.08, 10067.572) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_horizontal_ref_clk_5
place_inst buffer_tree_horizontal_ref_clk_5 1579.08 10067.572 R0
set_db inst:buffer_tree_horizontal_ref_clk_5 .place_status fixed
connect buffer_tree_horizontal_ref_clk_5/A -net buffer_tree_horizontal_ref_clk_4_Y
connect buffer_tree_horizontal_ref_clk_5/Y -net buffer_tree_horizontal_ref_clk_5_Y

# buffer_tree_horizontal_ref_clk_6  lower-left (579.12, 10067.572) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_horizontal_ref_clk_6
place_inst buffer_tree_horizontal_ref_clk_6 579.12 10067.572 R0
set_db inst:buffer_tree_horizontal_ref_clk_6 .place_status fixed
connect buffer_tree_horizontal_ref_clk_6/A -net buffer_tree_horizontal_ref_clk_5_Y
connect buffer_tree_horizontal_ref_clk_6/Y -net buffer_tree_horizontal_ref_clk_6_Y

# ref_clk_hor4_buffer_ref_clk_ctm3_scp_clk_out_29_clock  lower-left (8.82, 3426.996) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name ref_clk_hor4_buffer_ref_clk_ctm3_scp_clk_out_29_clock
place_inst ref_clk_hor4_buffer_ref_clk_ctm3_scp_clk_out_29_clock 8.82 3426.996 R0
set_db inst:ref_clk_hor4_buffer_ref_clk_ctm3_scp_clk_out_29_clock .place_status fixed
connect ref_clk_hor4_buffer_ref_clk_ctm3_scp_clk_out_29_clock/A -net buffer_tree_horizontal_hor4_ref_clk_7_Y
connect ref_clk_hor4_buffer_ref_clk_ctm3_scp_clk_out_29_clock/Y -net ref_clk_ctm3_scp_clk_out_29_clock

# ref_clk_hor4_buffer_ref_clk_ctm3_scp_local_clk_28  lower-left (8.82, 3434.108) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name ref_clk_hor4_buffer_ref_clk_ctm3_scp_local_clk_28
place_inst ref_clk_hor4_buffer_ref_clk_ctm3_scp_local_clk_28 8.82 3434.108 R0
set_db inst:ref_clk_hor4_buffer_ref_clk_ctm3_scp_local_clk_28 .place_status fixed
connect ref_clk_hor4_buffer_ref_clk_ctm3_scp_local_clk_28/A -net buffer_tree_horizontal_hor4_ref_clk_8_Y
connect ref_clk_hor4_buffer_ref_clk_ctm3_scp_local_clk_28/Y -net ref_clk_ctm3_scp_local_clk_28

# ref_clk_branch2_hor4_start  lower-left (5493, 3434.108) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name ref_clk_branch2_hor4_start
place_inst ref_clk_branch2_hor4_start 5493 3434.108 R0
set_db inst:ref_clk_branch2_hor4_start .place_status fixed
connect ref_clk_branch2_hor4_start/A -net buffer_tree_vertical_ref_clk_11_Y
connect ref_clk_branch2_hor4_start/Y -net ref_clk_branch2_hor4_start_Y

# buffer_tree_horizontal_hor4_ref_clk_1  lower-left (5085.54, 3433.854) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_horizontal_hor4_ref_clk_1
place_inst buffer_tree_horizontal_hor4_ref_clk_1 5085.54 3433.854 MX
set_db inst:buffer_tree_horizontal_hor4_ref_clk_1 .place_status fixed
connect buffer_tree_horizontal_hor4_ref_clk_1/A -net ref_clk_branch2_hor4_start_Y
connect buffer_tree_horizontal_hor4_ref_clk_1/Y -net buffer_tree_horizontal_hor4_ref_clk_1_Y

# buffer_tree_horizontal_hor4_ref_clk_2  lower-left (4090.86, 3433.6) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_horizontal_hor4_ref_clk_2
place_inst buffer_tree_horizontal_hor4_ref_clk_2 4090.86 3433.6 R0
set_db inst:buffer_tree_horizontal_hor4_ref_clk_2 .place_status fixed
connect buffer_tree_horizontal_hor4_ref_clk_2/A -net buffer_tree_horizontal_hor4_ref_clk_1_Y
connect buffer_tree_horizontal_hor4_ref_clk_2/Y -net buffer_tree_horizontal_hor4_ref_clk_2_Y

# buffer_tree_horizontal_hor4_ref_clk_3  lower-left (3089.82, 3434.108) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_horizontal_hor4_ref_clk_3
place_inst buffer_tree_horizontal_hor4_ref_clk_3 3089.82 3434.108 R0
set_db inst:buffer_tree_horizontal_hor4_ref_clk_3 .place_status fixed
connect buffer_tree_horizontal_hor4_ref_clk_3/A -net buffer_tree_horizontal_hor4_ref_clk_2_Y
connect buffer_tree_horizontal_hor4_ref_clk_3/Y -net buffer_tree_horizontal_hor4_ref_clk_3_Y

# buffer_tree_horizontal_hor4_ref_clk_4  lower-left (2093.88, 3433.6) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_horizontal_hor4_ref_clk_4
place_inst buffer_tree_horizontal_hor4_ref_clk_4 2093.88 3433.6 R0
set_db inst:buffer_tree_horizontal_hor4_ref_clk_4 .place_status fixed
connect buffer_tree_horizontal_hor4_ref_clk_4/A -net buffer_tree_horizontal_hor4_ref_clk_3_Y
connect buffer_tree_horizontal_hor4_ref_clk_4/Y -net buffer_tree_horizontal_hor4_ref_clk_4_Y

# buffer_tree_horizontal_hor4_ref_clk_5  lower-left (1406.46, 3433.6) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_horizontal_hor4_ref_clk_5
place_inst buffer_tree_horizontal_hor4_ref_clk_5 1406.46 3433.6 R0
set_db inst:buffer_tree_horizontal_hor4_ref_clk_5 .place_status fixed
connect buffer_tree_horizontal_hor4_ref_clk_5/A -net buffer_tree_horizontal_hor4_ref_clk_4_Y
connect buffer_tree_horizontal_hor4_ref_clk_5/Y -net buffer_tree_horizontal_hor4_ref_clk_5_Y

# buffer_tree_horizontal_hor4_ref_clk_6  lower-left (491.52, 3434.108) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_horizontal_hor4_ref_clk_6
place_inst buffer_tree_horizontal_hor4_ref_clk_6 491.52 3434.108 R0
set_db inst:buffer_tree_horizontal_hor4_ref_clk_6 .place_status fixed
connect buffer_tree_horizontal_hor4_ref_clk_6/A -net buffer_tree_horizontal_hor4_ref_clk_5_Y
connect buffer_tree_horizontal_hor4_ref_clk_6/Y -net buffer_tree_horizontal_hor4_ref_clk_6_Y

# buffer_tree_horizontal_hor4_ref_clk_7  lower-left (115.98, 3426.996) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_horizontal_hor4_ref_clk_7
place_inst buffer_tree_horizontal_hor4_ref_clk_7 115.98 3426.996 R0
set_db inst:buffer_tree_horizontal_hor4_ref_clk_7 .place_status fixed
connect buffer_tree_horizontal_hor4_ref_clk_7/A -net buffer_tree_horizontal_hor4_ref_clk_6_Y
connect buffer_tree_horizontal_hor4_ref_clk_7/Y -net buffer_tree_horizontal_hor4_ref_clk_7_Y

# buffer_tree_horizontal_hor4_ref_clk_8  lower-left (80.7, 3433.6) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_horizontal_hor4_ref_clk_8
place_inst buffer_tree_horizontal_hor4_ref_clk_8 80.7 3433.6 R0
set_db inst:buffer_tree_horizontal_hor4_ref_clk_8 .place_status fixed
connect buffer_tree_horizontal_hor4_ref_clk_8/A -net buffer_tree_horizontal_hor4_ref_clk_6_Y
connect buffer_tree_horizontal_hor4_ref_clk_8/Y -net buffer_tree_horizontal_hor4_ref_clk_8_Y

# ref_clk_hor5_buffer_ref_clk_ctm3_eyp0_clk_out_30_clock  lower-left (8.82, 888.52) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name ref_clk_hor5_buffer_ref_clk_ctm3_eyp0_clk_out_30_clock
place_inst ref_clk_hor5_buffer_ref_clk_ctm3_eyp0_clk_out_30_clock 8.82 888.52 R0
set_db inst:ref_clk_hor5_buffer_ref_clk_ctm3_eyp0_clk_out_30_clock .place_status fixed
connect ref_clk_hor5_buffer_ref_clk_ctm3_eyp0_clk_out_30_clock/A -net buffer_tree_horizontal_hor5_ref_clk_7_Y
connect ref_clk_hor5_buffer_ref_clk_ctm3_eyp0_clk_out_30_clock/Y -net ref_clk_ctm3_eyp0_clk_out_30_clock

# ref_clk_branch3_hor5_start  lower-left (5493, 884.964) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name ref_clk_branch3_hor5_start
place_inst ref_clk_branch3_hor5_start 5493 884.964 R0
set_db inst:ref_clk_branch3_hor5_start .place_status fixed
connect ref_clk_branch3_hor5_start/A -net buffer_tree_vertical_ref_clk_13_Y
connect ref_clk_branch3_hor5_start/Y -net ref_clk_branch3_hor5_start_Y

# buffer_tree_horizontal_hor5_ref_clk_1  lower-left (5203.32, 887.25) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_horizontal_hor5_ref_clk_1
place_inst buffer_tree_horizontal_hor5_ref_clk_1 5203.32 887.25 MX
set_db inst:buffer_tree_horizontal_hor5_ref_clk_1 .place_status fixed
connect buffer_tree_horizontal_hor5_ref_clk_1/A -net ref_clk_branch3_hor5_start_Y
connect buffer_tree_horizontal_hor5_ref_clk_1/Y -net buffer_tree_horizontal_hor5_ref_clk_1_Y

# buffer_tree_horizontal_hor5_ref_clk_2  lower-left (4202.28, 888.012) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_horizontal_hor5_ref_clk_2
place_inst buffer_tree_horizontal_hor5_ref_clk_2 4202.28 888.012 R0
set_db inst:buffer_tree_horizontal_hor5_ref_clk_2 .place_status fixed
connect buffer_tree_horizontal_hor5_ref_clk_2/A -net buffer_tree_horizontal_hor5_ref_clk_1_Y
connect buffer_tree_horizontal_hor5_ref_clk_2/Y -net buffer_tree_horizontal_hor5_ref_clk_2_Y

# buffer_tree_horizontal_hor5_ref_clk_3  lower-left (3197.76, 888.012) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_horizontal_hor5_ref_clk_3
place_inst buffer_tree_horizontal_hor5_ref_clk_3 3197.76 888.012 R0
set_db inst:buffer_tree_horizontal_hor5_ref_clk_3 .place_status fixed
connect buffer_tree_horizontal_hor5_ref_clk_3/A -net buffer_tree_horizontal_hor5_ref_clk_2_Y
connect buffer_tree_horizontal_hor5_ref_clk_3/Y -net buffer_tree_horizontal_hor5_ref_clk_3_Y

# buffer_tree_horizontal_hor5_ref_clk_4  lower-left (2208.66, 889.028) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_horizontal_hor5_ref_clk_4
place_inst buffer_tree_horizontal_hor5_ref_clk_4 2208.66 889.028 R0
set_db inst:buffer_tree_horizontal_hor5_ref_clk_4 .place_status fixed
connect buffer_tree_horizontal_hor5_ref_clk_4/A -net buffer_tree_horizontal_hor5_ref_clk_3_Y
connect buffer_tree_horizontal_hor5_ref_clk_4/Y -net buffer_tree_horizontal_hor5_ref_clk_4_Y

# buffer_tree_horizontal_hor5_ref_clk_5  lower-left (1494.84, 888.52) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_horizontal_hor5_ref_clk_5
place_inst buffer_tree_horizontal_hor5_ref_clk_5 1494.84 888.52 R0
set_db inst:buffer_tree_horizontal_hor5_ref_clk_5 .place_status fixed
connect buffer_tree_horizontal_hor5_ref_clk_5/A -net buffer_tree_horizontal_hor5_ref_clk_4_Y
connect buffer_tree_horizontal_hor5_ref_clk_5/Y -net buffer_tree_horizontal_hor5_ref_clk_5_Y

# buffer_tree_horizontal_hor5_ref_clk_6  lower-left (494.88, 888.52) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_horizontal_hor5_ref_clk_6
place_inst buffer_tree_horizontal_hor5_ref_clk_6 494.88 888.52 R0
set_db inst:buffer_tree_horizontal_hor5_ref_clk_6 .place_status fixed
connect buffer_tree_horizontal_hor5_ref_clk_6/A -net buffer_tree_horizontal_hor5_ref_clk_5_Y
connect buffer_tree_horizontal_hor5_ref_clk_6/Y -net buffer_tree_horizontal_hor5_ref_clk_6_Y

# buffer_tree_horizontal_hor5_ref_clk_7  lower-left (66.42, 888.012) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_horizontal_hor5_ref_clk_7
place_inst buffer_tree_horizontal_hor5_ref_clk_7 66.42 888.012 R0
set_db inst:buffer_tree_horizontal_hor5_ref_clk_7 .place_status fixed
connect buffer_tree_horizontal_hor5_ref_clk_7/A -net buffer_tree_horizontal_hor5_ref_clk_6_Y
connect buffer_tree_horizontal_hor5_ref_clk_7/Y -net buffer_tree_horizontal_hor5_ref_clk_7_Y

# mgt_clk_spine_bot__mgt_clk_ctm2_iose_local_clk_25  lower-left (5577.66, 361.724) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_bot__mgt_clk_ctm2_iose_local_clk_25
place_inst mgt_clk_spine_bot__mgt_clk_ctm2_iose_local_clk_25 5577.66 361.724 R0
set_db inst:mgt_clk_spine_bot__mgt_clk_ctm2_iose_local_clk_25 .place_status fixed
connect mgt_clk_spine_bot__mgt_clk_ctm2_iose_local_clk_25/A -net mgt_clk_spine_bot_mirror_L3_inv1_Y
connect mgt_clk_spine_bot__mgt_clk_ctm2_iose_local_clk_25/Y -net mgt_clk_ctm2_iose_local_clk_25

# mgt_clk_spine_top__mgt_clk_ctm2_upb_local_clk_14  lower-left (5632.08, 8434.352) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_top__mgt_clk_ctm2_upb_local_clk_14
place_inst mgt_clk_spine_top__mgt_clk_ctm2_upb_local_clk_14 5632.08 8434.352 R0
set_db inst:mgt_clk_spine_top__mgt_clk_ctm2_upb_local_clk_14 .place_status fixed
connect mgt_clk_spine_top__mgt_clk_ctm2_upb_local_clk_14/A -net mgt_clk_spine_top_mirror_L3_inv1_Y
connect mgt_clk_spine_top__mgt_clk_ctm2_upb_local_clk_14/Y -net mgt_clk_ctm2_upb_local_clk_14

# mgt_clk_hor3__mgt_clk_ctm2_txp1_local_clk_16  lower-left (2062.68, 6213.376) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor3__mgt_clk_ctm2_txp1_local_clk_16
place_inst mgt_clk_hor3__mgt_clk_ctm2_txp1_local_clk_16 2062.68 6213.376 MY
set_db inst:mgt_clk_hor3__mgt_clk_ctm2_txp1_local_clk_16 .place_status fixed
connect mgt_clk_hor3__mgt_clk_ctm2_txp1_local_clk_16/A -net mgt_clk_hor3_mirror_L3_inv2_Y
connect mgt_clk_hor3__mgt_clk_ctm2_txp1_local_clk_16/Y -net mgt_clk_ctm2_txp1_local_clk_16

# mgt_clk_hor4__mgt_clk_ctm2_txp0_local_clk_17  lower-left (2062.68, 3424.964) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor4__mgt_clk_ctm2_txp0_local_clk_17
place_inst mgt_clk_hor4__mgt_clk_ctm2_txp0_local_clk_17 2062.68 3424.964 MY
set_db inst:mgt_clk_hor4__mgt_clk_ctm2_txp0_local_clk_17 .place_status fixed
connect mgt_clk_hor4__mgt_clk_ctm2_txp0_local_clk_17/A -net mgt_clk_hor4_mirror_L3_inv2_Y
connect mgt_clk_hor4__mgt_clk_ctm2_txp0_local_clk_17/Y -net mgt_clk_ctm2_txp0_local_clk_17

# mgt_clk_hor1__mgt_clk_ctm2_tlp_local_clk_19  lower-left (2211.66, 10078.748) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor1__mgt_clk_ctm2_tlp_local_clk_19
place_inst mgt_clk_hor1__mgt_clk_ctm2_tlp_local_clk_19 2211.66 10078.748 MY
set_db inst:mgt_clk_hor1__mgt_clk_ctm2_tlp_local_clk_19 .place_status fixed
connect mgt_clk_hor1__mgt_clk_ctm2_tlp_local_clk_19/A -net mgt_clk_hor1_mirror_L3_inv2_Y
connect mgt_clk_hor1__mgt_clk_ctm2_tlp_local_clk_19/Y -net mgt_clk_ctm2_tlp_local_clk_19

# mgt_clk_hor1__mgt_clk_ctm2_tlp_clk_out_31_clock  lower-left (9.84, 10080.272) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor1__mgt_clk_ctm2_tlp_clk_out_31_clock
place_inst mgt_clk_hor1__mgt_clk_ctm2_tlp_clk_out_31_clock 9.84 10080.272 MY
set_db inst:mgt_clk_hor1__mgt_clk_ctm2_tlp_clk_out_31_clock .place_status fixed
connect mgt_clk_hor1__mgt_clk_ctm2_tlp_clk_out_31_clock/A -net mgt_clk_hor1_mirror_L3_inv1_Y
connect mgt_clk_hor1__mgt_clk_ctm2_tlp_clk_out_31_clock/Y -net mgt_clk_ctm2_tlp_clk_out_31_clock

# mgt_clk_hor4__mgt_clk_ctm2_scp_local_clk_20  lower-left (12.72, 3446.808) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor4__mgt_clk_ctm2_scp_local_clk_20
place_inst mgt_clk_hor4__mgt_clk_ctm2_scp_local_clk_20 12.72 3446.808 MY
set_db inst:mgt_clk_hor4__mgt_clk_ctm2_scp_local_clk_20 .place_status fixed
connect mgt_clk_hor4__mgt_clk_ctm2_scp_local_clk_20/A -net mgt_clk_hor4_mirror_L3_inv1_Y
connect mgt_clk_hor4__mgt_clk_ctm2_scp_local_clk_20/Y -net mgt_clk_ctm2_scp_local_clk_20

# mgt_clk_hor4__mgt_clk_ctm2_scp_clk_out_29_clock  lower-left (23.1, 3446.808) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor4__mgt_clk_ctm2_scp_clk_out_29_clock
place_inst mgt_clk_hor4__mgt_clk_ctm2_scp_clk_out_29_clock 23.1 3446.808 MY
set_db inst:mgt_clk_hor4__mgt_clk_ctm2_scp_clk_out_29_clock .place_status fixed
connect mgt_clk_hor4__mgt_clk_ctm2_scp_clk_out_29_clock/A -net mgt_clk_hor4_mirror_L3_inv1_Y
connect mgt_clk_hor4__mgt_clk_ctm2_scp_clk_out_29_clock/Y -net mgt_clk_ctm2_scp_clk_out_29_clock

# mgt_clk_hor2__mgt_clk_ctm2_llq3_local_clk_21  lower-left (2800.14, 8760.996) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor2__mgt_clk_ctm2_llq3_local_clk_21
place_inst mgt_clk_hor2__mgt_clk_ctm2_llq3_local_clk_21 2800.14 8760.996 R0
set_db inst:mgt_clk_hor2__mgt_clk_ctm2_llq3_local_clk_21 .place_status fixed
connect mgt_clk_hor2__mgt_clk_ctm2_llq3_local_clk_21/A -net mgt_clk_hor2_L3_inv2_Y
connect mgt_clk_hor2__mgt_clk_ctm2_llq3_local_clk_21/Y -net mgt_clk_ctm2_llq3_local_clk_21

# mgt_clk_hor5__mgt_clk_ctm2_llq1_local_clk_22  lower-left (2786.22, 888.012) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor5__mgt_clk_ctm2_llq1_local_clk_22
place_inst mgt_clk_hor5__mgt_clk_ctm2_llq1_local_clk_22 2786.22 888.012 R0
set_db inst:mgt_clk_hor5__mgt_clk_ctm2_llq1_local_clk_22 .place_status fixed
connect mgt_clk_hor5__mgt_clk_ctm2_llq1_local_clk_22/A -net mgt_clk_hor5_L3_inv2_Y
connect mgt_clk_hor5__mgt_clk_ctm2_llq1_local_clk_22/Y -net mgt_clk_ctm2_llq1_local_clk_22

# mgt_clk_hor2__mgt_clk_ctm2_llp2_local_clk_23  lower-left (1626, 8765.06) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor2__mgt_clk_ctm2_llp2_local_clk_23
place_inst mgt_clk_hor2__mgt_clk_ctm2_llp2_local_clk_23 1626 8765.06 MY
set_db inst:mgt_clk_hor2__mgt_clk_ctm2_llp2_local_clk_23 .place_status fixed
connect mgt_clk_hor2__mgt_clk_ctm2_llp2_local_clk_23/A -net mgt_clk_hor2_mirror_L3_inv2_Y
connect mgt_clk_hor2__mgt_clk_ctm2_llp2_local_clk_23/Y -net mgt_clk_ctm2_llp2_local_clk_23

# mgt_clk_hor5__mgt_clk_ctm2_llp0_local_clk_24  lower-left (1627.02, 873.788) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor5__mgt_clk_ctm2_llp0_local_clk_24
place_inst mgt_clk_hor5__mgt_clk_ctm2_llp0_local_clk_24 1627.02 873.788 MY
set_db inst:mgt_clk_hor5__mgt_clk_ctm2_llp0_local_clk_24 .place_status fixed
connect mgt_clk_hor5__mgt_clk_ctm2_llp0_local_clk_24/A -net mgt_clk_hor5_mirror_L3_inv2_Y
connect mgt_clk_hor5__mgt_clk_ctm2_llp0_local_clk_24/Y -net mgt_clk_ctm2_llp0_local_clk_24

# mgt_clk_spine_top__mgt_clk_ctm2_gpp_local_clk_27  lower-left (5692.02, 10213.114) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_top__mgt_clk_ctm2_gpp_local_clk_27
place_inst mgt_clk_spine_top__mgt_clk_ctm2_gpp_local_clk_27 5692.02 10213.114 MX
set_db inst:mgt_clk_spine_top__mgt_clk_ctm2_gpp_local_clk_27 .place_status fixed
connect mgt_clk_spine_top__mgt_clk_ctm2_gpp_local_clk_27/A -net mgt_clk_spine_top_mirror_L3_inv2_Y
connect mgt_clk_spine_top__mgt_clk_ctm2_gpp_local_clk_27/Y -net mgt_clk_ctm2_gpp_local_clk_27

# mgt_clk_hor2__mgt_clk_ctm2_eyp1_local_clk_28  lower-left (30, 8767.092) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor2__mgt_clk_ctm2_eyp1_local_clk_28
place_inst mgt_clk_hor2__mgt_clk_ctm2_eyp1_local_clk_28 30 8767.092 MY
set_db inst:mgt_clk_hor2__mgt_clk_ctm2_eyp1_local_clk_28 .place_status fixed
connect mgt_clk_hor2__mgt_clk_ctm2_eyp1_local_clk_28/A -net mgt_clk_hor2_mirror_L3_inv1_Y
connect mgt_clk_hor2__mgt_clk_ctm2_eyp1_local_clk_28/Y -net mgt_clk_ctm2_eyp1_local_clk_28

# mgt_clk_hor5__mgt_clk_ctm2_eyp0_local_clk_29  lower-left (70.98, 903.252) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor5__mgt_clk_ctm2_eyp0_local_clk_29
place_inst mgt_clk_hor5__mgt_clk_ctm2_eyp0_local_clk_29 70.98 903.252 MY
set_db inst:mgt_clk_hor5__mgt_clk_ctm2_eyp0_local_clk_29 .place_status fixed
connect mgt_clk_hor5__mgt_clk_ctm2_eyp0_local_clk_29/A -net mgt_clk_hor5_mirror_L3_inv1_Y
connect mgt_clk_hor5__mgt_clk_ctm2_eyp0_local_clk_29/Y -net mgt_clk_ctm2_eyp0_local_clk_29

# mgt_clk_hor5__mgt_clk_ctm2_eyp0_clk_out_30_clock  lower-left (81.12, 903.252) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor5__mgt_clk_ctm2_eyp0_clk_out_30_clock
place_inst mgt_clk_hor5__mgt_clk_ctm2_eyp0_clk_out_30_clock 81.12 903.252 MY
set_db inst:mgt_clk_hor5__mgt_clk_ctm2_eyp0_clk_out_30_clock .place_status fixed
connect mgt_clk_hor5__mgt_clk_ctm2_eyp0_clk_out_30_clock/A -net mgt_clk_hor5_mirror_L3_inv1_Y
connect mgt_clk_hor5__mgt_clk_ctm2_eyp0_clk_out_30_clock/Y -net mgt_clk_ctm2_eyp0_clk_out_30_clock

# mgt_clk_spine_top__mgt_clk_ctm2_dmu_local_clk_30  lower-left (5652.24, 12861.826) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_top__mgt_clk_ctm2_dmu_local_clk_30
place_inst mgt_clk_spine_top__mgt_clk_ctm2_dmu_local_clk_30 5652.24 12861.826 MX
set_db inst:mgt_clk_spine_top__mgt_clk_ctm2_dmu_local_clk_30 .place_status fixed
connect mgt_clk_spine_top__mgt_clk_ctm2_dmu_local_clk_30/A -net mgt_clk_spine_top_L3_inv1_Y
connect mgt_clk_spine_top__mgt_clk_ctm2_dmu_local_clk_30/Y -net mgt_clk_ctm2_dmu_local_clk_30

# mgt_clk_hor3__mgt_clk_ctm2_app_local_clk_31  lower-left (2809.02, 6215.916) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_hor3__mgt_clk_ctm2_app_local_clk_31
place_inst mgt_clk_hor3__mgt_clk_ctm2_app_local_clk_31 2809.02 6215.916 R0
set_db inst:mgt_clk_hor3__mgt_clk_ctm2_app_local_clk_31 .place_status fixed
connect mgt_clk_hor3__mgt_clk_ctm2_app_local_clk_31/A -net mgt_clk_hor3_L3_inv2_Y
connect mgt_clk_hor3__mgt_clk_ctm2_app_local_clk_31/Y -net mgt_clk_ctm2_app_local_clk_31

# mgt_clk_spine_bot__mgt_clk_ctm2_upa_local_clk_15  lower-left (5671.02, 5562.882) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_bot__mgt_clk_ctm2_upa_local_clk_15
place_inst mgt_clk_spine_bot__mgt_clk_ctm2_upa_local_clk_15 5671.02 5562.882 MX
set_db inst:mgt_clk_spine_bot__mgt_clk_ctm2_upa_local_clk_15 .place_status fixed
connect mgt_clk_spine_bot__mgt_clk_ctm2_upa_local_clk_15/A -net mgt_clk_spine_bot_L3_inv1_Y
connect mgt_clk_spine_bot__mgt_clk_ctm2_upa_local_clk_15/Y -net mgt_clk_ctm2_upa_local_clk_15

# mgt_clk_spine_bot__mgt_clk_ctm2_tlq_local_clk_18  lower-left (5572.02, 517.172) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_bot__mgt_clk_ctm2_tlq_local_clk_18
place_inst mgt_clk_spine_bot__mgt_clk_ctm2_tlq_local_clk_18 5572.02 517.172 R0
set_db inst:mgt_clk_spine_bot__mgt_clk_ctm2_tlq_local_clk_18 .place_status fixed
connect mgt_clk_spine_bot__mgt_clk_ctm2_tlq_local_clk_18/A -net mgt_clk_spine_bot_mirror_L3_inv1_Y
connect mgt_clk_spine_bot__mgt_clk_ctm2_tlq_local_clk_18/Y -net mgt_clk_ctm2_tlq_local_clk_18

# mgt_clk_spine_top__mgt_clk_ctm2_ione_local_clk_26  lower-left (5649, 13662.942) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_clk_spine_top__mgt_clk_ctm2_ione_local_clk_26
place_inst mgt_clk_spine_top__mgt_clk_ctm2_ione_local_clk_26 5649 13662.942 MX
set_db inst:mgt_clk_spine_top__mgt_clk_ctm2_ione_local_clk_26 .place_status fixed
connect mgt_clk_spine_top__mgt_clk_ctm2_ione_local_clk_26/A -net mgt_clk_spine_top_L3_inv1_Y
connect mgt_clk_spine_top__mgt_clk_ctm2_ione_local_clk_26/Y -net mgt_clk_ctm2_ione_local_clk_26

# soc_clk_top__soc_clk_ctm4_upb_local_clk_14  lower-left (5673, 8391.172) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_top__soc_clk_ctm4_upb_local_clk_14
place_inst soc_clk_top__soc_clk_ctm4_upb_local_clk_14 5673 8391.172 R0
set_db inst:soc_clk_top__soc_clk_ctm4_upb_local_clk_14 .place_status fixed
connect soc_clk_top__soc_clk_ctm4_upb_local_clk_14/A -net soc_clk_top_mirror_L3_inv1_Y
connect soc_clk_top__soc_clk_ctm4_upb_local_clk_14/Y -net soc_clk_ctm4_upb_local_clk_14

# soc_clk_bot__soc_clk_ctm4_upa_local_clk_15  lower-left (5634, 5531.894) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_bot__soc_clk_ctm4_upa_local_clk_15
place_inst soc_clk_bot__soc_clk_ctm4_upa_local_clk_15 5634 5531.894 MX
set_db inst:soc_clk_bot__soc_clk_ctm4_upa_local_clk_15 .place_status fixed
connect soc_clk_bot__soc_clk_ctm4_upa_local_clk_15/A -net soc_clk_bot_L3_inv1_Y
connect soc_clk_bot__soc_clk_ctm4_upa_local_clk_15/Y -net soc_clk_ctm4_upa_local_clk_15

# soc_clk_hor3__soc_clk_ctm4_txp1_local_clk_16  lower-left (2076, 6198.136) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor3__soc_clk_ctm4_txp1_local_clk_16
place_inst soc_clk_hor3__soc_clk_ctm4_txp1_local_clk_16 2076 6198.136 MY
set_db inst:soc_clk_hor3__soc_clk_ctm4_txp1_local_clk_16 .place_status fixed
connect soc_clk_hor3__soc_clk_ctm4_txp1_local_clk_16/A -net soc_clk_hor3_mirror_L3_inv2_Y
connect soc_clk_hor3__soc_clk_ctm4_txp1_local_clk_16/Y -net soc_clk_ctm4_txp1_local_clk_16

# soc_clk_hor4__soc_clk_ctm4_txp0_local_clk_17  lower-left (2083.32, 3420.392) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor4__soc_clk_ctm4_txp0_local_clk_17
place_inst soc_clk_hor4__soc_clk_ctm4_txp0_local_clk_17 2083.32 3420.392 MY
set_db inst:soc_clk_hor4__soc_clk_ctm4_txp0_local_clk_17 .place_status fixed
connect soc_clk_hor4__soc_clk_ctm4_txp0_local_clk_17/A -net soc_clk_hor4_mirror_L3_inv2_Y
connect soc_clk_hor4__soc_clk_ctm4_txp0_local_clk_17/Y -net soc_clk_ctm4_txp0_local_clk_17

# soc_clk_bot__soc_clk_ctm4_tlq_local_clk_18  lower-left (5549.7, 461.292) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_bot__soc_clk_ctm4_tlq_local_clk_18
place_inst soc_clk_bot__soc_clk_ctm4_tlq_local_clk_18 5549.7 461.292 R0
set_db inst:soc_clk_bot__soc_clk_ctm4_tlq_local_clk_18 .place_status fixed
connect soc_clk_bot__soc_clk_ctm4_tlq_local_clk_18/A -net soc_clk_bot_mirror_L3_inv1_Y
connect soc_clk_bot__soc_clk_ctm4_tlq_local_clk_18/Y -net soc_clk_ctm4_tlq_local_clk_18

# soc_clk_hor1__soc_clk_ctm4_tlp_local_clk_19  lower-left (2219.46, 10055.38) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor1__soc_clk_ctm4_tlp_local_clk_19
place_inst soc_clk_hor1__soc_clk_ctm4_tlp_local_clk_19 2219.46 10055.38 MY
set_db inst:soc_clk_hor1__soc_clk_ctm4_tlp_local_clk_19 .place_status fixed
connect soc_clk_hor1__soc_clk_ctm4_tlp_local_clk_19/A -net soc_clk_hor1_mirror_L3_inv2_Y
connect soc_clk_hor1__soc_clk_ctm4_tlp_local_clk_19/Y -net soc_clk_ctm4_tlp_local_clk_19

# soc_clk_hor1__soc_clk_ctm4_tlp_clk_out_31_clock  lower-left (15.42, 10047.252) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor1__soc_clk_ctm4_tlp_clk_out_31_clock
place_inst soc_clk_hor1__soc_clk_ctm4_tlp_clk_out_31_clock 15.42 10047.252 MY
set_db inst:soc_clk_hor1__soc_clk_ctm4_tlp_clk_out_31_clock .place_status fixed
connect soc_clk_hor1__soc_clk_ctm4_tlp_clk_out_31_clock/A -net soc_clk_hor1_mirror_L3_inv1_Y
connect soc_clk_hor1__soc_clk_ctm4_tlp_clk_out_31_clock/Y -net soc_clk_ctm4_tlp_clk_out_31_clock

# soc_clk_hor4__soc_clk_ctm4_scp_local_clk_20  lower-left (15.18, 3411.248) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor4__soc_clk_ctm4_scp_local_clk_20
place_inst soc_clk_hor4__soc_clk_ctm4_scp_local_clk_20 15.18 3411.248 MY
set_db inst:soc_clk_hor4__soc_clk_ctm4_scp_local_clk_20 .place_status fixed
connect soc_clk_hor4__soc_clk_ctm4_scp_local_clk_20/A -net soc_clk_hor4_mirror_L3_inv1_Y
connect soc_clk_hor4__soc_clk_ctm4_scp_local_clk_20/Y -net soc_clk_ctm4_scp_local_clk_20

# soc_clk_hor4__soc_clk_ctm4_scp_clk_out_29_clock  lower-left (23.58, 3418.868) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor4__soc_clk_ctm4_scp_clk_out_29_clock
place_inst soc_clk_hor4__soc_clk_ctm4_scp_clk_out_29_clock 23.58 3418.868 MY
set_db inst:soc_clk_hor4__soc_clk_ctm4_scp_clk_out_29_clock .place_status fixed
connect soc_clk_hor4__soc_clk_ctm4_scp_clk_out_29_clock/A -net soc_clk_hor4_mirror_L3_inv1_Y
connect soc_clk_hor4__soc_clk_ctm4_scp_clk_out_29_clock/Y -net soc_clk_ctm4_scp_clk_out_29_clock

# soc_clk_hor2__soc_clk_ctm4_llq3_local_clk_21  lower-left (2814.84, 8743.216) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor2__soc_clk_ctm4_llq3_local_clk_21
place_inst soc_clk_hor2__soc_clk_ctm4_llq3_local_clk_21 2814.84 8743.216 R0
set_db inst:soc_clk_hor2__soc_clk_ctm4_llq3_local_clk_21 .place_status fixed
connect soc_clk_hor2__soc_clk_ctm4_llq3_local_clk_21/A -net soc_clk_hor2_L3_inv2_Y
connect soc_clk_hor2__soc_clk_ctm4_llq3_local_clk_21/Y -net soc_clk_ctm4_llq3_local_clk_21

# soc_clk_hor5__soc_clk_ctm4_llq1_local_clk_22  lower-left (2811.6, 874.804) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor5__soc_clk_ctm4_llq1_local_clk_22
place_inst soc_clk_hor5__soc_clk_ctm4_llq1_local_clk_22 2811.6 874.804 R0
set_db inst:soc_clk_hor5__soc_clk_ctm4_llq1_local_clk_22 .place_status fixed
connect soc_clk_hor5__soc_clk_ctm4_llq1_local_clk_22/A -net soc_clk_hor5_L3_inv2_Y
connect soc_clk_hor5__soc_clk_ctm4_llq1_local_clk_22/Y -net soc_clk_ctm4_llq1_local_clk_22

# soc_clk_hor2__soc_clk_ctm4_llp2_local_clk_23  lower-left (1609.92, 8743.216) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor2__soc_clk_ctm4_llp2_local_clk_23
place_inst soc_clk_hor2__soc_clk_ctm4_llp2_local_clk_23 1609.92 8743.216 MY
set_db inst:soc_clk_hor2__soc_clk_ctm4_llp2_local_clk_23 .place_status fixed
connect soc_clk_hor2__soc_clk_ctm4_llp2_local_clk_23/A -net soc_clk_hor2_mirror_L3_inv2_Y
connect soc_clk_hor2__soc_clk_ctm4_llp2_local_clk_23/Y -net soc_clk_ctm4_llp2_local_clk_23

# soc_clk_hor5__soc_clk_ctm4_llp0_local_clk_24  lower-left (1611.12, 874.804) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor5__soc_clk_ctm4_llp0_local_clk_24
place_inst soc_clk_hor5__soc_clk_ctm4_llp0_local_clk_24 1611.12 874.804 MY
set_db inst:soc_clk_hor5__soc_clk_ctm4_llp0_local_clk_24 .place_status fixed
connect soc_clk_hor5__soc_clk_ctm4_llp0_local_clk_24/A -net soc_clk_hor5_mirror_L3_inv2_Y
connect soc_clk_hor5__soc_clk_ctm4_llp0_local_clk_24/Y -net soc_clk_ctm4_llp0_local_clk_24

# soc_clk_top__soc_clk_ctm4_ione_local_clk_26  lower-left (5632.38, 13695.962) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_top__soc_clk_ctm4_ione_local_clk_26
place_inst soc_clk_top__soc_clk_ctm4_ione_local_clk_26 5632.38 13695.962 MX
set_db inst:soc_clk_top__soc_clk_ctm4_ione_local_clk_26 .place_status fixed
connect soc_clk_top__soc_clk_ctm4_ione_local_clk_26/A -net soc_clk_top_L3_inv1_Y
connect soc_clk_top__soc_clk_ctm4_ione_local_clk_26/Y -net soc_clk_ctm4_ione_local_clk_26

# soc_clk_top__soc_clk_ctm4_gpp_local_clk_27  lower-left (5650.38, 10191.27) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_top__soc_clk_ctm4_gpp_local_clk_27
place_inst soc_clk_top__soc_clk_ctm4_gpp_local_clk_27 5650.38 10191.27 MX
set_db inst:soc_clk_top__soc_clk_ctm4_gpp_local_clk_27 .place_status fixed
connect soc_clk_top__soc_clk_ctm4_gpp_local_clk_27/A -net soc_clk_top_mirror_L3_inv2_Y
connect soc_clk_top__soc_clk_ctm4_gpp_local_clk_27/Y -net soc_clk_ctm4_gpp_local_clk_27

# soc_clk_hor2__soc_clk_ctm4_eyp1_local_clk_28  lower-left (33.06, 8733.056) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor2__soc_clk_ctm4_eyp1_local_clk_28
place_inst soc_clk_hor2__soc_clk_ctm4_eyp1_local_clk_28 33.06 8733.056 MY
set_db inst:soc_clk_hor2__soc_clk_ctm4_eyp1_local_clk_28 .place_status fixed
connect soc_clk_hor2__soc_clk_ctm4_eyp1_local_clk_28/A -net soc_clk_hor2_mirror_L3_inv1_Y
connect soc_clk_hor2__soc_clk_ctm4_eyp1_local_clk_28/Y -net soc_clk_ctm4_eyp1_local_clk_28

# soc_clk_hor5__soc_clk_ctm4_eyp0_local_clk_29  lower-left (69.42, 866.676) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor5__soc_clk_ctm4_eyp0_local_clk_29
place_inst soc_clk_hor5__soc_clk_ctm4_eyp0_local_clk_29 69.42 866.676 MY
set_db inst:soc_clk_hor5__soc_clk_ctm4_eyp0_local_clk_29 .place_status fixed
connect soc_clk_hor5__soc_clk_ctm4_eyp0_local_clk_29/A -net soc_clk_hor5_mirror_L3_inv1_Y
connect soc_clk_hor5__soc_clk_ctm4_eyp0_local_clk_29/Y -net soc_clk_ctm4_eyp0_local_clk_29

# soc_clk_hor5__soc_clk_ctm4_eyp0_clk_out_30_clock  lower-left (83.1, 868.708) um, FN
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor5__soc_clk_ctm4_eyp0_clk_out_30_clock
place_inst soc_clk_hor5__soc_clk_ctm4_eyp0_clk_out_30_clock 83.1 868.708 MY
set_db inst:soc_clk_hor5__soc_clk_ctm4_eyp0_clk_out_30_clock .place_status fixed
connect soc_clk_hor5__soc_clk_ctm4_eyp0_clk_out_30_clock/A -net soc_clk_hor5_mirror_L3_inv1_Y
connect soc_clk_hor5__soc_clk_ctm4_eyp0_clk_out_30_clock/Y -net soc_clk_ctm4_eyp0_clk_out_30_clock

# soc_clk_top__soc_clk_ctm4_dmu_local_clk_30  lower-left (5641.92, 12810.518) um, FS
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_top__soc_clk_ctm4_dmu_local_clk_30
place_inst soc_clk_top__soc_clk_ctm4_dmu_local_clk_30 5641.92 12810.518 MX
set_db inst:soc_clk_top__soc_clk_ctm4_dmu_local_clk_30 .place_status fixed
connect soc_clk_top__soc_clk_ctm4_dmu_local_clk_30/A -net soc_clk_top_L3_inv1_Y
connect soc_clk_top__soc_clk_ctm4_dmu_local_clk_30/Y -net soc_clk_ctm4_dmu_local_clk_30

# soc_clk_hor3__soc_clk_ctm4_app_local_clk_31  lower-left (2832.42, 6198.136) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_hor3__soc_clk_ctm4_app_local_clk_31
place_inst soc_clk_hor3__soc_clk_ctm4_app_local_clk_31 2832.42 6198.136 R0
set_db inst:soc_clk_hor3__soc_clk_ctm4_app_local_clk_31 .place_status fixed
connect soc_clk_hor3__soc_clk_ctm4_app_local_clk_31/A -net soc_clk_hor3_L3_inv2_Y
connect soc_clk_hor3__soc_clk_ctm4_app_local_clk_31/Y -net soc_clk_ctm4_app_local_clk_31

# soc_clk_bot__soc_clk_ctm4_iose_local_clk_25  lower-left (5541.96, 382.552) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name soc_clk_bot__soc_clk_ctm4_iose_local_clk_25
place_inst soc_clk_bot__soc_clk_ctm4_iose_local_clk_25 5541.96 382.552 R0
set_db inst:soc_clk_bot__soc_clk_ctm4_iose_local_clk_25 .place_status fixed
connect soc_clk_bot__soc_clk_ctm4_iose_local_clk_25/A -net soc_clk_bot_mirror_L3_inv1_Y
connect soc_clk_bot__soc_clk_ctm4_iose_local_clk_25/Y -net soc_clk_ctm4_iose_local_clk_25

# soc_clk_ione_ctm4_clk_out_31_4_clock_buf_1_eco_1  lower-left (5665.2, 13687.58) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D48_N_S7P94TSL_C60L04 -name soc_clk_ione_ctm4_clk_out_31_4_clock_buf_1_eco_1
place_inst soc_clk_ione_ctm4_clk_out_31_4_clock_buf_1_eco_1 5665.2 13687.58 R0
set_db inst:soc_clk_ione_ctm4_clk_out_31_4_clock_buf_1_eco_1 .place_status fixed
connect soc_clk_ione_ctm4_clk_out_31_4_clock_buf_1_eco_1/A -net soc_clk_ione_ctm4_clk_out_31_4_clock
connect soc_clk_ione_ctm4_clk_out_31_4_clock_buf_1_eco_1/Y -net soc_clk_ione_ctm4_clk_out_31_4_clock_buf_1_eco_1_Y

# mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_1_eco_1  lower-left (5696.88, 13664.212) um, N
create_inst -cell INV12M3Mx2Fx7Dx_D48_N_S7P94TSL_C60L04 -name mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_1_eco_1
place_inst mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_1_eco_1 5696.88 13664.212 R0
set_db inst:mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_1_eco_1 .place_status fixed
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_1_eco_1/A -net mgt_clk_ione_ctm2_clk_out_31_2_clock
connect mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_1_eco_1/Y -net mgt_clk_ione_ctm2_clk_out_31_2_clock_buf_1_eco_1_Y

set_db timing_enable_simultaneous_setup_hold_mode true
