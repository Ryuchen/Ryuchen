<h1 align="center">陈浩 &nbsp; / &nbsp; Ryuchen</h1>
<p align="center"><img src="assets/signal-hero.svg" width="760" alt="Ryuchen · Security Engineering & AI" /></p>
<p align="center">
  <a href="https://ryuchen.github.io/"><img src="assets/nav-blog.svg" width="121" alt="Sweet House 技术博客" /></a>
  <a href="#简体中文"><img src="assets/nav-zh.svg" width="89" alt="简体中文" /></a>
  <a href="#english"><img src="assets/nav-en.svg" width="84" alt="English" /></a>
</p>

## 简体中文

你好，我是陈浩。做安全工程时，我常常需要从一条告警回到一段流量、一份日志或者一个文件。现在写 AI 工具，我也想保留这条回去的路。读者可以点开回答里的原文，研究者可以重跑产生结论的实验。

我在北京信息科技大学学习信息管理和网络空间安全，从企业防火墙走进安全行业。平时在 [Sweet House](https://ryuchen.github.io/) 写技术文章，也会把能反复用到的[代码片段](https://ryuchen.github.io/snippet/)单独存下来。

### 最近在做的工作台

<p align="center">
  <a href="https://github.com/Ryuchen/CicadaX"><img src="assets/cicadax.svg" width="250" alt="CicadaX 禅知" /></a>
  <a href="https://github.com/Ryuchen/FireWatch"><img src="assets/firewatch.svg" width="250" alt="FireWatch 吹哨人" /></a>
  <a href="https://chatgpt.com/u/chenhaom1993"><img src="assets/ai-coding.svg" width="250" alt="Codex 与 AI 编程" /></a>
</p>

- 在 [CicadaX](https://github.com/Ryuchen/CicadaX) 里，从课程的一段原文开始，带着引文向自己选的 Agent 追问。
- 在 [FireWatch](https://github.com/Ryuchen/FireWatch) 里，用同一交易日的行情、K 线和模拟记录复盘判断。这里也记录了我怎样给 [Agent 写开发规范](https://github.com/Ryuchen/FireWatch/blob/main/Agent.md)。
- 在 [Neptune](https://github.com/Ryuchen/Neptune) 里，把已有的文件指纹和 Windows 事件整理成一份可以离线阅读的报告。

### 两个从研究生时期延续下来的问题

| 我想弄清楚的事 | 代码与实验 |
| --- | --- |
| 换一篇交易文本，模型还能认出以前没见过的实体吗？ | [Commodity-NER](https://github.com/Ryuchen/Commodity-NER) |
| 不调整操作变量，预测结果也会达标吗？ | [RON-Optimization](https://github.com/Ryuchen/RON-Optimization) |

更早的练习有 [机器学习笔记](https://github.com/Ryuchen/Machine-Learning-Notes) 和 [Celery 任务调度实验](https://github.com/Ryuchen/DeadPool)。想交流某次实验，欢迎带着输入、版本和观察结果到对应仓库开 Issue。

## English

I’m Chen Hao, a security engineer building local tools for reading, investigation and research. I care about how people check an answer. In CicadaX that means keeping the source passage beside a conversation. In Neptune it means keeping the event timeline behind a report.

[Technical blog](https://ryuchen.github.io/) · [All repositories](https://github.com/Ryuchen?tab=repositories) · [ChatGPT profile](https://chatgpt.com/u/chenhaom1993)

<details>
<summary>我的工程经历与 Codex 使用记录 / Career and Codex snapshot</summary>

<p align="center"><img src="assets/codex-usage.svg" width="360" alt="2026-12-03 的 Codex 用量快照" /></p>

### 职业经历 / Career Highlights

**01｜安全数据工程 / Security Data Engineering**
从日志和网络会话检索起步，做过 ELK 写入压测、流量检索环境搭建和 Kibana 报表，也参与过安全平台的架构评审。
Started in log and network-session analytics. Benchmarked ELK ingestion, set up traffic search and Kibana dashboards, and contributed to security-platform architecture reviews.

**02｜恶意文件分析与产品化 / Malware Analysis & Product Engineering**
从零参与建设安全产品，将基于 Cuckoo 的原型重构为可交付的商业沙箱，负责虚拟机并发、分析调度和交付，并带领研发团队持续迭代。
Helped build a security product from the ground up. Reworked a Cuckoo-based prototype into a commercial sandbox, owned VM concurrency, analysis scheduling, and delivery, and led the engineering team through subsequent iterations.

**03｜威胁情报与网络溯源 / Threat Intelligence & Network Forensics**
负责威胁情报平台的技术架构和交付，推动云端情报与终端数据联动。带队为海量会话元数据和 PCAP 建设多层索引，让安全团队能更快定位事件、追查流量。
Led technical architecture and delivery for a threat intelligence platform that linked cloud intelligence with endpoint data. Led the design of multi-layer indexing for large volumes of session metadata and PCAP data to speed up incident investigations.

**04｜终端检测与安全运营 / Endpoint Detection & Security Operations**
参与 EDR 的检测、分析和处置能力建设，围绕 Windows 与 MITRE ATT&CK 编写凭证窃取、提权、域控和勒索检测。也做过事件驱动的终端管控，把审批、执行状态和异常重试串成可追踪的流程。
Helped build detection, investigation, and response capabilities for EDR. Developed Windows detections mapped to MITRE ATT&CK for credential theft, privilege escalation, threats involving domain controllers, and ransomware. Built traceable, event-driven workflows for approvals, execution status, and retries.

**05｜AI 安全与 AI Coding / AI Security & Agentic Development**
把检测工程里的证据、复核和可追溯性带到大模型安全评估，用多智能体分工设计用例、核对结果。也在开源项目中实践可复用的 Agent 开发规范，把任务边界和最小验收写进仓库。
Bring the discipline of detection engineering to LLM security evaluations: divide case design and review across agents, and retain evidence behind findings. In public projects, I also document task boundaries and acceptance checks so agent-assisted work is easier to review and reproduce.


</details>
