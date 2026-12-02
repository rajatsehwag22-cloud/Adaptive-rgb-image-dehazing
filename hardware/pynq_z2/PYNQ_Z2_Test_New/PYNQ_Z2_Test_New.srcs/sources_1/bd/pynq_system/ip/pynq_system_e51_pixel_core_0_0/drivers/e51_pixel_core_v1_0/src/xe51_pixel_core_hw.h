// ==============================================================
// Vitis HLS - High-Level Synthesis from C, C++ and OpenCL v2025.2 (64-bit)
// Tool Version Limit: 2025.11
// Copyright 1986-2022 Xilinx, Inc. All Rights Reserved.
// Copyright 2022-2025 Advanced Micro Devices, Inc. All Rights Reserved.
// 
// ==============================================================
// control
// 0x00 : Control signals
//        bit 0  - ap_start (Read/Write/COH)
//        bit 1  - ap_done (Read/COR)
//        bit 2  - ap_idle (Read)
//        bit 3  - ap_ready (Read/COR)
//        bit 7  - auto_restart (Read/Write)
//        bit 9  - interrupt (Read)
//        others - reserved
// 0x04 : Global Interrupt Enable Register
//        bit 0  - Global Interrupt Enable (Read/Write)
//        others - reserved
// 0x08 : IP Interrupt Enable Register (Read/Write)
//        bit 0 - enable ap_done interrupt (Read/Write)
//        bit 1 - enable ap_ready interrupt (Read/Write)
//        others - reserved
// 0x0c : IP Interrupt Status Register (Read/TOW)
//        bit 0 - ap_done (Read/TOW)
//        bit 1 - ap_ready (Read/TOW)
//        others - reserved
// 0x10 : Data signal of rgb
//        bit 31~0 - rgb[31:0] (Read/Write)
// 0x14 : Data signal of rgb
//        bit 31~0 - rgb[63:32] (Read/Write)
// 0x18 : reserved
// 0x1c : Data signal of atmospheric_map
//        bit 31~0 - atmospheric_map[31:0] (Read/Write)
// 0x20 : Data signal of atmospheric_map
//        bit 31~0 - atmospheric_map[63:32] (Read/Write)
// 0x24 : reserved
// 0x28 : Data signal of transmission
//        bit 31~0 - transmission[31:0] (Read/Write)
// 0x2c : Data signal of transmission
//        bit 31~0 - transmission[63:32] (Read/Write)
// 0x30 : reserved
// 0x34 : Data signal of output_r
//        bit 31~0 - output_r[31:0] (Read/Write)
// 0x38 : Data signal of output_r
//        bit 31~0 - output_r[63:32] (Read/Write)
// 0x3c : reserved
// 0x40 : Data signal of width
//        bit 31~0 - width[31:0] (Read/Write)
// 0x44 : reserved
// 0x48 : Data signal of height
//        bit 31~0 - height[31:0] (Read/Write)
// 0x4c : reserved
// 0x50 : Data signal of mode
//        bit 31~0 - mode[31:0] (Read/Write)
// 0x54 : reserved
// 0x58 : Data signal of a_far_r
//        bit 31~0 - a_far_r[31:0] (Read/Write)
// 0x5c : reserved
// 0x60 : Data signal of a_far_g
//        bit 31~0 - a_far_g[31:0] (Read/Write)
// 0x64 : reserved
// 0x68 : Data signal of a_far_b
//        bit 31~0 - a_far_b[31:0] (Read/Write)
// 0x6c : reserved
// 0x70 : Data signal of a_near_r
//        bit 31~0 - a_near_r[31:0] (Read/Write)
// 0x74 : reserved
// 0x78 : Data signal of a_near_g
//        bit 31~0 - a_near_g[31:0] (Read/Write)
// 0x7c : reserved
// 0x80 : Data signal of a_near_b
//        bit 31~0 - a_near_b[31:0] (Read/Write)
// 0x84 : reserved
// 0x88 : Data signal of i_max
//        bit 31~0 - i_max[31:0] (Read/Write)
// 0x8c : reserved
// 0x90 : Data signal of omega
//        bit 31~0 - omega[31:0] (Read/Write)
// 0x94 : reserved
// 0x98 : Data signal of t_min
//        bit 31~0 - t_min[31:0] (Read/Write)
// 0x9c : reserved
// 0xa0 : Data signal of chroma_strength
//        bit 31~0 - chroma_strength[31:0] (Read/Write)
// 0xa4 : reserved
// (SC = Self Clear, COR = Clear on Read, TOW = Toggle on Write, COH = Clear on Handshake)

