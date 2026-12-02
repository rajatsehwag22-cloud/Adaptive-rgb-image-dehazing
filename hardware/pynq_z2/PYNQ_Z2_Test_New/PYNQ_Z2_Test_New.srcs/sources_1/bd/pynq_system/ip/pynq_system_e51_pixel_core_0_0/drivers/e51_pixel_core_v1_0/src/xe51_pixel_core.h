// ==============================================================
// Vitis HLS - High-Level Synthesis from C, C++ and OpenCL v2025.2 (64-bit)
// Tool Version Limit: 2025.11
// Copyright 1986-2022 Xilinx, Inc. All Rights Reserved.
// Copyright 2022-2025 Advanced Micro Devices, Inc. All Rights Reserved.
// 
// ==============================================================
#ifndef XE51_PIXEL_CORE_H
#define XE51_PIXEL_CORE_H

#ifdef __cplusplus
extern "C" {
#endif

/***************************** Include Files *********************************/
#ifndef __linux__
#include "xil_types.h"
#include "xil_assert.h"
#include "xstatus.h"
#include "xil_io.h"
#else
#include <stdint.h>
#include <assert.h>
#include <dirent.h>
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>
#include <stddef.h>
#endif
#include "xe51_pixel_core_hw.h"

/**************************** Type Definitions ******************************/
#ifdef __linux__
typedef uint8_t u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;
#else
typedef struct {
#ifdef SDT
    char *Name;
#else
    u16 DeviceId;
#endif
    u64 Control_BaseAddress;
} XE51_pixel_core_Config;
#endif

typedef struct {
    u64 Control_BaseAddress;
    u32 IsReady;
} XE51_pixel_core;

typedef u32 word_type;

/***************** Macros (Inline Functions) Definitions *********************/
#ifndef __linux__
#define XE51_pixel_core_WriteReg(BaseAddress, RegOffset, Data) \
    Xil_Out32((BaseAddress) + (RegOffset), (u32)(Data))
#define XE51_pixel_core_ReadReg(BaseAddress, RegOffset) \
    Xil_In32((BaseAddress) + (RegOffset))
#else
#define XE51_pixel_core_WriteReg(BaseAddress, RegOffset, Data) \
    *(volatile u32*)((BaseAddress) + (RegOffset)) = (u32)(Data)
#define XE51_pixel_core_ReadReg(BaseAddress, RegOffset) \
    *(volatile u32*)((BaseAddress) + (RegOffset))

#define Xil_AssertVoid(expr)    assert(expr)
#define Xil_AssertNonvoid(expr) assert(expr)

#define XST_SUCCESS             0
#define XST_DEVICE_NOT_FOUND    2
#define XST_OPEN_DEVICE_FAILED  3
#define XIL_COMPONENT_IS_READY  1
#endif

/************************** Function Prototypes *****************************/
#ifndef __linux__
#ifdef SDT
int XE51_pixel_core_Initialize(XE51_pixel_core *InstancePtr, UINTPTR BaseAddress);
XE51_pixel_core_Config* XE51_pixel_core_LookupConfig(UINTPTR BaseAddress);
#else
int XE51_pixel_core_Initialize(XE51_pixel_core *InstancePtr, u16 DeviceId);
XE51_pixel_core_Config* XE51_pixel_core_LookupConfig(u16 DeviceId);
#endif
int XE51_pixel_core_CfgInitialize(XE51_pixel_core *InstancePtr, XE51_pixel_core_Config *ConfigPtr);
#else
int XE51_pixel_core_Initialize(XE51_pixel_core *InstancePtr, const char* InstanceName);
int XE51_pixel_core_Release(XE51_pixel_core *InstancePtr);
#endif

void XE51_pixel_core_Start(XE51_pixel_core *InstancePtr);
u32 XE51_pixel_core_IsDone(XE51_pixel_core *InstancePtr);
u32 XE51_pixel_core_IsIdle(XE51_pixel_core *InstancePtr);
u32 XE51_pixel_core_IsReady(XE51_pixel_core *InstancePtr);
void XE51_pixel_core_EnableAutoRestart(XE51_pixel_core *InstancePtr);
void XE51_pixel_core_DisableAutoRestart(XE51_pixel_core *InstancePtr);

void XE51_pixel_core_Set_rgb(XE51_pixel_core *InstancePtr, u64 Data);
u64 XE51_pixel_core_Get_rgb(XE51_pixel_core *InstancePtr);
void XE51_pixel_core_Set_atmospheric_map(XE51_pixel_core *InstancePtr, u64 Data);
u64 XE51_pixel_core_Get_atmospheric_map(XE51_pixel_core *InstancePtr);
void XE51_pixel_core_Set_transmission(XE51_pixel_core *InstancePtr, u64 Data);
u64 XE51_pixel_core_Get_transmission(XE51_pixel_core *InstancePtr);
void XE51_pixel_core_Set_output_r(XE51_pixel_core *InstancePtr, u64 Data);
u64 XE51_pixel_core_Get_output_r(XE51_pixel_core *InstancePtr);
void XE51_pixel_core_Set_width(XE51_pixel_core *InstancePtr, u32 Data);
u32 XE51_pixel_core_Get_width(XE51_pixel_core *InstancePtr);
void XE51_pixel_core_Set_height(XE51_pixel_core *InstancePtr, u32 Data);
u32 XE51_pixel_core_Get_height(XE51_pixel_core *InstancePtr);
void XE51_pixel_core_Set_mode(XE51_pixel_core *InstancePtr, u32 Data);
u32 XE51_pixel_core_Get_mode(XE51_pixel_core *InstancePtr);
void XE51_pixel_core_Set_a_far_r(XE51_pixel_core *InstancePtr, u32 Data);
u32 XE51_pixel_core_Get_a_far_r(XE51_pixel_core *InstancePtr);
void XE51_pixel_core_Set_a_far_g(XE51_pixel_core *InstancePtr, u32 Data);
u32 XE51_pixel_core_Get_a_far_g(XE51_pixel_core *InstancePtr);
void XE51_pixel_core_Set_a_far_b(XE51_pixel_core *InstancePtr, u32 Data);
u32 XE51_pixel_core_Get_a_far_b(XE51_pixel_core *InstancePtr);
void XE51_pixel_core_Set_a_near_r(XE51_pixel_core *InstancePtr, u32 Data);
u32 XE51_pixel_core_Get_a_near_r(XE51_pixel_core *InstancePtr);
void XE51_pixel_core_Set_a_near_g(XE51_pixel_core *InstancePtr, u32 Data);
u32 XE51_pixel_core_Get_a_near_g(XE51_pixel_core *InstancePtr);
void XE51_pixel_core_Set_a_near_b(XE51_pixel_core *InstancePtr, u32 Data);
u32 XE51_pixel_core_Get_a_near_b(XE51_pixel_core *InstancePtr);
void XE51_pixel_core_Set_i_max(XE51_pixel_core *InstancePtr, u32 Data);
u32 XE51_pixel_core_Get_i_max(XE51_pixel_core *InstancePtr);
void XE51_pixel_core_Set_omega(XE51_pixel_core *InstancePtr, u32 Data);
u32 XE51_pixel_core_Get_omega(XE51_pixel_core *InstancePtr);
void XE51_pixel_core_Set_t_min(XE51_pixel_core *InstancePtr, u32 Data);
u32 XE51_pixel_core_Get_t_min(XE51_pixel_core *InstancePtr);
void XE51_pixel_core_Set_chroma_strength(XE51_pixel_core *InstancePtr, u32 Data);
u32 XE51_pixel_core_Get_chroma_strength(XE51_pixel_core *InstancePtr);

void XE51_pixel_core_InterruptGlobalEnable(XE51_pixel_core *InstancePtr);
void XE51_pixel_core_InterruptGlobalDisable(XE51_pixel_core *InstancePtr);
void XE51_pixel_core_InterruptEnable(XE51_pixel_core *InstancePtr, u32 Mask);
void XE51_pixel_core_InterruptDisable(XE51_pixel_core *InstancePtr, u32 Mask);
void XE51_pixel_core_InterruptClear(XE51_pixel_core *InstancePtr, u32 Mask);
u32 XE51_pixel_core_InterruptGetEnabled(XE51_pixel_core *InstancePtr);
u32 XE51_pixel_core_InterruptGetStatus(XE51_pixel_core *InstancePtr);

#ifdef __cplusplus
}
#endif

#endif
