#read_tech -file ../tech.new.lef
read_tech -file ../ln04lpp_tech_18M_3Mx_2Fx_7Dx_2Hx_2Gx_2Iz_LB_3MIM.big.die.lef -min_layer D12 -max_layer IB
read_lef -file ../ln04lpp_sc_s7p94t_cdk12m3mx2fx7dx_slvt_c60l04.lef 
read_spine_spec -file ./custom_spine.yaml
read_def -file cf999.def
# Tracks are 0.72 apart; rule1 wires are 0.72 wide with 0.72 spacing, so the
# power (shield) tracks sit 2 tracks (1.44) from each signal track, NA between.
assign_track_for_route -layer IA -net {VDD_SOC NA - NA VSS NA - NA}
assign_track_for_route -layer IB -net {VDD_SOC NA - NA VSS NA - NA}
create_route_rule -name rule1 -layer {IA IB} -width 0.72 -spacing 0.72
read_pin_spec -file pin_routing_spec.yaml 
# route_pin needs instances: it runs after create_spine below
#route_pin -spec pin_routing_spec.yaml
#create_inst -ref_cell INV12M3Mx2Fx7Dx_D112_N_S7P94TSL_C60L04 -location {5622.772 10066.7}
#create_spine -name mgt_clk -spec_name custom_spine_4000 -location {0 0} -ref_cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -validate -show




### create mgt clock main spine
#
create_spine -name mgt_clk_spine_ver_main -spec_name custom_spine_4000 -location {5697 10066.7}  -ref_cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -build -build_direction {-x} -mirror
move_spine_to_boundary -spine mgt_clk_spine_ver_main -clearance {0 0 0 10} -moves {head bottom down 2075.14 left 87.84 down 3381.12 up 1008 down 201.6 up 201.6 down 103.68}

create_spine -name mgt_clk_spine_bot -spec_name custom_spine_v5p2 -location {5681 10066.7}  -ref_cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -build -build_direction {-x} -mirror
move_spine_to_boundary -spine mgt_clk_spine_bot -clearance {0 0 0 18} -moves {head bottom down 4064.38 left 92 down 3035.52}
move_obj [get_db spine mgt_clk_spine_bot ] -direction +y -distance 10 -legal

create_spine -name mgt_clk_spine_top -spec_name custom_spine_v5p2 -location {5681 10066.7}  -ref_cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -build -build_direction {-x} -mirror
move_spine_to_boundary -spine mgt_clk_spine_top -clearance {0 0 0 18} -moves {head top up 195.06}
move_spine_to_boundary -spine mgt_clk_spine_top -clearance {0 0 0 18} -moves {head top up 783.36}


set_place_constraint -ref_name INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -space_x 7 -space_y 5
legalize_placement -inst [get_db insts mgt_clk_spine*]

route_pin -inst [get_db [get_db insts mgt_clk_spine*] .name] -spec_name vertical_routing
route_net -net [get_db [get_db nets mgt_clk_spine*] .name] -rule rule1 -shield

route_track -compact -net [get_db [get_db nets mgt_clk_spine*] .name ] -rule rule1 -shield -shield_nets {VDD_SOC VSS}
route_final_stub -stub [get_db [get_db stub mgt_clk_spine*] .name] -rule rule1 -shield
insert_vias -bottom_layer D12 -top_layer H2


set_place_constraint -ref_name INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -space_x 7 -space_y 5
legalize_placement -inst [get_db insts]

connect_pin -from [get_db ports mgt_clk_ione_ctm2_clk_out_31_2_clock] -to [get_db [get_db spine mgt_clk_spine_ver_main] .spine_input] -disconnect
route_net -net [get_db net:mgt_clk_ione_ctm2_clk_out_31_2_clock] -rule rule1 -shield -shield_nets {VDD_SOC, VSS}
add_buffer_on_net -net mgt_clk_ione_ctm2_clk_out_31_2_clock -ref_cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -first_distance 100 -distance 1200 -spec_name vertical_routing

