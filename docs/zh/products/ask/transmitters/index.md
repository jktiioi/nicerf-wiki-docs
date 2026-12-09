---
title: "ASK 发射模块资料预览"
description: ""
seoTitle: ""
image: ""
---

- 状态：未审核、未发布；工程审核负责人：NiceRF Team。
- 计划路径：`products/ask/transmitters/`。
- 来源：[STX882 产品页](https://www.nicerf.com/ask-modules/433mhz-ask-transmitter-module-stx882.html)及[规格书 V2.1](https://www.nicerf.com/pdf/stx882-100mw-high-power-ask-transmitter-module-v2.1.pdf)；[STX882PRO 产品页](https://www.nicerf.com/ask-modules/ask-transmitter-module-stx882pro.html)及[规格书 V1.1](https://www.nicerf.com/pdf/stx882pro-100mw-ultra-thin-ask-transmitter-module-v1.1.pdf)；[STX883Pro 产品页](https://www.nicerf.com/ask-modules/ask-transmitter-module-stx883pro.html)及[规格书 V1.3](https://www.nicerf.com/pdf/stx883pro-ce-fcc-certified-ask-transmitter-module-v1.3.pdf)；[STX885 产品页](https://www.nicerf.com/ask-modules/ask-transmitter-module-stx885.html)及[规格书 V1.1](https://www.nicerf.com/pdf/stx885-ask-with-coded-transmitter-module-v1.1.pdf)。

## 型号与参数

本草稿分别整理 STX882、STX882PRO、STX883Pro 和 STX885。频段、供电、编码与接收端兼容性需按具体订货版本核对，不能认为同系列模块的引脚或功能可以直接替换。

| 项目 | STX882 | STX882PRO | STX883Pro | STX885 |
| --- | --- | --- | --- | --- |
| 工作电压 | 1.2–6 V，典型 3 V | 1.2–6 V，典型 3 V | 1.2–5 V，典型 3 V；第 4 页有 5.5 V 测试行，待核 | 2–3.6 V，典型 3 V |
| 功率示例 | 第 3 页：3 V 典型 15 dBm，5 V 典型 20 dBm | 第 3 页：3 V 典型 15 dBm，5 V 典型 20 dBm | 第 3 页：3.3 V 典型 10 dBm | 第 4 页：3.3 V 典型 15 dBm |
| 频段资料 | 第 3、5 页列 315 / 433 MHz 订货版本 | 第 3、5 页列 315 / 433 MHz 订货版本 | 第 3 页列 433 MHz | 第 3 页概述提 315 / 433 MHz，但功能及第 4 页参数只列 433 MHz，待核 |
| 输入 | 第 4 页列 DATA | 第 4 页列 DATA | 第 4 页列 DATA | 第 3–5 页描述 EV1527 编码及按键输入 |

STX882 规格书第 5 页列出 STX882-315、STX882-433；STX882PRO 第 5 页列出 STX882PRO-315、STX882PRO-433。各频段为订货版本，实际发射频率、功率、电源与地区要求仍需确认。

## 引脚与使用范围

以下是各规格书的引脚名称摘录，实际输入电平、天线、编码及电源能力需工程审核。

| 型号 | 引脚资料 |
| --- | --- |
| STX882 / STX882PRO | 各自规格书第 4 页均列 1 ANT、2 DATA、3 VCC、4 GND；具体外形与订货版本需分别核对。 |
| STX883Pro | 第 4 页列 1 GND、2 VCC、3 DATA、4 ANT；引脚顺序不同于 STX882。 |
| STX885 | 第 4–5 页列 1 VCC、2 / 9 GND、3–8 按键输入、10 ANT；编码和按键组合需按原手册及实物核对。 |

STX885 规格书描述 EV1527 编码功能；SRX885 规格书也提到部分编码方式，但具体版本、配对、频点和输出模式尚未做互通测试，不能据此承诺兼容。

## 待工程核对

- STX883Pro 第 3 页电源范围上限写 5 V，第 4 页电压功率表却含 5.5 V 数据；需确认适用版本与允许范围。
- STX885 第 3 页概述提及 315 / 433 MHz，功能栏及第 4 页参数只列 433 MHz；需确认 315 MHz 版本及其参数。
- STX882 / STX882PRO 的功率随供电变化，不能将 5 V 测试值套用至其他电压；四款的电源峰值、输入电平、天线及发射设置均未实测。
- 官网与规格书中的认证、编码和配套描述需逐型号核对；与各接收器的频点、协议及实际互通尚未验证。
