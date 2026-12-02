//Copyright 1986-2022 Xilinx, Inc. All Rights Reserved.
//Copyright 2022-2025 Advanced Micro Devices, Inc. All Rights Reserved.
//--------------------------------------------------------------------------------
//Tool Version: Vivado v.2025.2 (win64) Build 6299465 Fri Nov 14 19:35:11 GMT 2025
//Date        : Tue Nov 17 14:33:16 2026
//Host        : DESKTOP-IDD52HP running 64-bit major release  (build 9200)
//Command     : generate_target pynq_system.bd
//Design      : pynq_system
//Purpose     : IP block netlist
//--------------------------------------------------------------------------------
`timescale 1 ps / 1 ps

(* CORE_GENERATION_INFO = "pynq_system,IP_Integrator,{x_ipVendor=xilinx.com,x_ipLibrary=BlockDiagram,x_ipName=pynq_system,x_ipVersion=1.00.a,x_ipLanguage=VERILOG,numBlks=4,numReposBlks=4,numNonXlnxBlks=1,numHierBlks=0,maxHierDepth=0,numSysgenBlks=0,numHlsBlks=1,numHdlrefBlks=0,numPkgbdBlks=0,bdsource=USER,da_ps7_cnt=1,synth_mode=Hierarchical}" *) (* HW_HANDOFF = "pynq_system.hwdef" *) 
module pynq_system
   (DDR_addr,
    DDR_ba,
    DDR_cas_n,
    DDR_ck_n,
    DDR_ck_p,
    DDR_cke,
    DDR_cs_n,
    DDR_dm,
    DDR_dq,
    DDR_dqs_n,
    DDR_dqs_p,
    DDR_odt,
    DDR_ras_n,
    DDR_reset_n,
    DDR_we_n,
    FIXED_IO_ddr_vrn,
    FIXED_IO_ddr_vrp,
    FIXED_IO_mio,
    FIXED_IO_ps_clk,
    FIXED_IO_ps_porb,
    FIXED_IO_ps_srstb);
  (* X_INTERFACE_INFO = "xilinx.com:interface:ddrx:1.0 DDR ADDR" *) (* X_INTERFACE_MODE = "Master" *) (* X_INTERFACE_PARAMETER = "XIL_INTERFACENAME DDR, AXI_ARBITRATION_SCHEME TDM, BURST_LENGTH 8, CAN_DEBUG false, CAS_LATENCY 11, CAS_WRITE_LATENCY 11, CS_ENABLED true, DATA_MASK_ENABLED true, DATA_WIDTH 8, MEMORY_TYPE COMPONENTS, MEM_ADDR_MAP ROW_COLUMN_BANK, SLOT Single, TIMEPERIOD_PS 1250" *) inout [14:0]DDR_addr;
  (* X_INTERFACE_INFO = "xilinx.com:interface:ddrx:1.0 DDR BA" *) inout [2:0]DDR_ba;
  (* X_INTERFACE_INFO = "xilinx.com:interface:ddrx:1.0 DDR CAS_N" *) inout DDR_cas_n;
  (* X_INTERFACE_INFO = "xilinx.com:interface:ddrx:1.0 DDR CK_N" *) inout DDR_ck_n;
  (* X_INTERFACE_INFO = "xilinx.com:interface:ddrx:1.0 DDR CK_P" *) inout DDR_ck_p;
  (* X_INTERFACE_INFO = "xilinx.com:interface:ddrx:1.0 DDR CKE" *) inout DDR_cke;
  (* X_INTERFACE_INFO = "xilinx.com:interface:ddrx:1.0 DDR CS_N" *) inout DDR_cs_n;
  (* X_INTERFACE_INFO = "xilinx.com:interface:ddrx:1.0 DDR DM" *) inout [3:0]DDR_dm;
  (* X_INTERFACE_INFO = "xilinx.com:interface:ddrx:1.0 DDR DQ" *) inout [31:0]DDR_dq;
  (* X_INTERFACE_INFO = "xilinx.com:interface:ddrx:1.0 DDR DQS_N" *) inout [3:0]DDR_dqs_n;
  (* X_INTERFACE_INFO = "xilinx.com:interface:ddrx:1.0 DDR DQS_P" *) inout [3:0]DDR_dqs_p;
  (* X_INTERFACE_INFO = "xilinx.com:interface:ddrx:1.0 DDR ODT" *) inout DDR_odt;
  (* X_INTERFACE_INFO = "xilinx.com:interface:ddrx:1.0 DDR RAS_N" *) inout DDR_ras_n;
  (* X_INTERFACE_INFO = "xilinx.com:interface:ddrx:1.0 DDR RESET_N" *) inout DDR_reset_n;
  (* X_INTERFACE_INFO = "xilinx.com:interface:ddrx:1.0 DDR WE_N" *) inout DDR_we_n;
  (* X_INTERFACE_INFO = "xilinx.com:display_processing_system7:fixedio:1.0 FIXED_IO DDR_VRN" *) (* X_INTERFACE_MODE = "Master" *) (* X_INTERFACE_PARAMETER = "XIL_INTERFACENAME FIXED_IO, CAN_DEBUG false" *) inout FIXED_IO_ddr_vrn;
  (* X_INTERFACE_INFO = "xilinx.com:display_processing_system7:fixedio:1.0 FIXED_IO DDR_VRP" *) inout FIXED_IO_ddr_vrp;
  (* X_INTERFACE_INFO = "xilinx.com:display_processing_system7:fixedio:1.0 FIXED_IO MIO" *) inout [53:0]FIXED_IO_mio;
  (* X_INTERFACE_INFO = "xilinx.com:display_processing_system7:fixedio:1.0 FIXED_IO PS_CLK" *) inout FIXED_IO_ps_clk;
  (* X_INTERFACE_INFO = "xilinx.com:display_processing_system7:fixedio:1.0 FIXED_IO PS_PORB" *) inout FIXED_IO_ps_porb;
  (* X_INTERFACE_INFO = "xilinx.com:display_processing_system7:fixedio:1.0 FIXED_IO PS_SRSTB" *) inout FIXED_IO_ps_srstb;

  wire [14:0]DDR_addr;
  wire [2:0]DDR_ba;
  wire DDR_cas_n;
  wire DDR_ck_n;
  wire DDR_ck_p;
  wire DDR_cke;
  wire DDR_cs_n;
  wire [3:0]DDR_dm;
  wire [31:0]DDR_dq;
  wire [3:0]DDR_dqs_n;
  wire [3:0]DDR_dqs_p;
  wire DDR_odt;
  wire DDR_ras_n;
  wire DDR_reset_n;
  wire DDR_we_n;
  wire FIXED_IO_ddr_vrn;
  wire FIXED_IO_ddr_vrp;
  wire [53:0]FIXED_IO_mio;
  wire FIXED_IO_ps_clk;
  wire FIXED_IO_ps_porb;
  wire FIXED_IO_ps_srstb;
  wire [7:0]axi_control_smc_M00_AXI_ARADDR;
  wire axi_control_smc_M00_AXI_ARREADY;
  wire axi_control_smc_M00_AXI_ARVALID;
  wire [7:0]axi_control_smc_M00_AXI_AWADDR;
  wire axi_control_smc_M00_AXI_AWREADY;
  wire axi_control_smc_M00_AXI_AWVALID;
  wire axi_control_smc_M00_AXI_BREADY;
  wire [1:0]axi_control_smc_M00_AXI_BRESP;
  wire axi_control_smc_M00_AXI_BVALID;
  wire [31:0]axi_control_smc_M00_AXI_RDATA;
  wire axi_control_smc_M00_AXI_RREADY;
  wire [1:0]axi_control_smc_M00_AXI_RRESP;
  wire axi_control_smc_M00_AXI_RVALID;
  wire [31:0]axi_control_smc_M00_AXI_WDATA;
  wire axi_control_smc_M00_AXI_WREADY;
  wire [3:0]axi_control_smc_M00_AXI_WSTRB;
  wire axi_control_smc_M00_AXI_WVALID;
  wire [31:0]axi_memory_smc_M00_AXI_ARADDR;
  wire [1:0]axi_memory_smc_M00_AXI_ARBURST;
  wire [3:0]axi_memory_smc_M00_AXI_ARCACHE;
  wire [3:0]axi_memory_smc_M00_AXI_ARLEN;
  wire [1:0]axi_memory_smc_M00_AXI_ARLOCK;
  wire [2:0]axi_memory_smc_M00_AXI_ARPROT;
  wire [3:0]axi_memory_smc_M00_AXI_ARQOS;
  wire axi_memory_smc_M00_AXI_ARREADY;
  wire [2:0]axi_memory_smc_M00_AXI_ARSIZE;
  wire axi_memory_smc_M00_AXI_ARVALID;
  wire [31:0]axi_memory_smc_M00_AXI_AWADDR;
  wire [1:0]axi_memory_smc_M00_AXI_AWBURST;
  wire [3:0]axi_memory_smc_M00_AXI_AWCACHE;
  wire [3:0]axi_memory_smc_M00_AXI_AWLEN;
  wire [1:0]axi_memory_smc_M00_AXI_AWLOCK;
  wire [2:0]axi_memory_smc_M00_AXI_AWPROT;
  wire [3:0]axi_memory_smc_M00_AXI_AWQOS;
  wire axi_memory_smc_M00_AXI_AWREADY;
  wire [2:0]axi_memory_smc_M00_AXI_AWSIZE;
  wire axi_memory_smc_M00_AXI_AWVALID;
  wire axi_memory_smc_M00_AXI_BREADY;
  wire [1:0]axi_memory_smc_M00_AXI_BRESP;
  wire axi_memory_smc_M00_AXI_BVALID;
  wire [63:0]axi_memory_smc_M00_AXI_RDATA;
  wire axi_memory_smc_M00_AXI_RLAST;
  wire axi_memory_smc_M00_AXI_RREADY;
  wire [1:0]axi_memory_smc_M00_AXI_RRESP;
  wire axi_memory_smc_M00_AXI_RVALID;
  wire [63:0]axi_memory_smc_M00_AXI_WDATA;
  wire axi_memory_smc_M00_AXI_WLAST;
  wire axi_memory_smc_M00_AXI_WREADY;
  wire [7:0]axi_memory_smc_M00_AXI_WSTRB;
  wire axi_memory_smc_M00_AXI_WVALID;
  wire [63:0]e51_pixel_core_0_m_axi_gmem_ARADDR;
  wire [1:0]e51_pixel_core_0_m_axi_gmem_ARBURST;
  wire [3:0]e51_pixel_core_0_m_axi_gmem_ARCACHE;
  wire [0:0]e51_pixel_core_0_m_axi_gmem_ARID;
  wire [7:0]e51_pixel_core_0_m_axi_gmem_ARLEN;
  wire [1:0]e51_pixel_core_0_m_axi_gmem_ARLOCK;
  wire [2:0]e51_pixel_core_0_m_axi_gmem_ARPROT;
  wire [3:0]e51_pixel_core_0_m_axi_gmem_ARQOS;
  wire e51_pixel_core_0_m_axi_gmem_ARREADY;
  wire [2:0]e51_pixel_core_0_m_axi_gmem_ARSIZE;
  wire e51_pixel_core_0_m_axi_gmem_ARVALID;
  wire [63:0]e51_pixel_core_0_m_axi_gmem_AWADDR;
  wire [1:0]e51_pixel_core_0_m_axi_gmem_AWBURST;
  wire [3:0]e51_pixel_core_0_m_axi_gmem_AWCACHE;
  wire [0:0]e51_pixel_core_0_m_axi_gmem_AWID;
  wire [7:0]e51_pixel_core_0_m_axi_gmem_AWLEN;
  wire [1:0]e51_pixel_core_0_m_axi_gmem_AWLOCK;
  wire [2:0]e51_pixel_core_0_m_axi_gmem_AWPROT;
  wire [3:0]e51_pixel_core_0_m_axi_gmem_AWQOS;
  wire e51_pixel_core_0_m_axi_gmem_AWREADY;
  wire [2:0]e51_pixel_core_0_m_axi_gmem_AWSIZE;
  wire e51_pixel_core_0_m_axi_gmem_AWVALID;
  wire [0:0]e51_pixel_core_0_m_axi_gmem_BID;
  wire e51_pixel_core_0_m_axi_gmem_BREADY;
  wire [1:0]e51_pixel_core_0_m_axi_gmem_BRESP;
  wire e51_pixel_core_0_m_axi_gmem_BVALID;
  wire [31:0]e51_pixel_core_0_m_axi_gmem_RDATA;
  wire [0:0]e51_pixel_core_0_m_axi_gmem_RID;
  wire e51_pixel_core_0_m_axi_gmem_RLAST;
  wire e51_pixel_core_0_m_axi_gmem_RREADY;
  wire [1:0]e51_pixel_core_0_m_axi_gmem_RRESP;
  wire e51_pixel_core_0_m_axi_gmem_RVALID;
  wire [31:0]e51_pixel_core_0_m_axi_gmem_WDATA;
  wire e51_pixel_core_0_m_axi_gmem_WLAST;
  wire e51_pixel_core_0_m_axi_gmem_WREADY;
  wire [3:0]e51_pixel_core_0_m_axi_gmem_WSTRB;
  wire e51_pixel_core_0_m_axi_gmem_WVALID;
  wire processing_system7_0_FCLK_CLK0;
  wire processing_system7_0_FCLK_RESET0_N;
  wire [31:0]processing_system7_0_M_AXI_GP0_ARADDR;
  wire [1:0]processing_system7_0_M_AXI_GP0_ARBURST;
  wire [3:0]processing_system7_0_M_AXI_GP0_ARCACHE;
  wire [11:0]processing_system7_0_M_AXI_GP0_ARID;
  wire [3:0]processing_system7_0_M_AXI_GP0_ARLEN;
  wire [1:0]processing_system7_0_M_AXI_GP0_ARLOCK;
  wire [2:0]processing_system7_0_M_AXI_GP0_ARPROT;
  wire [3:0]processing_system7_0_M_AXI_GP0_ARQOS;
  wire processing_system7_0_M_AXI_GP0_ARREADY;
  wire [2:0]processing_system7_0_M_AXI_GP0_ARSIZE;
  wire processing_system7_0_M_AXI_GP0_ARVALID;
  wire [31:0]processing_system7_0_M_AXI_GP0_AWADDR;
  wire [1:0]processing_system7_0_M_AXI_GP0_AWBURST;
  wire [3:0]processing_system7_0_M_AXI_GP0_AWCACHE;
  wire [11:0]processing_system7_0_M_AXI_GP0_AWID;
  wire [3:0]processing_system7_0_M_AXI_GP0_AWLEN;
  wire [1:0]processing_system7_0_M_AXI_GP0_AWLOCK;
  wire [2:0]processing_system7_0_M_AXI_GP0_AWPROT;
  wire [3:0]processing_system7_0_M_AXI_GP0_AWQOS;
  wire processing_system7_0_M_AXI_GP0_AWREADY;
  wire [2:0]processing_system7_0_M_AXI_GP0_AWSIZE;
  wire processing_system7_0_M_AXI_GP0_AWVALID;
  wire [11:0]processing_system7_0_M_AXI_GP0_BID;
  wire processing_system7_0_M_AXI_GP0_BREADY;
  wire [1:0]processing_system7_0_M_AXI_GP0_BRESP;
  wire processing_system7_0_M_AXI_GP0_BVALID;
  wire [31:0]processing_system7_0_M_AXI_GP0_RDATA;
  wire [11:0]processing_system7_0_M_AXI_GP0_RID;
  wire processing_system7_0_M_AXI_GP0_RLAST;
  wire processing_system7_0_M_AXI_GP0_RREADY;
  wire [1:0]processing_system7_0_M_AXI_GP0_RRESP;
  wire processing_system7_0_M_AXI_GP0_RVALID;
  wire [31:0]processing_system7_0_M_AXI_GP0_WDATA;
  wire [11:0]processing_system7_0_M_AXI_GP0_WID;
  wire processing_system7_0_M_AXI_GP0_WLAST;
  wire processing_system7_0_M_AXI_GP0_WREADY;
  wire [3:0]processing_system7_0_M_AXI_GP0_WSTRB;
  wire processing_system7_0_M_AXI_GP0_WVALID;

  pynq_system_axi_control_smc_0 axi_control_smc
       (.M00_AXI_araddr(axi_control_smc_M00_AXI_ARADDR),
        .M00_AXI_arready(axi_control_smc_M00_AXI_ARREADY),
        .M00_AXI_arvalid(axi_control_smc_M00_AXI_ARVALID),
        .M00_AXI_awaddr(axi_control_smc_M00_AXI_AWADDR),
        .M00_AXI_awready(axi_control_smc_M00_AXI_AWREADY),
        .M00_AXI_awvalid(axi_control_smc_M00_AXI_AWVALID),
        .M00_AXI_bready(axi_control_smc_M00_AXI_BREADY),
        .M00_AXI_bresp(axi_control_smc_M00_AXI_BRESP),
        .M00_AXI_bvalid(axi_control_smc_M00_AXI_BVALID),
        .M00_AXI_rdata(axi_control_smc_M00_AXI_RDATA),
        .M00_AXI_rready(axi_control_smc_M00_AXI_RREADY),
        .M00_AXI_rresp(axi_control_smc_M00_AXI_RRESP),
        .M00_AXI_rvalid(axi_control_smc_M00_AXI_RVALID),
        .M00_AXI_wdata(axi_control_smc_M00_AXI_WDATA),
        .M00_AXI_wready(axi_control_smc_M00_AXI_WREADY),
        .M00_AXI_wstrb(axi_control_smc_M00_AXI_WSTRB),
        .M00_AXI_wvalid(axi_control_smc_M00_AXI_WVALID),
        .S00_AXI_araddr(processing_system7_0_M_AXI_GP0_ARADDR),
        .S00_AXI_arburst(processing_system7_0_M_AXI_GP0_ARBURST),
        .S00_AXI_arcache(processing_system7_0_M_AXI_GP0_ARCACHE),
        .S00_AXI_arid(processing_system7_0_M_AXI_GP0_ARID),
        .S00_AXI_arlen(processing_system7_0_M_AXI_GP0_ARLEN),
        .S00_AXI_arlock(processing_system7_0_M_AXI_GP0_ARLOCK),
        .S00_AXI_arprot(processing_system7_0_M_AXI_GP0_ARPROT),
        .S00_AXI_arqos(processing_system7_0_M_AXI_GP0_ARQOS),
        .S00_AXI_arready(processing_system7_0_M_AXI_GP0_ARREADY),
        .S00_AXI_arsize(processing_system7_0_M_AXI_GP0_ARSIZE),
        .S00_AXI_arvalid(processing_system7_0_M_AXI_GP0_ARVALID),
        .S00_AXI_awaddr(processing_system7_0_M_AXI_GP0_AWADDR),
        .S00_AXI_awburst(processing_system7_0_M_AXI_GP0_AWBURST),
        .S00_AXI_awcache(processing_system7_0_M_AXI_GP0_AWCACHE),
        .S00_AXI_awid(processing_system7_0_M_AXI_GP0_AWID),
        .S00_AXI_awlen(processing_system7_0_M_AXI_GP0_AWLEN),
        .S00_AXI_awlock(processing_system7_0_M_AXI_GP0_AWLOCK),
        .S00_AXI_awprot(processing_system7_0_M_AXI_GP0_AWPROT),
        .S00_AXI_awqos(processing_system7_0_M_AXI_GP0_AWQOS),
        .S00_AXI_awready(processing_system7_0_M_AXI_GP0_AWREADY),
        .S00_AXI_awsize(processing_system7_0_M_AXI_GP0_AWSIZE),
        .S00_AXI_awvalid(processing_system7_0_M_AXI_GP0_AWVALID),
        .S00_AXI_bid(processing_system7_0_M_AXI_GP0_BID),
        .S00_AXI_bready(processing_system7_0_M_AXI_GP0_BREADY),
        .S00_AXI_bresp(processing_system7_0_M_AXI_GP0_BRESP),
        .S00_AXI_bvalid(processing_system7_0_M_AXI_GP0_BVALID),
        .S00_AXI_rdata(processing_system7_0_M_AXI_GP0_RDATA),
        .S00_AXI_rid(processing_system7_0_M_AXI_GP0_RID),
        .S00_AXI_rlast(processing_system7_0_M_AXI_GP0_RLAST),
        .S00_AXI_rready(processing_system7_0_M_AXI_GP0_RREADY),
        .S00_AXI_rresp(processing_system7_0_M_AXI_GP0_RRESP),
        .S00_AXI_rvalid(processing_system7_0_M_AXI_GP0_RVALID),
        .S00_AXI_wdata(processing_system7_0_M_AXI_GP0_WDATA),
        .S00_AXI_wid(processing_system7_0_M_AXI_GP0_WID),
        .S00_AXI_wlast(processing_system7_0_M_AXI_GP0_WLAST),
        .S00_AXI_wready(processing_system7_0_M_AXI_GP0_WREADY),
        .S00_AXI_wstrb(processing_system7_0_M_AXI_GP0_WSTRB),
        .S00_AXI_wvalid(processing_system7_0_M_AXI_GP0_WVALID),
        .aclk(processing_system7_0_FCLK_CLK0),
        .aresetn(processing_system7_0_FCLK_RESET0_N));
  pynq_system_axi_memory_smc_0 axi_memory_smc
       (.M00_AXI_araddr(axi_memory_smc_M00_AXI_ARADDR),
        .M00_AXI_arburst(axi_memory_smc_M00_AXI_ARBURST),
        .M00_AXI_arcache(axi_memory_smc_M00_AXI_ARCACHE),
        .M00_AXI_arlen(axi_memory_smc_M00_AXI_ARLEN),
        .M00_AXI_arlock(axi_memory_smc_M00_AXI_ARLOCK),
        .M00_AXI_arprot(axi_memory_smc_M00_AXI_ARPROT),
        .M00_AXI_arqos(axi_memory_smc_M00_AXI_ARQOS),
        .M00_AXI_arready(axi_memory_smc_M00_AXI_ARREADY),
        .M00_AXI_arsize(axi_memory_smc_M00_AXI_ARSIZE),
        .M00_AXI_arvalid(axi_memory_smc_M00_AXI_ARVALID),
        .M00_AXI_awaddr(axi_memory_smc_M00_AXI_AWADDR),
        .M00_AXI_awburst(axi_memory_smc_M00_AXI_AWBURST),
        .M00_AXI_awcache(axi_memory_smc_M00_AXI_AWCACHE),
        .M00_AXI_awlen(axi_memory_smc_M00_AXI_AWLEN),
        .M00_AXI_awlock(axi_memory_smc_M00_AXI_AWLOCK),
        .M00_AXI_awprot(axi_memory_smc_M00_AXI_AWPROT),
        .M00_AXI_awqos(axi_memory_smc_M00_AXI_AWQOS),
        .M00_AXI_awready(axi_memory_smc_M00_AXI_AWREADY),
        .M00_AXI_awsize(axi_memory_smc_M00_AXI_AWSIZE),
        .M00_AXI_awvalid(axi_memory_smc_M00_AXI_AWVALID),
        .M00_AXI_bready(axi_memory_smc_M00_AXI_BREADY),
        .M00_AXI_bresp(axi_memory_smc_M00_AXI_BRESP),
        .M00_AXI_bvalid(axi_memory_smc_M00_AXI_BVALID),
        .M00_AXI_rdata(axi_memory_smc_M00_AXI_RDATA),
        .M00_AXI_rlast(axi_memory_smc_M00_AXI_RLAST),
        .M00_AXI_rready(axi_memory_smc_M00_AXI_RREADY),
        .M00_AXI_rresp(axi_memory_smc_M00_AXI_RRESP),
        .M00_AXI_rvalid(axi_memory_smc_M00_AXI_RVALID),
        .M00_AXI_wdata(axi_memory_smc_M00_AXI_WDATA),
        .M00_AXI_wlast(axi_memory_smc_M00_AXI_WLAST),
        .M00_AXI_wready(axi_memory_smc_M00_AXI_WREADY),
        .M00_AXI_wstrb(axi_memory_smc_M00_AXI_WSTRB),
        .M00_AXI_wvalid(axi_memory_smc_M00_AXI_WVALID),
        .S00_AXI_araddr(e51_pixel_core_0_m_axi_gmem_ARADDR),
        .S00_AXI_arburst(e51_pixel_core_0_m_axi_gmem_ARBURST),
        .S00_AXI_arcache(e51_pixel_core_0_m_axi_gmem_ARCACHE),
        .S00_AXI_arid(e51_pixel_core_0_m_axi_gmem_ARID),
        .S00_AXI_arlen(e51_pixel_core_0_m_axi_gmem_ARLEN),
        .S00_AXI_arlock(e51_pixel_core_0_m_axi_gmem_ARLOCK[0]),
        .S00_AXI_arprot(e51_pixel_core_0_m_axi_gmem_ARPROT),
        .S00_AXI_arqos(e51_pixel_core_0_m_axi_gmem_ARQOS),
        .S00_AXI_arready(e51_pixel_core_0_m_axi_gmem_ARREADY),
        .S00_AXI_arsize(e51_pixel_core_0_m_axi_gmem_ARSIZE),
        .S00_AXI_arvalid(e51_pixel_core_0_m_axi_gmem_ARVALID),
        .S00_AXI_awaddr(e51_pixel_core_0_m_axi_gmem_AWADDR),
        .S00_AXI_awburst(e51_pixel_core_0_m_axi_gmem_AWBURST),
        .S00_AXI_awcache(e51_pixel_core_0_m_axi_gmem_AWCACHE),
        .S00_AXI_awid(e51_pixel_core_0_m_axi_gmem_AWID),
        .S00_AXI_awlen(e51_pixel_core_0_m_axi_gmem_AWLEN),
        .S00_AXI_awlock(e51_pixel_core_0_m_axi_gmem_AWLOCK[0]),
        .S00_AXI_awprot(e51_pixel_core_0_m_axi_gmem_AWPROT),
        .S00_AXI_awqos(e51_pixel_core_0_m_axi_gmem_AWQOS),
        .S00_AXI_awready(e51_pixel_core_0_m_axi_gmem_AWREADY),
        .S00_AXI_awsize(e51_pixel_core_0_m_axi_gmem_AWSIZE),
        .S00_AXI_awvalid(e51_pixel_core_0_m_axi_gmem_AWVALID),
        .S00_AXI_bid(e51_pixel_core_0_m_axi_gmem_BID),
        .S00_AXI_bready(e51_pixel_core_0_m_axi_gmem_BREADY),
        .S00_AXI_bresp(e51_pixel_core_0_m_axi_gmem_BRESP),
        .S00_AXI_bvalid(e51_pixel_core_0_m_axi_gmem_BVALID),
        .S00_AXI_rdata(e51_pixel_core_0_m_axi_gmem_RDATA),
        .S00_AXI_rid(e51_pixel_core_0_m_axi_gmem_RID),
        .S00_AXI_rlast(e51_pixel_core_0_m_axi_gmem_RLAST),
        .S00_AXI_rready(e51_pixel_core_0_m_axi_gmem_RREADY),
        .S00_AXI_rresp(e51_pixel_core_0_m_axi_gmem_RRESP),
        .S00_AXI_rvalid(e51_pixel_core_0_m_axi_gmem_RVALID),
        .S00_AXI_wdata(e51_pixel_core_0_m_axi_gmem_WDATA),
        .S00_AXI_wlast(e51_pixel_core_0_m_axi_gmem_WLAST),
        .S00_AXI_wready(e51_pixel_core_0_m_axi_gmem_WREADY),
        .S00_AXI_wstrb(e51_pixel_core_0_m_axi_gmem_WSTRB),
        .S00_AXI_wvalid(e51_pixel_core_0_m_axi_gmem_WVALID),
        .aclk(processing_system7_0_FCLK_CLK0),
        .aresetn(processing_system7_0_FCLK_RESET0_N));
  pynq_system_e51_pixel_core_0_0 e51_pixel_core_0
       (.ap_clk(processing_system7_0_FCLK_CLK0),
        .ap_rst_n(processing_system7_0_FCLK_RESET0_N),
        .m_axi_gmem_ARADDR(e51_pixel_core_0_m_axi_gmem_ARADDR),
        .m_axi_gmem_ARBURST(e51_pixel_core_0_m_axi_gmem_ARBURST),
        .m_axi_gmem_ARCACHE(e51_pixel_core_0_m_axi_gmem_ARCACHE),
        .m_axi_gmem_ARID(e51_pixel_core_0_m_axi_gmem_ARID),
        .m_axi_gmem_ARLEN(e51_pixel_core_0_m_axi_gmem_ARLEN),
        .m_axi_gmem_ARLOCK(e51_pixel_core_0_m_axi_gmem_ARLOCK),
        .m_axi_gmem_ARPROT(e51_pixel_core_0_m_axi_gmem_ARPROT),
        .m_axi_gmem_ARQOS(e51_pixel_core_0_m_axi_gmem_ARQOS),
        .m_axi_gmem_ARREADY(e51_pixel_core_0_m_axi_gmem_ARREADY),
        .m_axi_gmem_ARSIZE(e51_pixel_core_0_m_axi_gmem_ARSIZE),
        .m_axi_gmem_ARVALID(e51_pixel_core_0_m_axi_gmem_ARVALID),
        .m_axi_gmem_AWADDR(e51_pixel_core_0_m_axi_gmem_AWADDR),
        .m_axi_gmem_AWBURST(e51_pixel_core_0_m_axi_gmem_AWBURST),
        .m_axi_gmem_AWCACHE(e51_pixel_core_0_m_axi_gmem_AWCACHE),
        .m_axi_gmem_AWID(e51_pixel_core_0_m_axi_gmem_AWID),
        .m_axi_gmem_AWLEN(e51_pixel_core_0_m_axi_gmem_AWLEN),
        .m_axi_gmem_AWLOCK(e51_pixel_core_0_m_axi_gmem_AWLOCK),
        .m_axi_gmem_AWPROT(e51_pixel_core_0_m_axi_gmem_AWPROT),
        .m_axi_gmem_AWQOS(e51_pixel_core_0_m_axi_gmem_AWQOS),
        .m_axi_gmem_AWREADY(e51_pixel_core_0_m_axi_gmem_AWREADY),
        .m_axi_gmem_AWSIZE(e51_pixel_core_0_m_axi_gmem_AWSIZE),
        .m_axi_gmem_AWVALID(e51_pixel_core_0_m_axi_gmem_AWVALID),
        .m_axi_gmem_BID(e51_pixel_core_0_m_axi_gmem_BID),
        .m_axi_gmem_BREADY(e51_pixel_core_0_m_axi_gmem_BREADY),
        .m_axi_gmem_BRESP(e51_pixel_core_0_m_axi_gmem_BRESP),
        .m_axi_gmem_BVALID(e51_pixel_core_0_m_axi_gmem_BVALID),
        .m_axi_gmem_RDATA(e51_pixel_core_0_m_axi_gmem_RDATA),
        .m_axi_gmem_RID(e51_pixel_core_0_m_axi_gmem_RID),
        .m_axi_gmem_RLAST(e51_pixel_core_0_m_axi_gmem_RLAST),
        .m_axi_gmem_RREADY(e51_pixel_core_0_m_axi_gmem_RREADY),
        .m_axi_gmem_RRESP(e51_pixel_core_0_m_axi_gmem_RRESP),
        .m_axi_gmem_RVALID(e51_pixel_core_0_m_axi_gmem_RVALID),
        .m_axi_gmem_WDATA(e51_pixel_core_0_m_axi_gmem_WDATA),
        .m_axi_gmem_WLAST(e51_pixel_core_0_m_axi_gmem_WLAST),
        .m_axi_gmem_WREADY(e51_pixel_core_0_m_axi_gmem_WREADY),
        .m_axi_gmem_WSTRB(e51_pixel_core_0_m_axi_gmem_WSTRB),
        .m_axi_gmem_WVALID(e51_pixel_core_0_m_axi_gmem_WVALID),
        .s_axi_control_ARADDR(axi_control_smc_M00_AXI_ARADDR),
        .s_axi_control_ARREADY(axi_control_smc_M00_AXI_ARREADY),
        .s_axi_control_ARVALID(axi_control_smc_M00_AXI_ARVALID),
        .s_axi_control_AWADDR(axi_control_smc_M00_AXI_AWADDR),
        .s_axi_control_AWREADY(axi_control_smc_M00_AXI_AWREADY),
        .s_axi_control_AWVALID(axi_control_smc_M00_AXI_AWVALID),
        .s_axi_control_BREADY(axi_control_smc_M00_AXI_BREADY),
        .s_axi_control_BRESP(axi_control_smc_M00_AXI_BRESP),
        .s_axi_control_BVALID(axi_control_smc_M00_AXI_BVALID),
        .s_axi_control_RDATA(axi_control_smc_M00_AXI_RDATA),
        .s_axi_control_RREADY(axi_control_smc_M00_AXI_RREADY),
        .s_axi_control_RRESP(axi_control_smc_M00_AXI_RRESP),
        .s_axi_control_RVALID(axi_control_smc_M00_AXI_RVALID),
        .s_axi_control_WDATA(axi_control_smc_M00_AXI_WDATA),
        .s_axi_control_WREADY(axi_control_smc_M00_AXI_WREADY),
        .s_axi_control_WSTRB(axi_control_smc_M00_AXI_WSTRB),
        .s_axi_control_WVALID(axi_control_smc_M00_AXI_WVALID));
  pynq_system_processing_system7_0_0 processing_system7_0
       (.DDR_Addr(DDR_addr),
        .DDR_BankAddr(DDR_ba),
        .DDR_CAS_n(DDR_cas_n),
        .DDR_CKE(DDR_cke),
        .DDR_CS_n(DDR_cs_n),
        .DDR_Clk(DDR_ck_p),
        .DDR_Clk_n(DDR_ck_n),
        .DDR_DM(DDR_dm),
        .DDR_DQ(DDR_dq),
        .DDR_DQS(DDR_dqs_p),
        .DDR_DQS_n(DDR_dqs_n),
        .DDR_DRSTB(DDR_reset_n),
        .DDR_ODT(DDR_odt),
        .DDR_RAS_n(DDR_ras_n),
        .DDR_VRN(FIXED_IO_ddr_vrn),
        .DDR_VRP(FIXED_IO_ddr_vrp),
        .DDR_WEB(DDR_we_n),
        .FCLK_CLK0(processing_system7_0_FCLK_CLK0),
        .FCLK_RESET0_N(processing_system7_0_FCLK_RESET0_N),
        .MIO(FIXED_IO_mio),
        .M_AXI_GP0_ACLK(processing_system7_0_FCLK_CLK0),
        .M_AXI_GP0_ARADDR(processing_system7_0_M_AXI_GP0_ARADDR),
        .M_AXI_GP0_ARBURST(processing_system7_0_M_AXI_GP0_ARBURST),
        .M_AXI_GP0_ARCACHE(processing_system7_0_M_AXI_GP0_ARCACHE),
        .M_AXI_GP0_ARID(processing_system7_0_M_AXI_GP0_ARID),
        .M_AXI_GP0_ARLEN(processing_system7_0_M_AXI_GP0_ARLEN),
        .M_AXI_GP0_ARLOCK(processing_system7_0_M_AXI_GP0_ARLOCK),
        .M_AXI_GP0_ARPROT(processing_system7_0_M_AXI_GP0_ARPROT),
        .M_AXI_GP0_ARQOS(processing_system7_0_M_AXI_GP0_ARQOS),
        .M_AXI_GP0_ARREADY(processing_system7_0_M_AXI_GP0_ARREADY),
        .M_AXI_GP0_ARSIZE(processing_system7_0_M_AXI_GP0_ARSIZE),
        .M_AXI_GP0_ARVALID(processing_system7_0_M_AXI_GP0_ARVALID),
        .M_AXI_GP0_AWADDR(processing_system7_0_M_AXI_GP0_AWADDR),
        .M_AXI_GP0_AWBURST(processing_system7_0_M_AXI_GP0_AWBURST),
        .M_AXI_GP0_AWCACHE(processing_system7_0_M_AXI_GP0_AWCACHE),
        .M_AXI_GP0_AWID(processing_system7_0_M_AXI_GP0_AWID),
        .M_AXI_GP0_AWLEN(processing_system7_0_M_AXI_GP0_AWLEN),
        .M_AXI_GP0_AWLOCK(processing_system7_0_M_AXI_GP0_AWLOCK),
        .M_AXI_GP0_AWPROT(processing_system7_0_M_AXI_GP0_AWPROT),
        .M_AXI_GP0_AWQOS(processing_system7_0_M_AXI_GP0_AWQOS),
        .M_AXI_GP0_AWREADY(processing_system7_0_M_AXI_GP0_AWREADY),
        .M_AXI_GP0_AWSIZE(processing_system7_0_M_AXI_GP0_AWSIZE),
        .M_AXI_GP0_AWVALID(processing_system7_0_M_AXI_GP0_AWVALID),
        .M_AXI_GP0_BID(processing_system7_0_M_AXI_GP0_BID),
        .M_AXI_GP0_BREADY(processing_system7_0_M_AXI_GP0_BREADY),
        .M_AXI_GP0_BRESP(processing_system7_0_M_AXI_GP0_BRESP),
        .M_AXI_GP0_BVALID(processing_system7_0_M_AXI_GP0_BVALID),
        .M_AXI_GP0_RDATA(processing_system7_0_M_AXI_GP0_RDATA),
        .M_AXI_GP0_RID(processing_system7_0_M_AXI_GP0_RID),
        .M_AXI_GP0_RLAST(processing_system7_0_M_AXI_GP0_RLAST),
        .M_AXI_GP0_RREADY(processing_system7_0_M_AXI_GP0_RREADY),
        .M_AXI_GP0_RRESP(processing_system7_0_M_AXI_GP0_RRESP),
        .M_AXI_GP0_RVALID(processing_system7_0_M_AXI_GP0_RVALID),
        .M_AXI_GP0_WDATA(processing_system7_0_M_AXI_GP0_WDATA),
        .M_AXI_GP0_WID(processing_system7_0_M_AXI_GP0_WID),
        .M_AXI_GP0_WLAST(processing_system7_0_M_AXI_GP0_WLAST),
        .M_AXI_GP0_WREADY(processing_system7_0_M_AXI_GP0_WREADY),
        .M_AXI_GP0_WSTRB(processing_system7_0_M_AXI_GP0_WSTRB),
        .M_AXI_GP0_WVALID(processing_system7_0_M_AXI_GP0_WVALID),
        .PS_CLK(FIXED_IO_ps_clk),
        .PS_PORB(FIXED_IO_ps_porb),
        .PS_SRSTB(FIXED_IO_ps_srstb),
        .S_AXI_HP0_ACLK(processing_system7_0_FCLK_CLK0),
        .S_AXI_HP0_ARADDR(axi_memory_smc_M00_AXI_ARADDR),
        .S_AXI_HP0_ARBURST(axi_memory_smc_M00_AXI_ARBURST),
        .S_AXI_HP0_ARCACHE(axi_memory_smc_M00_AXI_ARCACHE),
        .S_AXI_HP0_ARID({1'b0,1'b0,1'b0,1'b0,1'b0,1'b0}),
        .S_AXI_HP0_ARLEN(axi_memory_smc_M00_AXI_ARLEN),
        .S_AXI_HP0_ARLOCK(axi_memory_smc_M00_AXI_ARLOCK),
        .S_AXI_HP0_ARPROT(axi_memory_smc_M00_AXI_ARPROT),
        .S_AXI_HP0_ARQOS(axi_memory_smc_M00_AXI_ARQOS),
        .S_AXI_HP0_ARREADY(axi_memory_smc_M00_AXI_ARREADY),
        .S_AXI_HP0_ARSIZE(axi_memory_smc_M00_AXI_ARSIZE),
        .S_AXI_HP0_ARVALID(axi_memory_smc_M00_AXI_ARVALID),
        .S_AXI_HP0_AWADDR(axi_memory_smc_M00_AXI_AWADDR),
        .S_AXI_HP0_AWBURST(axi_memory_smc_M00_AXI_AWBURST),
        .S_AXI_HP0_AWCACHE(axi_memory_smc_M00_AXI_AWCACHE),
        .S_AXI_HP0_AWID({1'b0,1'b0,1'b0,1'b0,1'b0,1'b0}),
        .S_AXI_HP0_AWLEN(axi_memory_smc_M00_AXI_AWLEN),
        .S_AXI_HP0_AWLOCK(axi_memory_smc_M00_AXI_AWLOCK),
        .S_AXI_HP0_AWPROT(axi_memory_smc_M00_AXI_AWPROT),
        .S_AXI_HP0_AWQOS(axi_memory_smc_M00_AXI_AWQOS),
        .S_AXI_HP0_AWREADY(axi_memory_smc_M00_AXI_AWREADY),
        .S_AXI_HP0_AWSIZE(axi_memory_smc_M00_AXI_AWSIZE),
        .S_AXI_HP0_AWVALID(axi_memory_smc_M00_AXI_AWVALID),
        .S_AXI_HP0_BREADY(axi_memory_smc_M00_AXI_BREADY),
        .S_AXI_HP0_BRESP(axi_memory_smc_M00_AXI_BRESP),
        .S_AXI_HP0_BVALID(axi_memory_smc_M00_AXI_BVALID),
        .S_AXI_HP0_RDATA(axi_memory_smc_M00_AXI_RDATA),
        .S_AXI_HP0_RDISSUECAP1_EN(1'b0),
        .S_AXI_HP0_RLAST(axi_memory_smc_M00_AXI_RLAST),
        .S_AXI_HP0_RREADY(axi_memory_smc_M00_AXI_RREADY),
        .S_AXI_HP0_RRESP(axi_memory_smc_M00_AXI_RRESP),
        .S_AXI_HP0_RVALID(axi_memory_smc_M00_AXI_RVALID),
        .S_AXI_HP0_WDATA(axi_memory_smc_M00_AXI_WDATA),
        .S_AXI_HP0_WID({1'b0,1'b0,1'b0,1'b0,1'b0,1'b0}),
        .S_AXI_HP0_WLAST(axi_memory_smc_M00_AXI_WLAST),
        .S_AXI_HP0_WREADY(axi_memory_smc_M00_AXI_WREADY),
        .S_AXI_HP0_WRISSUECAP1_EN(1'b0),
        .S_AXI_HP0_WSTRB(axi_memory_smc_M00_AXI_WSTRB),
        .S_AXI_HP0_WVALID(axi_memory_smc_M00_AXI_WVALID),
        .USB0_VBUS_PWRFAULT(1'b0));
endmodule