set_place_constraint -ref_name INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -space_x 7 -space_y 5
legalize_placement -inst [get_db insts]



set mgt_clk_spine_fwd_clk_inst [connect_spine -from [get_db [get_db stubs] -if {.net.name == mgt_clk_spine_ver_main_mirror_L4_inv1_Y}] -to [get_db spine mgt_clk_spine_bot] -ref_cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name mgt_spine_connect_bot -location {5590 909}]

set_place_constraint -ref_name INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -space_x 7 -space_y 5

legalize_placement -inst [get_db insts]

route_pin -inst [lindex $mgt_clk_spine_fwd_clk_inst 0] -spec_name vertical_routing
create_route_guide -area {5492.0525 -25.845 5625.58475 3088.47175} -net [get_db [get_db [get_db insts [lindex $mgt_clk_spine_fwd_clk_inst 0]]  .pins -if {.direction == out}] .net.name]
route_net -net [get_db [get_db [get_db insts [lindex $mgt_clk_spine_fwd_clk_inst 0]] .pins -if {.direction == out}] .net.name] -rule rule1 -shield -shield_nets {VDD_SOC, VSS} -min_routing_distance 2973 -max_routing_distance 2980
route_net -net [get_db [get_db [get_db insts [lindex $mgt_clk_spine_fwd_clk_inst 0]] .pins -if {.direction == in}] .net.name] -rule rule1 -shield -shield_nets {VDD_SOC, VSS} -force

add_buffer_on_net -net [get_db [get_db [get_db insts [lindex $mgt_clk_spine_fwd_clk_inst 0]] .pins -if {.direction == out}] .net.name] -ref_cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -buffer_count 1 -spread -name mgt_spine_connect_bot_mid_buffer -spec_name vertical_routing


set mgt_clk_spine_fwd_clk_inst [connect_spine -from [get_db [get_db stubs] -if {.net.name == mgt_clk_spine_ver_main_L4_inv1_Y}]  -to [get_db spine mgt_clk_spine_top] -ref_cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name spine_connect_top -name mgt_spine_connect_top -location {5681 10443}]

set_place_constraint -ref_name INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -space_x 7 -space_y 5

legalize_placement -inst [get_db insts]

route_pin -inst [lindex $mgt_clk_spine_fwd_clk_inst 0] -spec_name vertical_routing
create_route_guide -area {5579.555 9754.25775 5738.97075 14197.97475} -net [get_db [get_db [get_db insts [lindex $mgt_clk_spine_fwd_clk_inst 0]]  .pins -if {.direction == out}] .net.name]
route_net -net [get_db [get_db [get_db insts [lindex $mgt_clk_spine_fwd_clk_inst 0]] .pins -if {.direction == out}] .net.name] -rule rule1 -shield -shield_nets {VDD_SOC, VSS} -min_routing_distance 2973 -max_routing_distance 2980
route_net -net [get_db [get_db [get_db insts [lindex $mgt_clk_spine_fwd_clk_inst 0]] .pins -if {.direction == in}] .net.name] -rule rule1 -shield -shield_nets {VDD_SOC, VSS} -force

add_buffer_on_net -net [get_db [get_db [get_db insts [lindex $mgt_clk_spine_fwd_clk_inst 0]] .pins -if {.direction == out}] .net.name] -ref_cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -buffer_count 1 -spread -name mgt_spine_connect_top_mid_buffer -spec_name vertical_routing




####### soc spine implementation


copy_obj -from [get_db spine mgt_clk_spine_ver_main] -name soc_clk_spine_ver_main -x_shift -35 -y_shift 0
move_obj [get_db spine soc_clk_spine_ver_main ] -direction +y -distance 35 -legal

copy_obj -from [get_db spine mgt_clk_spine_bot] -name soc_clk_bot -x_shift -35 -y_shift 0
move_obj [get_db spine soc_clk_bot] -direction +y -distance 35 -legal

