---
title: "ASK 接收模块资料预览"
description: ""
seoTitle: ""
image: ""
---

- 状态：未审核、未发布；工程审核负责人：NiceRF Team。
- 计划路径：`products/ask/receivers/`。
- 来源：[SRX882S 产品页](https://www.nicerf.com/ask-modules/superheterodyne-receiver-srx882s.html)及[规格书 V1.0](https://www.nicerf.com/pdf/srx882s-micropower-superheterodyne-receiver-module-v1.0.pdf)；[SRX883Pro 产品页](https://www.nicerf.com/ask-modules/ask-receiver-module-srx883pro.html)及[规格书 V1.1](https://www.nicerf.com/pdf/srx883pro-ce-certified-ask-receiver-module-v1.1.pdf)；[SRX885 产品页](https://www.nicerf.com/ask-modules/ask-receiver-module-srx885.html)及[规格书](https://www.nicerf.com/pdf/srx885-ask-multi-function-decoding-receiver-module-v1.0.pdf)；[SRX887 产品页](https://www.nicerf.com/ask-modules/ask-receiver-module-srx887.html)及[规格书 V3.0](https://www.nicerf.com/pdf/srx887-micropower-superheterodyne-receiver-v3.0.pdf)。SRX885 文件名标 V1.0，正文页脚标 V2.2，版本待核。

## 型号与频段范围

本草稿分别整理 SRX882S、SRX883Pro、SRX885 和 SRX887 四款接收模块。规格书描述 315 / 433 MHz 版本；实际订货频率、编码方式和与发射端的互通尚未实测，不能假设单台模块自动覆盖两个频段。

SRX882S 规格书第 5 页列出 SRX882S-315、SRX882S-433；SRX883Pro 第 5 页列出 SRX883Pro-315、SRX883Pro-433；SRX887 第 5 页列出 SRX887-315、SRX887-433。具体实物、证书及频点需核对。

| 项目 | SRX882S | SRX883Pro | SRX885 | SRX887 |
| --- | --- | --- | --- | --- |
| 工作电压 | 2.0–5.5 V，典型 3 V | 2.0–5.5 V，典型 3.3 V | 2.8–5.5 V，典型 3 V | 3.0–5.5 V，典型 5 V |
| 灵敏度摘录 | −107 dBm，1 kbps | −111 dBm，1 kbps | −115 dBm，1 kbps | 表中列 −107 / −110 dBm，1 kbps；列序待核 |
| 输出 | DATA | DATA | D0–D3，D3 可作串口输出 | DATA |
| 来源 | 规格书第 3–4 页 | 规格书第 3–4 页 | 规格书第 3–4 页 | 规格书第 3–4 页 |

## 控制与输出差异

下列为各规格书的原文摘录，实际硬件、负载、控制时序和接线仍需确认。

| 型号 | 规格书引脚与工作说明 |
| --- | --- |
| SRX882S | 第 4 页列 3 VCC、4 CS、5 DATA；CS 高电平工作、低电平休眠。1、7 脚均标 ANT，具体使用方式待核。 |
| SRX883Pro | 第 4 页列 1 VCC、2 CS、3 DATA、6 ANT；CS 低电平工作、高电平休眠。 |
| SRX885 | 第 4 页列 1 VCC、3 / 4 / 6 / 7 为 D2 / D3 / D1 / D0、5 PAIR、9 ANT；其解码、学习及输出模式需按实际编码器验证。 |
| SRX887 | 第 4 页列 3 VCC、4 CS、5 DATA、1 ANT；CS 低电平工作、高电平休眠。 |

SRX882S 与 SRX883Pro / SRX887 的 CS 电平说明相反，不能直接照搬控制程序。SRX885 规格书第 3 页描述多种解码和输出模式，但不代表与所有遥控器或 ASK 发射器兼容。

## 待工程核对

- SRX882S 规格书页眉和文件名为 SRX882S，第 3 页概述却写 SRX882；需确认文件适用型号，以及第 4 页两处 ANT 引脚的实际用途。
- SRX885 文件名标 V1.0，正文页脚为 V2.2；确认文件版本、配对方式、输出模式及适用发射端。
- SRX887 第 4 页灵敏度行的典型值和最大值列序需核对。四款的供电、CS 逻辑、信号电平及实际频段均需实测。
- 规格书提及的 STX 系列及认证仅为来源线索；具体发射型号、编码、频点、天线、证书及地区适用性均未审核。
