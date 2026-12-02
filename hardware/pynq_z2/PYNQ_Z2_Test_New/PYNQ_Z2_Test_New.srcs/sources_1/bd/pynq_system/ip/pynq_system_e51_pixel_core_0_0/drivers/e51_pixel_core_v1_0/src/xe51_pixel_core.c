// ==============================================================
// Vitis HLS - High-Level Synthesis from C, C++ and OpenCL v2025.2 (64-bit)
// Tool Version Limit: 2025.11
// Copyright 1986-2022 Xilinx, Inc. All Rights Reserved.
// Copyright 2022-2025 Advanced Micro Devices, Inc. All Rights Reserved.
// 
// ==============================================================
/***************************** Include Files *********************************/
#include "xe51_pixel_core.h"

/************************** Function Implementation *************************/
#ifndef __linux__
int XE51_pixel_core_CfgInitialize(XE51_pixel_core *InstancePtr, XE51_pixel_core_Config *ConfigPtr) {
    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(ConfigPtr != NULL);

    InstancePtr->Control_BaseAddress = ConfigPtr->Control_BaseAddress;
    InstancePtr->IsReady = XIL_COMPONENT_IS_READY;

    return XST_SUCCESS;
}
#endif

void XE51_pixel_core_Start(XE51_pixel_core *InstancePtr) {
    u32 Data;

    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Data = XE51_pixel_core_ReadReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_AP_CTRL) & 0x80;
    XE51_pixel_core_WriteReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_AP_CTRL, Data | 0x01);
}

u32 XE51_pixel_core_IsDone(XE51_pixel_core *InstancePtr) {
    u32 Data;

    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Data = XE51_pixel_core_ReadReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_AP_CTRL);
    return (Data >> 1) & 0x1;
}

u32 XE51_pixel_core_IsIdle(XE51_pixel_core *InstancePtr) {
    u32 Data;

    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Data = XE51_pixel_core_ReadReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_AP_CTRL);
    return (Data >> 2) & 0x1;
}

u32 XE51_pixel_core_IsReady(XE51_pixel_core *InstancePtr) {
    u32 Data;

    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Data = XE51_pixel_core_ReadReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_AP_CTRL);
    // check ap_start to see if the pcore is ready for next input
    return !(Data & 0x1);
}

void XE51_pixel_core_EnableAutoRestart(XE51_pixel_core *InstancePtr) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XE51_pixel_core_WriteReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_AP_CTRL, 0x80);
}

void XE51_pixel_core_DisableAutoRestart(XE51_pixel_core *InstancePtr) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XE51_pixel_core_WriteReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_AP_CTRL, 0);
}

void XE51_pixel_core_Set_rgb(XE51_pixel_core *InstancePtr, u64 Data) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XE51_pixel_core_WriteReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_RGB_DATA, (u32)(Data));
    XE51_pixel_core_WriteReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_RGB_DATA + 4, (u32)(Data >> 32));
}

u64 XE51_pixel_core_Get_rgb(XE51_pixel_core *InstancePtr) {
    u64 Data;

    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Data = XE51_pixel_core_ReadReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_RGB_DATA);
    Data += (u64)XE51_pixel_core_ReadReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_RGB_DATA + 4) << 32;
    return Data;
}

void XE51_pixel_core_Set_atmospheric_map(XE51_pixel_core *InstancePtr, u64 Data) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XE51_pixel_core_WriteReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_ATMOSPHERIC_MAP_DATA, (u32)(Data));
    XE51_pixel_core_WriteReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_ATMOSPHERIC_MAP_DATA + 4, (u32)(Data >> 32));
}

u64 XE51_pixel_core_Get_atmospheric_map(XE51_pixel_core *InstancePtr) {
    u64 Data;

    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Data = XE51_pixel_core_ReadReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_ATMOSPHERIC_MAP_DATA);
    Data += (u64)XE51_pixel_core_ReadReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_ATMOSPHERIC_MAP_DATA + 4) << 32;
    return Data;
}

void XE51_pixel_core_Set_transmission(XE51_pixel_core *InstancePtr, u64 Data) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XE51_pixel_core_WriteReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_TRANSMISSION_DATA, (u32)(Data));
    XE51_pixel_core_WriteReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_TRANSMISSION_DATA + 4, (u32)(Data >> 32));
}