copy_obj -from [get_db spine mgt_clk_spine_top ] -name soc_clk_top -x_shift -35 -y_shift 0
move_obj [get_db spine soc_clk_top ] -direction +y -distance 35 -legal



connect_pin -from [get_db ports soc_clk_ione_ctm4_clk_out_31_4_clock] -to [get_db [get_db spine soc_clk_spine_ver_main] .spine_input] -disconnect
route_net -net [get_db net:soc_clk_ione_ctm4_clk_out_31_4_clock ] -rule rule1 -shield -shield_nets {VDD_SOC, VSS}
add_buffer_on_net -net soc_clk_ione_ctm4_clk_out_31_4_clock -ref_cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -first_distance 100 -distance 1200 -spec_name vertical_routing



set mgt_clk_spine_fwd_clk_inst [connect_spine -from [get_db [get_db stubs] -if {.net.name == soc_clk_spine_ver_main_mirror_L4_inv1_Y}] -to [get_db spine soc_clk_bot] -source_spine_stub_distance 5 -ref_cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name spine_connect_bot]

set_place_constraint -ref_name INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -space_x 7 -space_y 5

legalize_placement -inst [get_db insts]

route_pin -inst [lindex $mgt_clk_spine_fwd_clk_inst 0] -spec_name vertical_routing
route_net -net [get_db [get_db [get_db insts [lindex $mgt_clk_spine_fwd_clk_inst 0]] .pins -if {.direction == out}] .net.name] -rule rule1 -shield -shield_nets {VDD_SOC, VSS} -min_routing_distance 2973 -max_routing_distance 2980
route_net -net [get_db [get_db [get_db insts [lindex $mgt_clk_spine_fwd_clk_inst 0]] .pins -if {.direction == in}] .net.name] -rule rule1 -shield -shield_nets {VDD_SOC, VSS} -force

add_buffer_on_net -net [get_db [get_db [get_db insts [lindex $mgt_clk_spine_fwd_clk_inst 0]] .pins -if {.direction == out}] .net.name] -ref_cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -buffer_count 1 -spread -name mid_buffer -spec_name vertical_routing


set mgt_clk_spine_fwd_clk_inst [connect_spine -from [get_db spine soc_clk_spine_ver_main] -to [get_db spine soc_clk_top] -source_spine_stub_distance 5 -ref_cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name spine_connect_top]

set_place_constraint -ref_name INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -space_x 7 -space_y 5

legalize_placement -inst [get_db insts]

route_pin -inst [lindex $mgt_clk_spine_fwd_clk_inst 0] -spec_name vertical_routing
route_net -net [get_db [get_db [get_db insts [lindex $mgt_clk_spine_fwd_clk_inst 0]] .pins -if {.direction == out}] .net.name] -rule rule1 -shield -shield_nets {VDD_SOC, VSS} -min_routing_distance 2973 -max_routing_distance 2980
route_net -net [get_db [get_db [get_db insts [lindex $mgt_clk_spine_fwd_clk_inst 0]] .pins -if {.direction == in}] .net.name] -rule rule1 -shield -shield_nets {VDD_SOC, VSS}  -force

add_buffer_on_net -net [get_db [get_db [get_db insts [lindex $mgt_clk_spine_fwd_clk_inst 0]] .pins -if {.direction == out}] .net.name] -ref_cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -buffer_count 1 -spread -name mid_buffer -spec_name vertical_routing

#######################

set full_route_net ""

source completed_spines/hor_full_with_driver.dump
return
lappend full_route_net [get_db [connect_spine -from mgt_clk_spine_ver_main -to mgt_clk_hor1_fwd_clk_mgt_clk_hor1/A] .net.name]
route_pin -inst mgt_clk_hor1_fwd_clk_mgt_clk_hor1 -spec_name vertical_routing
route_net -eco -net mgt_clk_spine_ver_main_L4_inv1_Y -rule rule1 -shield -shield_nets {VDD_SOC, VSS}


