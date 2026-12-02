// ==============================================================
// Vitis HLS - High-Level Synthesis from C, C++ and OpenCL v2025.2 (64-bit)
// Tool Version Limit: 2025.11
// Copyright 1986-2022 Xilinx, Inc. All Rights Reserved.
// Copyright 2022-2025 Advanced Micro Devices, Inc. All Rights Reserved.
// 
// ==============================================================
#ifndef __linux__

#include "xstatus.h"
#ifdef SDT
#include "xparameters.h"
#endif
#include "xe51_pixel_core.h"

extern XE51_pixel_core_Config XE51_pixel_core_ConfigTable[];

#ifdef SDT
XE51_pixel_core_Config *XE51_pixel_core_LookupConfig(UINTPTR BaseAddress) {
	XE51_pixel_core_Config *ConfigPtr = NULL;

	int Index;

	for (Index = (u32)0x0; XE51_pixel_core_ConfigTable[Index].Name != NULL; Index++) {
		if (!BaseAddress || XE51_pixel_core_ConfigTable[Index].Control_BaseAddress == BaseAddress) {
			ConfigPtr = &XE51_pixel_core_ConfigTable[Index];
			break;
		}
	}

	return ConfigPtr;
}

int XE51_pixel_core_Initialize(XE51_pixel_core *InstancePtr, UINTPTR BaseAddress) {
	XE51_pixel_core_Config *ConfigPtr;

	Xil_AssertNonvoid(InstancePtr != NULL);

	ConfigPtr = XE51_pixel_core_LookupConfig(BaseAddress);
	if (ConfigPtr == NULL) {
		InstancePtr->IsReady = 0;
		return (XST_DEVICE_NOT_FOUND);
	}

	return XE51_pixel_core_CfgInitialize(InstancePtr, ConfigPtr);
}
#else
XE51_pixel_core_Config *XE51_pixel_core_LookupConfig(u16 DeviceId) {
	XE51_pixel_core_Config *ConfigPtr = NULL;

	int Index;

	for (Index = 0; Index < XPAR_XE51_PIXEL_CORE_NUM_INSTANCES; Index++) {
		if (XE51_pixel_core_ConfigTable[Index].DeviceId == DeviceId) {
			ConfigPtr = &XE51_pixel_core_ConfigTable[Index];
			break;
		}
	}

	return ConfigPtr;
}

int XE51_pixel_core_Initialize(XE51_pixel_core *InstancePtr, u16 DeviceId) {
	XE51_pixel_core_Config *ConfigPtr;

	Xil_AssertNonvoid(InstancePtr != NULL);

	ConfigPtr = XE51_pixel_core_LookupConfig(DeviceId);
	if (ConfigPtr == NULL) {
		InstancePtr->IsReady = 0;
		return (XST_DEVICE_NOT_FOUND);
	}

	return XE51_pixel_core_CfgInitialize(InstancePtr, ConfigPtr);
}
#endif

#endif

