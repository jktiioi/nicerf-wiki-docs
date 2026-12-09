---
title: LoRa 与 LoRaWAN 的区别
---

:::caution[预览内容]
具体产品是否提供 LoRaWAN 协议、网关或节点功能，须以其规格书及固件版本为准。本页尚待工程审核。
:::

LoRa 描述无线物理层调制技术；LoRaWAN 是规定网络通信方式的协议和系统架构。使用 LoRa 射频芯片或模块，不自动意味着产品具备 LoRaWAN 入网功能。

| 对比 | LoRa 点对点产品 | LoRaWAN 系统 |
| --- | --- | --- |
| 关注点 | 设备之间的无线链路与应用协议 | 终端、网关和网络服务器之间的通信 |
| 需要核对 | 双方的频段、无线参数、协议和接口 | 设备、网关、网络服务、区域参数及入网配置 |
| 常见选择依据 | 自行控制链路及应用通信方式 | 需要采用 LoRaWAN 网络与配套基础设施 |

实际频段和发射条件必须符合使用地区的规定，不应将某一频段视为全球通用。

查看 [LoRa 射频模块](/wiki/zh/products/lora/)、[LoRa 数传模块](/wiki/zh/products/wireless-uart/lora-uart/)和 [LoRaWAN 网关与节点](/wiki/zh/products/lorawan/)。

需要了解节点如何接入网络服务，可查看[连接 The Things Stack 或 ChirpStack](/wiki/zh/guides/lorawan/ttn-chirpstack-integration/)。

参考：[LoRa Alliance：LoRa 与 LoRaWAN](https://resources.lora-alliance.org/infographic/lora-and-lorawan) · [LoRaWAN 网络说明](https://lora-alliance.org/about-lorawan-old/)。