load_full_dump -name mgt_clk_hor2 -dump_file completed_spines/hor_full_with_driver.dump -y_shift -1313
lappend full_route_net [get_db [connect_spine -from mgt_clk_spine_ver_main -to mgt_clk_hor2_fwd_clk_mgt_clk_hor2/A] .net.name]
route_pin -inst mgt_clk_hor2_fwd_clk_mgt_clk_hor2 -spec_name vertical_routing
route_net -eco -net mgt_clk_spine_ver_main_L4_inv2_Y -rule rule1 -shield -shield_nets {VDD_SOC VSS}

load_full_dump -name mgt_clk_hor3 -dump_file completed_spines/hor_full_with_driver.dump -y_shift -3857
lappend full_route_net [get_db [connect_spine -from mgt_clk_spine_ver_main -to mgt_clk_hor3_fwd_clk_mgt_clk_hor3/A] .net.name]
route_pin -inst mgt_clk_hor3_fwd_clk_mgt_clk_hor3 -spec_name vertical_routing
route_net -eco -net mgt_clk_spine_ver_main_L4_inv4_Y -rule rule1 -shield -shield_nets {VDD_SOC VSS}

load_full_dump -name mgt_clk_hor4 -dump_file completed_spines/hor_full_with_driver.dump -y_shift -6634
lappend full_route_net [get_db [connect_spine -from mgt_clk_spine_ver_main -to mgt_clk_hor4_fwd_clk_mgt_clk_hor4/A] .net.name]
route_pin -inst mgt_clk_hor4_fwd_clk_mgt_clk_hor4 -spec_name vertical_routing
route_net -eco -net mgt_clk_spine_ver_main_mirror_L4_inv3_Y -rule rule1 -shield -shield_nets {VDD_SOC VSS}

#load_full_dump -name mgt_clk_hor5 -dump_file completed_spines/hor_full_with_driver.dump -y_shift -9179
source completed_spines/mgt_clk_hor5.dump
lappend full_route_net [get_db [connect_spine -from mgt_clk_spine_ver_main -to mgt_clk_hor5_fwd_clk_mgt_clk_hor5/A] .net.name]
route_pin -inst mgt_clk_hor5_fwd_clk_mgt_clk_hor5 -spec_name vertical_routing
route_net -eco -net mgt_clk_spine_ver_main_mirror_L4_inv1_Y -rule rule1 -shield -shield_nets {VDD_SOC, VSS}


#source completed_spines/soc_hor1.dump
#route_net -net  soc_clk_hor1_fwd_clk_soc_clk_hor1_Y -rule rule1 -shield -shield_nets {VDD_SOC, VSS} -min_routing_distance 2973 -max_routing_distance 2980
#add_buffer_on_net -net soc_clk_hor1_fwd_clk_soc_clk_hor1_Y -ref_cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -buffer_count 1 -spread -name mid_buffer -spec_name horizontal_routing


return

source completed_spines/soc_hor1.dump
set full_route_net [connect_spine -from soc_clk_spine_ver_main -to soc_clk_hor1_fwd_clk_soc_clk_hor1/A]
route_pin -inst [get_db $full_route_net .inst.name ] -spec_name vertical_routing
route_net -eco -net [get_db $full_route_net .net.name ] -rule rule1 -shield -shield_nets {VDD_SOC, VSS}

### spine 2 horizontal (y = 8782)

load_full_dump -name soc_clk_hor2 -dump_file completed_spines/soc_hor1.dump -y_shift -1313
set full_route_net [connect_spine -from soc_clk_spine_ver_main -to soc_clk_hor2_fwd_clk_soc_clk_hor2/A]
route_pin -inst [get_db $full_route_net .inst.name ] -spec_name vertical_routing
route_net -eco -net [get_db $full_route_net .net.name ] -rule rule1 -shield -shield_nets {VDD_SOC, VSS}

### spine3 hor socclk

