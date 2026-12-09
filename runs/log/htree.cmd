# htree_builder 
# started 2026-12-08 11:52:39 in /proj/work/ramapriya/scripts/repo/tsi_rcg_scripts/python/htree_version4/runs
source run_final.tcl 
write_db dbs/dec_12.db
gui_show 
source completed_spines/soc_hor1.dump
set full_route_net [connect_spine -from soc_clk_spine_ver_main -to soc_clk_hor1_fwd_clk_soc_clk_hor1/A]
route_pin -inst [get_db $full_route_net .inst.name ] -spec_name vertical_routing
route_net -eco -net [get_db $full_route_net .net.name ] -rule rule1 -shield -shield_nets {VDD_SOC, VSS}
load_full_dump -name soc_clk_hor2 -dump_file completed_spines/soc_hor1.dump -y_shift -1313
set full_route_net [connect_spine -from soc_clk_spine_ver_main -to soc_clk_hor2_fwd_clk_soc_clk_hor2/A]
route_pin -inst [get_db $full_route_net .inst.name ] -spec_name vertical_routing
route_net -eco -net [get_db $full_route_net .net.name ] -rule rule1 -shield -shield_nets {VDD_SOC, VSS}
load_full_dump -name soc_clk_hor3 -dump_file completed_spines/soc_hor1.dump -y_shift -3857
set full_route_net [get_db [connect_spine -from soc_clk_spine_ver_main -to soc_clk_hor3_fwd_clk_soc_clk_hor3/A] .net.name]
puts $full_route_net
get_db $full_route_net
get_db inst $full_route_net
get_db insts $full_route_net
get_Db insts soc_clk_spine_ver_main_L4_inv4_Y
get_db insts soc_clk_spine_ver_main_L4_inv4_Y
puts $full_route_net
get_db nets soc_clk_spine_ver_main_L4_inv4_Y
exit
# ended 2026-12-08 11:59:30
