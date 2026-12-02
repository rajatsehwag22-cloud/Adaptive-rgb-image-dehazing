# Build a PYNQ-Z2 overlay around the existing PS design and E5.1 HLS IP.
# Run with Vivado 2025.2 batch mode from any working directory.

set script_dir [file dirname [file normalize [info script]]]
set project_dir [file normalize [file join $script_dir .. ..]]
set project_file [file join $project_dir PYNQ_Z2_Test_New.xpr]
set output_dir [file join $script_dir overlay]
set ip_repo [file join $script_dir ip_repo]

file mkdir $output_dir
open_project $project_file
set_property ip_repo_paths [list $ip_repo] [current_project]
update_ip_catalog -rebuild

set bd_file [get_files -all */pynq_system.bd]
if {[llength $bd_file] == 0} {
    error "Could not find pynq_system.bd in the PYNQ-Z2 project"
}
open_bd_design $bd_file
set ps [get_bd_cells -quiet processing_system7_0]
if {$ps eq ""} {
    error "Expected PS cell processing_system7_0 in pynq_system.bd"
}
# The source project was last saved in Vivado 2018.2. Upgrade its PS IP
# definition before changing HP-port configuration in the newer tool.
set ps_ip [get_ips -quiet pynq_system_processing_system7_0_0]
if {[llength $ps_ip] > 0} {
    upgrade_ip $ps_ip
}
set_property CONFIG.PCW_USE_S_AXI_HP0 1 $ps

set accelerator_missing [expr {[llength [get_bd_cells -quiet e51_pixel_core_0]] == 0}]
if {$accelerator_missing} {
    create_bd_cell -type ip -vlnv capstone.local:hls:e51_pixel_core:1.0 e51_pixel_core_0
    create_bd_cell -type ip -vlnv xilinx.com:ip:smartconnect:* axi_control_smc
    set_property -dict [list CONFIG.NUM_SI {1} CONFIG.NUM_MI {1}] [get_bd_cells axi_control_smc]
    create_bd_cell -type ip -vlnv xilinx.com:ip:smartconnect:* axi_memory_smc
    set_property -dict [list CONFIG.NUM_SI {1} CONFIG.NUM_MI {1}] [get_bd_cells axi_memory_smc]

    set clk [get_bd_pins processing_system7_0/FCLK_CLK0]
    set rstn [get_bd_pins processing_system7_0/FCLK_RESET0_N]
    foreach pin [list \
        e51_pixel_core_0/ap_clk \
        axi_control_smc/aclk \
        axi_memory_smc/aclk \
        processing_system7_0/M_AXI_GP0_ACLK \
        processing_system7_0/S_AXI_HP0_ACLK] {
        connect_bd_net $clk [get_bd_pins $pin]
    }
    foreach pin [list \
        e51_pixel_core_0/ap_rst_n \
        axi_control_smc/aresetn \
        axi_memory_smc/aresetn] {
        connect_bd_net $rstn [get_bd_pins $pin]
    }

    connect_bd_intf_net [get_bd_intf_pins processing_system7_0/M_AXI_GP0] [get_bd_intf_pins axi_control_smc/S00_AXI]
    connect_bd_intf_net [get_bd_intf_pins axi_control_smc/M00_AXI] [get_bd_intf_pins e51_pixel_core_0/s_axi_control]
    connect_bd_intf_net [get_bd_intf_pins e51_pixel_core_0/m_axi_gmem] [get_bd_intf_pins axi_memory_smc/S00_AXI]
    connect_bd_intf_net [get_bd_intf_pins axi_memory_smc/M00_AXI] [get_bd_intf_pins processing_system7_0/S_AXI_HP0]

    assign_bd_address
}
validate_bd_design
save_bd_design
generate_target all [get_files $bd_file]
make_wrapper -files [get_files $bd_file] -top -import
update_compile_order -fileset sources_1

set_property top pynq_system_wrapper [get_filesets sources_1]
launch_runs synth_1 -jobs 4
wait_on_run synth_1
if {[get_property STATUS [get_runs synth_1]] ne "synth_design Complete!"} {
    error "Synthesis did not complete: [get_property STATUS [get_runs synth_1]]"
}
launch_runs impl_1 -to_step write_bitstream -jobs 4
wait_on_run impl_1
if {[get_property STATUS [get_runs impl_1]] ne "write_bitstream Complete!"} {
    error "Implementation did not complete: [get_property STATUS [get_runs impl_1]]"
}

open_run impl_1
set hwh_file [file join $project_dir PYNQ_Z2_Test_New.srcs sources_1 bd pynq_system hw_handoff pynq_system.hwh]
if {![file exists $hwh_file]} {
    error "Vivado did not generate the PYNQ hardware handoff file: $hwh_file"
}
file copy -force $hwh_file [file join $output_dir pynq_system.hwh]
file copy -force [file join $project_dir PYNQ_Z2_Test_New.runs impl_1 pynq_system_wrapper.bit] [file join $output_dir pynq_system.bit]
write_hw_platform -fixed -include_bit -force -file [file join $output_dir pynq_system.xsa]
close_project
puts "E5.1 PYNQ-Z2 overlay written to $output_dir"