load_full_dump -name soc_clk_hor3 -dump_file completed_spines/soc_hor1.dump -y_shift -3857
set full_route_net [connect_spine -from soc_clk_spine_ver_main -to soc_clk_hor3_fwd_clk_soc_clk_hor3/A]
route_pin -inst [get_db $full_route_net .inst.name ] -spec_name vertical_routing
route_net -eco -net [get_db $full_route_net .net.name ] -rule rule1 -shield -shield_nets {VDD_SOC, VSS}


### spine4 hor socclk


source completed_spines/soc_hor4.dump
set full_route_net [connect_spine -from soc_clk_spine_ver_main -to soc_clk_hor4_fwd_clk_soc_clk_hor4/A] 
route_pin -inst [get_db $full_route_net .inst.name ] -spec_name vertical_routing
route_net -eco -net [get_db $full_route_net .net.name ] -rule rule1 -shield -shield_nets {VDD_SOC, VSS}



### spine5 hor socclk


source completed_spines/soc_hor5.dump
#load_full_dump -name soc_clk_hor5 -dump_file completed_spines/soc_hor1.dump -y_shift -9179
set full_route_net  [connect_spine -from soc_clk_spine_ver_main -to soc_clk_hor5_fwd_clk_soc_clk_hor5/A]

move_obj -direction down -distance 16 -legal -pin_routes spine_connect_bot_soc_clk_bot
move_obj -direction left -distance 1.2 -legal -pin_routes soc_clk_hor5_fwd_clk_soc_clk_hor5
delete_route -nets soc_clk_hor5_fwd_clk_soc_clk_hor5_Y 
route_net -net soc_clk_spine_ver_main_mirror_L4_inv1_Y -rule rule1 -force -shield -shield_nets {VDD_SOC VSS}
route_net -net spine_connect_bot_soc_clk_bot_Y -rule rule1 -shield -shield_nets {VDD_SOC VSS}
route_net -net soc_clk_hor5_fwd_clk_soc_clk_hor5_Y -rule rule1 -shield -shield_nets {VDD_SOC VSS} -min_routing_distance 2973 -max_routing_distance 2980


### spine 3 horizontal (y = 6238)

                                                                                                      
route_pin -inst mgt_clk_hor3_mid_buffer_3 -spec_name horizontal_routing                             
route_net -net mgt_clk_hor1_fwd_clk_mgt_clk_hor1_Y -rule rule1 -shield -shield_nets {VDD_SOC VSS}   
route_net -net mgt_clk_hor3_fwd_clk_mgt_clk_hor3_Y -rule rule1 -shield -shield_nets {VDD_SOC VSS}   
route_net -net mgt_clk_hor4_fwd_clk_mgt_clk_hor4_Y -rule rule1 -shield -shield_nets {VDD_SOC VSS}   
move_obj -direction right -distance 9.3 -legal -pin_routes mgt_clk_hor5_fwd_clk_mgt_clk_hor5        
delete_route -nets mgt_clk_hor5_fwd_clk_mgt_clk_hor5_Y                                              
route_net -net mgt_clk_spine_ver_main_mirror_L4_inv1_Y -rule rule1 -force                           
route_net -net mgt_clk_hor5_fwd_clk_mgt_clk_hor5_Y -rule rule1 -shield -shield_nets {VDD_SOC VSS}   

                                                                                                               
  route_pin -inst spine_connect_bot_soc_clk_bot_mid_buffer1 -spec_name horizontal_routing                      
  route_pin -inst {soc_clk_bot_L1_inv1 soc_clk_bot_mirror_L1_inv1}                                             
  route_net -net spine_connect_bot_soc_clk_bot_Y -rule rule1 -shield -shield_nets {VDD_SOC VSS}                
  route_net -net spine_connect_bot_soc_clk_bot_mid_buffer1_Y -rule rule1 -shield -shield_nets {VDD_SOC VSS}    
  route_net -net {soc_clk_bot_L1_inv1_Y soc_clk_bot_mirror_L1_inv1_Y} -rule rule1 -shield -shield_nets {VDD_SOC VSS} 

