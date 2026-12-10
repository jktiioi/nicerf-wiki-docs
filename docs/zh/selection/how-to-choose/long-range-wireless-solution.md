---
title: "远距离无线数据传输"
description: "梳理远距离无线数据传输的距离、遮挡、速率、稳定性与接口选型条件。"
seoTitle: ""
image: ""
---

:::caution[预览内容]
此页用于整理选型条件，尚待工程审核；不保证具体型号在现场达到某个距离。
:::

## 先明确使用条件

记录目标距离、建筑或地形遮挡、天线安装位置、设备数量、数据量、发送频率、延迟要求、电源和预算。说明使用国家或地区，核对适用的频率、发射功率和其他监管条件。

## 确定系统与接口

1. 确认是设备之间直接通信，还是需要网关、网络服务器与集中管理；参考 [LoRa 与 LoRaWAN 的区别](/wiki/zh/selection/comparison/lora-vs-lorawan/)。
2. 核对两端产品的实际频段、无线参数和协议是否兼容。Mesh 或星型组网能力必须具体到型号、固件和使用条件。
3. 根据主机接口、接线和开发能力选择 SPI 射频模块、UART 数传模块或无线 SoC，参考 [SPI、UART 与无线 SoC 怎么选](/wiki/zh/selection/comparison/spi-uart-vs-soc/)。
4. 对照规格书确认供电、发射电流、天线、数据率和硬件限制。不要把某个型号的最大宣传距离当成现场可靠覆盖范围。

## 在现场验证

在预期安装环境下测试，记录天线、频点、功率、配置、距离、遮挡和发送接收计数。按[通信距离测试](/wiki/zh/guides/testing/wireless-range-test/)和[丢包测试](/wiki/zh/guides/testing/packet-loss-test/)记录可复现结果。

相关产品入口：[LoRa 模块](/wiki/zh/products/lora/) · [无线数传模块](/wiki/zh/products/wireless-uart/) · [LoRaWAN 网关与节点](/wiki/zh/products/lorawan/) · [天线选型](/wiki/zh/accessories/antennas/selection-guide/)。