u64 XE51_pixel_core_Get_transmission(XE51_pixel_core *InstancePtr) {
    u64 Data;

    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Data = XE51_pixel_core_ReadReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_TRANSMISSION_DATA);
    Data += (u64)XE51_pixel_core_ReadReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_TRANSMISSION_DATA + 4) << 32;
    return Data;
}

void XE51_pixel_core_Set_output_r(XE51_pixel_core *InstancePtr, u64 Data) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XE51_pixel_core_WriteReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_OUTPUT_R_DATA, (u32)(Data));
    XE51_pixel_core_WriteReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_OUTPUT_R_DATA + 4, (u32)(Data >> 32));
}

u64 XE51_pixel_core_Get_output_r(XE51_pixel_core *InstancePtr) {
    u64 Data;

    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Data = XE51_pixel_core_ReadReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_OUTPUT_R_DATA);
    Data += (u64)XE51_pixel_core_ReadReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_OUTPUT_R_DATA + 4) << 32;
    return Data;
}

void XE51_pixel_core_Set_width(XE51_pixel_core *InstancePtr, u32 Data) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XE51_pixel_core_WriteReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_WIDTH_DATA, Data);
}

u32 XE51_pixel_core_Get_width(XE51_pixel_core *InstancePtr) {
    u32 Data;

    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Data = XE51_pixel_core_ReadReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_WIDTH_DATA);
    return Data;
}

void XE51_pixel_core_Set_height(XE51_pixel_core *InstancePtr, u32 Data) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XE51_pixel_core_WriteReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_HEIGHT_DATA, Data);
}

u32 XE51_pixel_core_Get_height(XE51_pixel_core *InstancePtr) {
    u32 Data;

    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Data = XE51_pixel_core_ReadReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_HEIGHT_DATA);
    return Data;
}

void XE51_pixel_core_Set_mode(XE51_pixel_core *InstancePtr, u32 Data) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XE51_pixel_core_WriteReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_MODE_DATA, Data);
}

u32 XE51_pixel_core_Get_mode(XE51_pixel_core *InstancePtr) {
    u32 Data;

    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Data = XE51_pixel_core_ReadReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_MODE_DATA);
    return Data;
}

void XE51_pixel_core_Set_a_far_r(XE51_pixel_core *InstancePtr, u32 Data) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XE51_pixel_core_WriteReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_A_FAR_R_DATA, Data);
}

u32 XE51_pixel_core_Get_a_far_r(XE51_pixel_core *InstancePtr) {
    u32 Data;

    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Data = XE51_pixel_core_ReadReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_A_FAR_R_DATA);
    return Data;
}

void XE51_pixel_core_Set_a_far_g(XE51_pixel_core *InstancePtr, u32 Data) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XE51_pixel_core_WriteReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_A_FAR_G_DATA, Data);
}

u32 XE51_pixel_core_Get_a_far_g(XE51_pixel_core *InstancePtr) {
    u32 Data;

    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Data = XE51_pixel_core_ReadReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_A_FAR_G_DATA);
    return Data;
}

void XE51_pixel_core_Set_a_far_b(XE51_pixel_core *InstancePtr, u32 Data) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XE51_pixel_core_WriteReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_A_FAR_B_DATA, Data);
}

u32 XE51_pixel_core_Get_a_far_b(XE51_pixel_core *InstancePtr) {
    u32 Data;

    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Data = XE51_pixel_core_ReadReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_A_FAR_B_DATA);
    return Data;
}

void XE51_pixel_core_Set_a_near_r(XE51_pixel_core *InstancePtr, u32 Data) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XE51_pixel_core_WriteReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_A_NEAR_R_DATA, Data);
}

u32 XE51_pixel_core_Get_a_near_r(XE51_pixel_core *InstancePtr) {
    u32 Data;

    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Data = XE51_pixel_core_ReadReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_A_NEAR_R_DATA);
    return Data;
}

void XE51_pixel_core_Set_a_near_g(XE51_pixel_core *InstancePtr, u32 Data) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XE51_pixel_core_WriteReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_A_NEAR_G_DATA, Data);
}