#create_spine -name mgt_clk_hor1 -spec_name custom_spine_h5p6 -location {2897 10066.7}  -ref_cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -build -build_direction {-y} -mirror
#create_spine -name soc_clk -spec_name custom_spine_4000 -location {5697 10066.7}  -ref_cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -build -build_direction {-x} -mirror
# cells onto the legal sites of their LEF SITE (DEF rows), before the pin routes
#move_spine_to_boundary -spine mgt_clk_clk_spine -clearance {0 0 0 10} -moves {head bottom down 57.6}
write_db dbs/spine_connection_to_port.enc -overwrite

return
#connect_spine -from [get_db spine mgt_clk_spine_ver_main] -to [get_db spine mgt_clk_spine_bot] -distance 2600  -buffer_distance 50 -ref_cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name spine_connect_bot
#connect_spine -from [get_db [get_db stubs] -if {.net.name == mgt_clk_spine_ver_main_mirror_L4_inv1_Y}] -to [get_db spine mgt_clk_spine_bot] -distance 2600  -buffer_distance 50 -ref_cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name spine_connect_bot

############################ mgt clk connect hori01
#
#
#proc connect_spine_full {from to name} {
#	puts "set from $from"
#	puts "set to $to"
#	puts "set name $name"
#set mgt_clk_spine_fwd_clk_inst [connect_spine -from [get_db spine $from] -to [get_db spine $to] -source_spine_stub_distance 5 -ref_cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name $name]
#set_place_constraint -ref_name INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -space_x 7 -space_y 5
#legalize_placement -inst [get_db insts]
#route_pin -inst [lindex $mgt_clk_spine_fwd_clk_inst 0] -spec_name horizontal_routing
#route_net -net [get_db [get_db [get_db insts [lindex $mgt_clk_spine_fwd_clk_inst 0]] .pins -if {.direction == out}] .net.name] -rule rule1 -shield -shield_nets {VDD_SOC, VSS} -min_routing_distance 2973 -max_routing_distance 2980
#route_net -net [get_db [get_db [get_db insts [lindex $mgt_clk_spine_fwd_clk_inst 0]] .pins -if {.direction == in}] .net.name] -rule rule1 -shield -shield_nets {VDD_SOC, VSS} -force
#add_buffer_on_net -net [get_db [get_db [get_db insts [lindex $mgt_clk_spine_fwd_clk_inst 0]] .pins -if {.direction == out}] .net.name] -ref_cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -buffer_count 1 -spread -name mid_buffer -spec_name horizontal_routing
#}
#
#connect_spine_full mgt_clk_spine_ver_main mgt_clk_hor1 mgt_clk_hor1_fwd_clk
#connect_spine_full mgt_clk_spine_ver_main mgt_clk_hor2 mgt_clk_hor2_fwd_clk
#connect_spine_full mgt_clk_spine_ver_main mgt_clk_hor3 mgt_clk_hor3_fwd_clk
#connect_spine_full mgt_clk_spine_ver_main mgt_clk_hor4 mgt_clk_hor4_fwd_clk
#connect_spine_full mgt_clk_spine_ver_main mgt_clk_hor5 mgt_clk_hor5_fwd_clk
#
#
#connect_spine_full soc_clk_spine_ver_main soc_clk_hor1 soc_clk_hor1_fwd_clk
#connect_spine_full soc_clk_spine_ver_main soc_clk_hor2 soc_clk_hor2_fwd_clk
#connect_spine_full soc_clk_spine_ver_main soc_clk_hor3 soc_clk_hor3_fwd_clk
#connect_spine_full soc_clk_spine_ver_main soc_clk_hor4 soc_clk_hor4_fwd_clk
#connect_spine_full soc_clk_spine_ver_main soc_clk_hor5 soc_clk_hor5_fwd_clk
#
#write_db dbs/spine_completed.db -overwrite
#
#return 
#connect_pin -from ref_clk_ione_ctm3_clk_out_31_3_clock -to {ref_clk_ctm3_eyp0_clk_out_30_clock ref_clk_ctm3_iose_local_clk_29 ref_clk_ctm3_scp_local_clk_28 ref_clk_ctm3_scp_clk_out_29_clock ref_clk_ctm3_tlp_clk_out_31_clock ref_clk_ctm3_ione_local_clk_30 ref_clk_ctm3_gpp_local_clk_31} -ref_cell INV12M3Mx2Fx7Dx_D48_N_S7P94TSL_C60L04
#
#create_buffer_tree -from ref_clk_ione_ctm3_clk_out_31_3_clock -inverter_ref INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -name buffer_tree_ref_clk -distance 700