#define XE51_PIXEL_CORE_CONTROL_ADDR_AP_CTRL              0x00
#define XE51_PIXEL_CORE_CONTROL_ADDR_GIE                  0x04
#define XE51_PIXEL_CORE_CONTROL_ADDR_IER                  0x08
#define XE51_PIXEL_CORE_CONTROL_ADDR_ISR                  0x0c
#define XE51_PIXEL_CORE_CONTROL_ADDR_RGB_DATA             0x10
#define XE51_PIXEL_CORE_CONTROL_BITS_RGB_DATA             64
#define XE51_PIXEL_CORE_CONTROL_ADDR_ATMOSPHERIC_MAP_DATA 0x1c
#define XE51_PIXEL_CORE_CONTROL_BITS_ATMOSPHERIC_MAP_DATA 64
#define XE51_PIXEL_CORE_CONTROL_ADDR_TRANSMISSION_DATA    0x28
#define XE51_PIXEL_CORE_CONTROL_BITS_TRANSMISSION_DATA    64
#define XE51_PIXEL_CORE_CONTROL_ADDR_OUTPUT_R_DATA        0x34
#define XE51_PIXEL_CORE_CONTROL_BITS_OUTPUT_R_DATA        64
#define XE51_PIXEL_CORE_CONTROL_ADDR_WIDTH_DATA           0x40
#define XE51_PIXEL_CORE_CONTROL_BITS_WIDTH_DATA           32
#define XE51_PIXEL_CORE_CONTROL_ADDR_HEIGHT_DATA          0x48
#define XE51_PIXEL_CORE_CONTROL_BITS_HEIGHT_DATA          32
#define XE51_PIXEL_CORE_CONTROL_ADDR_MODE_DATA            0x50
#define XE51_PIXEL_CORE_CONTROL_BITS_MODE_DATA            32
#define XE51_PIXEL_CORE_CONTROL_ADDR_A_FAR_R_DATA         0x58
#define XE51_PIXEL_CORE_CONTROL_BITS_A_FAR_R_DATA         32
#define XE51_PIXEL_CORE_CONTROL_ADDR_A_FAR_G_DATA         0x60
#define XE51_PIXEL_CORE_CONTROL_BITS_A_FAR_G_DATA         32
#define XE51_PIXEL_CORE_CONTROL_ADDR_A_FAR_B_DATA         0x68
#define XE51_PIXEL_CORE_CONTROL_BITS_A_FAR_B_DATA         32
#define XE51_PIXEL_CORE_CONTROL_ADDR_A_NEAR_R_DATA        0x70
#define XE51_PIXEL_CORE_CONTROL_BITS_A_NEAR_R_DATA        32
#define XE51_PIXEL_CORE_CONTROL_ADDR_A_NEAR_G_DATA        0x78
#define XE51_PIXEL_CORE_CONTROL_BITS_A_NEAR_G_DATA        32
#define XE51_PIXEL_CORE_CONTROL_ADDR_A_NEAR_B_DATA        0x80
#define XE51_PIXEL_CORE_CONTROL_BITS_A_NEAR_B_DATA        32
#define XE51_PIXEL_CORE_CONTROL_ADDR_I_MAX_DATA           0x88
#define XE51_PIXEL_CORE_CONTROL_BITS_I_MAX_DATA           32
#define XE51_PIXEL_CORE_CONTROL_ADDR_OMEGA_DATA           0x90
#define XE51_PIXEL_CORE_CONTROL_BITS_OMEGA_DATA           32
#define XE51_PIXEL_CORE_CONTROL_ADDR_T_MIN_DATA           0x98
#define XE51_PIXEL_CORE_CONTROL_BITS_T_MIN_DATA           32
#define XE51_PIXEL_CORE_CONTROL_ADDR_CHROMA_STRENGTH_DATA 0xa0
#define XE51_PIXEL_CORE_CONTROL_BITS_CHROMA_STRENGTH_DATA 32