u32 XE51_pixel_core_Get_a_near_g(XE51_pixel_core *InstancePtr) {
    u32 Data;

    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Data = XE51_pixel_core_ReadReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_A_NEAR_G_DATA);
    return Data;
}

void XE51_pixel_core_Set_a_near_b(XE51_pixel_core *InstancePtr, u32 Data) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XE51_pixel_core_WriteReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_A_NEAR_B_DATA, Data);
}

u32 XE51_pixel_core_Get_a_near_b(XE51_pixel_core *InstancePtr) {
    u32 Data;

    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Data = XE51_pixel_core_ReadReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_A_NEAR_B_DATA);
    return Data;
}

void XE51_pixel_core_Set_i_max(XE51_pixel_core *InstancePtr, u32 Data) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XE51_pixel_core_WriteReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_I_MAX_DATA, Data);
}

u32 XE51_pixel_core_Get_i_max(XE51_pixel_core *InstancePtr) {
    u32 Data;

    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Data = XE51_pixel_core_ReadReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_I_MAX_DATA);
    return Data;
}

void XE51_pixel_core_Set_omega(XE51_pixel_core *InstancePtr, u32 Data) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XE51_pixel_core_WriteReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_OMEGA_DATA, Data);
}

u32 XE51_pixel_core_Get_omega(XE51_pixel_core *InstancePtr) {
    u32 Data;

    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Data = XE51_pixel_core_ReadReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_OMEGA_DATA);
    return Data;
}

void XE51_pixel_core_Set_t_min(XE51_pixel_core *InstancePtr, u32 Data) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XE51_pixel_core_WriteReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_T_MIN_DATA, Data);
}

u32 XE51_pixel_core_Get_t_min(XE51_pixel_core *InstancePtr) {
    u32 Data;

    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Data = XE51_pixel_core_ReadReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_T_MIN_DATA);
    return Data;
}

void XE51_pixel_core_Set_chroma_strength(XE51_pixel_core *InstancePtr, u32 Data) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XE51_pixel_core_WriteReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_CHROMA_STRENGTH_DATA, Data);
}

u32 XE51_pixel_core_Get_chroma_strength(XE51_pixel_core *InstancePtr) {
    u32 Data;

    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Data = XE51_pixel_core_ReadReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_CHROMA_STRENGTH_DATA);
    return Data;
}

void XE51_pixel_core_InterruptGlobalEnable(XE51_pixel_core *InstancePtr) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XE51_pixel_core_WriteReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_GIE, 1);
}

void XE51_pixel_core_InterruptGlobalDisable(XE51_pixel_core *InstancePtr) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XE51_pixel_core_WriteReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_GIE, 0);
}

void XE51_pixel_core_InterruptEnable(XE51_pixel_core *InstancePtr, u32 Mask) {
    u32 Register;

    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Register =  XE51_pixel_core_ReadReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_IER);
    XE51_pixel_core_WriteReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_IER, Register | Mask);
}

void XE51_pixel_core_InterruptDisable(XE51_pixel_core *InstancePtr, u32 Mask) {
    u32 Register;

    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    Register =  XE51_pixel_core_ReadReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_IER);
    XE51_pixel_core_WriteReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_IER, Register & (~Mask));
}

void XE51_pixel_core_InterruptClear(XE51_pixel_core *InstancePtr, u32 Mask) {
    Xil_AssertVoid(InstancePtr != NULL);
    Xil_AssertVoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    XE51_pixel_core_WriteReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_ISR, Mask);
}

u32 XE51_pixel_core_InterruptGetEnabled(XE51_pixel_core *InstancePtr) {
    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    return XE51_pixel_core_ReadReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_IER);
}

u32 XE51_pixel_core_InterruptGetStatus(XE51_pixel_core *InstancePtr) {
    Xil_AssertNonvoid(InstancePtr != NULL);
    Xil_AssertNonvoid(InstancePtr->IsReady == XIL_COMPONENT_IS_READY);

    return XE51_pixel_core_ReadReg(InstancePtr->Control_BaseAddress, XE51_PIXEL_CORE_CONTROL_ADDR_ISR);
}