#### connect the clock output
#mgt_clk_spine_bot_mirror_L3_inv1_Y
proc clk_output_conn {from port spec layer} {
set op_buf [connect_spine -from [get_db spine $from] -to [get_db ports $port] -ref_cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -source_spine_stub_distance 5 -name ${from}_ ]
route_pin -inst [get_db [get_db [lindex $op_buf 0]] .inst.name] -spec_name ${spec}_routing
route_net  -net [get_db [get_db [lindex $op_buf 0]] .inst.pins.net.name] -rule rule1 -shield -shield_nets {VDD_SOC, VSS} -force
#promote_port_to_layer -width 0.72 -port $port -layer $layer -snap_to_track
}

                                                                                                                   
proc clk_output_conn {from port spec layer} {                                                                    
    set op_buf [connect_spine -from [get_db spine $from] -to [get_db ports $port] -ref_cell INV12M3Mx2Fx7Dx_D96_N_S7P94TSL_C60L04 -source_spine_stub_distance 5 -name ${from}_]                              
    set buf [get_db [get_db [lindex $op_buf 0]] .inst.name]                                                        
    legalize_placement -inst $buf -strict
    route_pin -inst $buf -spec_name ${spec}_routing                                                                
    route_net -net [get_db [get_db pin:$buf/A] .net.name] -rule rule1 -shield -shield_nets {VDD_SOC VSS} -eco      
    route_net -net [get_db [get_db pin:$buf/Y] .net.name] -rule rule1                                              
    #promote_port_to_layer -width 0.72 -port $port -layer $layer -snap_to_track                                    
}                                                                                                                


clk_output_conn mgt_clk_spine_bot mgt_clk_ctm2_iose_local_clk_25 vertical IB
clk_output_conn mgt_clk_spine_top mgt_clk_ctm2_upb_local_clk_14 vertical IA
clk_output_conn mgt_clk_hor3 mgt_clk_ctm2_txp1_local_clk_16 vertical IA
clk_output_conn mgt_clk_hor4 mgt_clk_ctm2_txp0_local_clk_17 horizontal IB
clk_output_conn mgt_clk_hor1 mgt_clk_ctm2_tlp_local_clk_19 horizontal IB
clk_output_conn mgt_clk_hor1 mgt_clk_ctm2_tlp_clk_out_31_clock horizontal IA
clk_output_conn mgt_clk_hor4 mgt_clk_ctm2_scp_local_clk_20 horizontal IA
clk_output_conn mgt_clk_hor4 mgt_clk_ctm2_scp_clk_out_29_clock horizontal IA 
clk_output_conn mgt_clk_hor2 mgt_clk_ctm2_llq3_local_clk_21 horizontal IB 
clk_output_conn mgt_clk_hor5 mgt_clk_ctm2_llq1_local_clk_22 horizontal IB
clk_output_conn mgt_clk_hor2 mgt_clk_ctm2_llp2_local_clk_23 horizontal IB
clk_output_conn mgt_clk_hor5 mgt_clk_ctm2_llp0_local_clk_24 horizontal IB
clk_output_conn mgt_clk_spine_top mgt_clk_ctm2_gpp_local_clk_27 vertical IA
clk_output_conn mgt_clk_hor2 mgt_clk_ctm2_eyp1_local_clk_28 horizontal IA
clk_output_conn mgt_clk_hor5 mgt_clk_ctm2_eyp0_local_clk_29 horizontal IA
clk_output_conn mgt_clk_hor5 mgt_clk_ctm2_eyp0_clk_out_30_clock horizontal IA
clk_output_conn mgt_clk_spine_top mgt_clk_ctm2_dmu_local_clk_30 vertical IA
clk_output_conn mgt_clk_hor3 mgt_clk_ctm2_app_local_clk_31 horizontal IB
### check the below 3 port connection in innovus
clk_output_conn mgt_clk_spine_bot mgt_clk_ctm2_upa_local_clk_15 vertical IA    
clk_output_conn mgt_clk_spine_bot mgt_clk_ctm2_tlq_local_clk_18 vertical IA   
clk_output_conn mgt_clk_spine_top mgt_clk_ctm2_ione_local_clk_26 vertical IA  


