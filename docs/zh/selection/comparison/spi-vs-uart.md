---
title: SPI 与 UART 模块怎么选
description: 从主机开发、接线和配置要求比较常见接口。
---

:::caution[预览内容]
具体型号的接口电平、供电和功能须核对其规格书；本页尚待工程审核。
:::

| 需要确认的问题 | SPI 射频模块 | UART 数传模块 |
| --- | --- | --- |
| 主机接口 | 通常由主机通过时钟、数据和片选信号与器件通信 | 通常通过发送和接收引脚交换异步串行数据 |
| 软件工作 | 需要按器件协议实现驱动、初始化和收发控制 | 根据产品提供的透传方式或配置指令开发；具体能力因型号而异 |
| 调试重点 | 电平、接线、时钟模式、时序及设备状态 | 电平或接口标准、接线、波特率、数据位、校验位和停止位 |

SPI 和 UART 指主机接口，本身不说明无线调制方式、频段或组网能力。不同产品可能使用 USB、RS232 等接口，不能仅凭“数传”判断接线方法。

1. 确定主机能提供哪些接口及允许的开发工作量。
2. 对照目标型号规格书核对接口标准、电平、供电及所需控制信号。
3. 按距离、速率、功耗和组网需求比较产品，验证实际使用条件。

相关入口：[LoRa SPI 产品](/wiki/zh/products/lora/spi/) · [无线数传产品](/wiki/zh/products/wireless-uart/)。

参考：[Analog Devices SPI 入门](https://www.analog.com/en/resources/analog-dialogue/articles/introduction-to-spi-interface.html) · [Analog Devices UART 基础](https://www.analog.com/en/resources/analog-dialogue/articles/uart-a-hardware-communication-protocol.html)。