clk_output_conn soc_clk_top soc_clk_ctm4_upb_local_clk_14 vertical IA
clk_output_conn soc_clk_bot soc_clk_ctm4_upa_local_clk_15 vertical IA
clk_output_conn soc_clk_hor3 soc_clk_ctm4_txp1_local_clk_16 horizontal IB
clk_output_conn soc_clk_hor4 soc_clk_ctm4_txp0_local_clk_17 horizontal IB
clk_output_conn soc_clk_bot soc_clk_ctm4_tlq_local_clk_18 vertical IA
clk_output_conn soc_clk_hor1 soc_clk_ctm4_tlp_local_clk_19 horizontal IB
clk_output_conn soc_clk_hor1 soc_clk_ctm4_tlp_clk_out_31_clock horizontal IA
clk_output_conn soc_clk_hor4 soc_clk_ctm4_scp_local_clk_20 horizontal IA
clk_output_conn soc_clk_hor4 soc_clk_ctm4_scp_clk_out_29_clock horizontal IA
clk_output_conn soc_clk_hor2 soc_clk_ctm4_llq3_local_clk_21 horizontal IB
clk_output_conn soc_clk_hor5 soc_clk_ctm4_llq1_local_clk_22 horizontal IB
clk_output_conn soc_clk_hor2 soc_clk_ctm4_llp2_local_clk_23 horizontal IB
clk_output_conn soc_clk_hor5 soc_clk_ctm4_llp0_local_clk_24 horizontal IB
clk_output_conn soc_clk_top soc_clk_ctm4_ione_local_clk_26 vertical IA
clk_output_conn soc_clk_top soc_clk_ctm4_gpp_local_clk_27 vertical IA
clk_output_conn soc_clk_hor2 soc_clk_ctm4_eyp1_local_clk_28 horizontal IA
clk_output_conn soc_clk_hor5 soc_clk_ctm4_eyp0_local_clk_29 horizontal IA
clk_output_conn soc_clk_hor5 soc_clk_ctm4_eyp0_clk_out_30_clock horizontal IA
clk_output_conn soc_clk_top soc_clk_ctm4_dmu_local_clk_30 vertical IA
clk_output_conn soc_clk_hor3 soc_clk_ctm4_app_local_clk_31 horizontal IA
clk_output_conn soc_clk_bot soc_clk_ctm4_iose_local_clk_25 vertical IB


#route_pin -inst [get_db insts .name] -spec pin_routing_spec.yaml
#route_net -net [get_db nets .name] -rule rule1 -shield
#
#route_final_stub -stub [get_db stub .name] -rule rule1 -shield
#route_track -compact -net [get_db nets ] -rule rule1 -shield -shield_nets {VDD_SOC VSS}

insert_vias -bottom_layer H2 -top_layer IA
assign_via_for_route

set_db [get_db insts] .status fixed
set_db [get_db nets] .route_status fixed

insert_pg_grid -layer IA -pull_back_distance 1
insert_pg_grid -layer IB -pull_back_distance 1
optimize_pg_connection -extend 5 -inst [get_db insts]

write_def -output spine1.def -overwrite
write_logical -overwrite -output spine1.tcl 


