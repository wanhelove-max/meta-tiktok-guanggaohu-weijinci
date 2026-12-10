<div align="center">

# Meta / TikTok / Google 企业广告户极速开户避坑 + 中英广告违禁词检测 CLI

**告别官方自主开户 7–10 天慢审排队 · 投前秒扫 130+ 中英高危拒审词并给出高转化合规柔化改写**  
**附零依赖 Python 违禁词扫描器 (`ad_weijinci`) · 完整单元测试 · GMC 误导性陈述排查手册**

[![最近实测](https://img.shields.io/badge/最近实测-2026--12-059669?style=flat-square)](https://ads.wanhe.info/)
[![Python 3.9+ Stdlib](https://img.shields.io/badge/Python-3.9%2B%20Zero%20Deps-2563EB?style=flat-square)](#四零基础安装与运行验证)
[![CI Tested](https://img.shields.io/badge/Unit%20Tests-unittest%20PASS-059669?style=flat-square)](#四零基础安装与运行验证)
[![Zero Upload](https://img.shields.io/badge/Privacy-100%25%20Local%20Scan-09090B?style=flat-square)](#九开源协议与合规声明)
[![License: MIT](https://img.shields.io/badge/License-MIT-09090B?style=flat-square)](LICENSE)
[![WANHE Ads 专站](https://img.shields.io/badge/极速企业户与合规雷达-ads.wanhe.info-D97706?style=flat-square)](https://ads.wanhe.info/)
[![违禁词在线检测](https://img.shields.io/badge/130%2B规则在线检测-ai.wanhe.info-059669?style=flat-square)](https://ai.wanhe.info/tools/ad-compliance/)

</div>

---

> **专治跨境独立站与投流团队 3 大真痛点（2026-12 最新实测）**
> 1. **官方自主开户动辄排队 7–10 天**：资料一个小细节填错就被打回重排，直接错过爆品起量黄金窗口；
> 2. **刚充钱上广告就撞 Meta 拒审或 Google GMC 误导性陈述（`Misrepresentation`）封户**：甚至牵连烧掉辛苦养好的独立站域名与像素数据；
> 3. **个人自助户限额极低且特殊垂直类目一投即封**：没有高权重企业代理通道与投前预审兜底。
>
> 🛡️ **免费在线 3 合 1 投流合规雷达（130+ 规则 · 零上传）**：**[https://ads.wanhe.info/](https://ads.wanhe.info/)** · **[https://ai.wanhe.info/tools/ad-compliance/](https://ai.wanhe.info/tools/ad-compliance/)**

---

## 目录

1. [在线合规雷达与 ROAS 巡检界面实拍](#一在线合规雷达与-roas-巡检界面实拍)
2. [跨境广告拒审与封户 6 大真实雷区拆解](#二跨境广告拒审与封户-6-大真实雷区拆解)
3. [投前排雷 → 极速开户 → 稳定放量闭环流程图（Mermaid）](#三投前排雷--极速开户--稳定放量闭环流程图)
4. [零基础安装与运行验证（Windows / macOS / Linux）](#四零基础安装与运行验证)
5. [CLI 参数详表、真实扫描输出与仓库目录结构](#五cli-参数详表真实扫描输出与仓库目录结构)
6. [企业广告户 vs 个人户 vs 海外月租代理成本账对比](#六企业广告户-vs-个人户-vs-海外月租代理成本账对比)
7. [高频排错 FAQ（10 题）](#七高频排错-faq10-题)
8. [微信免费 18 项独立站预检、WANHE 全生态与 Star History](#八微信免费-18-项独立站预检wanhe-全生态与-star-history)
9. [开源协议与合规声明](#九开源协议与合规声明)

---

## 一、在线合规雷达与 ROAS 巡检界面实拍

![WANHE 广告合规雷达与 ROAS 巡检实拍](assets/ad-tools-preview.png)

打开 **[https://ads.wanhe.info/](https://ads.wanhe.info/)** 或 **[https://ai.wanhe.info/tools/ad-compliance/](https://ai.wanhe.info/tools/ad-compliance/)**（浏览器纯本地运行，0 上报），即可直接使用：
- **130+ 中英分行业违禁词柔化雷达**：覆盖跨境电商 / 美妆 / 健康 / 3C / 金融，命中的高危词直接给出**高转化合规柔化替代表达**（绝不说教）；
- **盈亏平衡 ROAS 计算器 + CSV 报表巡检**：自动标出扩量组与亏损止损组；
- **18 项 Meta / TikTok / Google GMC 送审前自检打分表**：一键导出 Markdown 预审清单。

---

## 二、跨境广告拒审与封户 6 大真实雷区拆解

| 序号 | 高危触发类型 | 典型反面示例 | 平台直接处罚 | 合规高转化柔化思路 |
| :---: | :--- | :--- | :--- | :--- |
| **01** | **个人特征直指（Personal Attributes）** | `"Are you overweight?"` / `"Do you have acne?"` | Meta 机器秒拒审，累计 3 次限 BM | 改用第三人称体感与场景共鸣，如 `"Designed for comfortable daily fit"` |
| **02** | **医疗功效与绝对化承诺** | `"彻底治愈"` / `"7天瘦10斤"` / `"100% guaranteed"` | Meta / Google / TikTok 严厉封户 | 改为客观材质体验与用户真实反馈，如 `"Supports daily comfort & light routine"` |
| **03** | **虚假稀缺与极限诱导词** | `"全网最低价"` / `"仅剩最后1件"` / `"点击就送"` | 触发虚假促销与低质落地页降权 | 替换为透明档期优惠，如 `"Limited seasonal offer · transparent 30-day returns"` |
| **04** | **GMC 落地页信息不一致** | 退换货地址模糊、联系邮箱用免费 Gmail、结账突然冒出隐藏运费 | Google GMC 秒判 `Misrepresentation` 封店 | 上线前跑完 18 项预检 + 绑定企业域名邮箱 + 明示运费与退货时效 |
| **05** | **多广告户共用脏机房 IP** | 投手在家和公司乱切共享机场登同一个 BM | 触发异常登录跳人脸甚至连坐封户 | 搭配 [isp.wanhe.info](https://isp.wanhe.info/) 独享双 ISP 静态家宽与多 WiFi 硬件软路由 |
| **06** | **个人自助户盲测高门槛类目** | 零权重个人户直接起高预算测试敏感垂直品类 | 首日即永封、余额难退 | 走专业代理商 1 对 1 投前合规评估与高权重企业代理通道 |

---

## 三、投前排雷 → 极速开户 → 稳定放量闭环流程图

```mermaid
flowchart LR
    A["准备广告文案 + 落地页<br/>(素材可由 WANHE Studio 产出)"] --> B["scripts/ad_weijinci_scanner.py<br/>扫描中英违禁词与安全分 (0–100)"]
    B -->|"score < 60 (HIGH_RISK_REJECT)"| C["按输出的高转化柔化建议改写文案<br/>核对 docs/GMC-Misrepresentation-Fix.md"]
    C --> B
    B -->|"PASS (0 命中)"| D["18 项 GMC / Meta 落地页预检<br/>ads.wanhe.info 在线自检"]
    D --> E["极速企业广告户下户<br/>1–2 工作日 · 免催审加急"]
    E --> F["配合独享双 ISP / 硬件软路由稳跑放量<br/>未消耗余额 100% 支持跨户退转"]
```

---

## 四、零基础安装与运行验证

### 前置依赖
- **Python 3.9+**（纯标准库，**无需 `pip install` 任何第三方依赖**）：
  - Windows：[Python 官网安装包](https://www.python.org/downloads/windows/)（勾选 `Add python.exe to PATH`）；
  - macOS：`brew install python`；
  - Linux：`sudo apt update && sudo apt install -y python3`。

### 安装与运行内置单元测试

```bash
git clone https://github.com/wanhelove-max/meta-tiktok-guanggaohu-weijinci.git
cd meta-tiktok-guanggaohu-weijinci

# 1. 运行内置单元测试，验证规则库与评分引擎工作正常
python -m unittest discover -s tests -v

# 2. 对高危文案执行扫描并查看合规改写建议
python scripts/ad_weijinci_scanner.py --text "Are you overweight? 全网最低价，7天瘦10斤，仅剩最后1件！"

# 3. 输出 JSON 格式便于集成进 CI / 飞书机器人 / AI Agent
python scripts/ad_weijinci_scanner.py --text "Designed for daily comfort with organic cotton." --json
```

---

## 五、CLI 参数详表、真实扫描输出与仓库目录结构

### 参数清单（`scripts/ad_weijinci_scanner.py`）

| 参数 | 默认值 | 说明 |
| :--- | :--- | :--- |
| `--text` | 内置中英高危演示文案 | 待检测的广告标题、正文或落地页 Hero 文案 |
| `--json` | `False` | 开启后输出包含 `compliance_score`、`verdict` (`PASS`/`REVIEW_NEEDED`/`HIGH_RISK_REJECT`)、`hits[]`、`rewrite_suggestion` 的标准 JSON |

### 评分规则（源码见 `src/ad_weijinci/core.py`）
- 初始分 `100`：每命中 1 类 `高危拒审` 规则扣 `25` 分，每命中 1 类常规提醒规则扣 `12` 分；
- `0` 命中判定为 `PASS`；分数 `< 60` 判定为 `HIGH_RISK_REJECT`；其余判定为 `REVIEW_NEEDED`。

### 真实仓库结构
```text
meta-tiktok-guanggaohu-weijinci/
├── src/ad_weijinci/core.py                  # 核心规则加载、评分与 Markdown 报告生成引擎
├── scripts/ad_weijinci_scanner.py           # CLI 命令行入口
├── configs/prohibited_words_cn_en.json      # 可扩展中英违禁词与高转化柔化替换词库
├── docs/
│   ├── Agency-vs-Personal-Ad-Account.md     # 企业户 vs 个人户完整成本账深度拆解
│   └── GMC-Misrepresentation-Fix.md         # Google GMC 误导性陈述 18 项排查与申诉手册
├── tests/test_cli.py                        # 自动化单元测试（含 GitHub Actions CI）
├── assets/                                  # 在线工具预览截图与顾问微信码
├── pyproject.toml
├── CHANGELOG.md
└── LICENSE                                  # MIT License
```

---

## 六、企业广告户 vs 个人户 vs 海外月租代理成本账对比

| 对比维度 | **专人极速托管企业户（WANHE Ads）** | 个人自助户 | 官方自主排队 / 海外月租代理 |
| :--- | :--- | :--- | :--- |
| **下户周期** | **免费极速加急通道（常规 1–2 工作日）** | 即开但首投极易秒封 | 官方常排 **7–10 天**；加急常另收高额催审费 |
| **开户与月租成本** | **合规独立站 ¥0 开户费 + 免费预检** | 表面免费，实际封户毁像素 | 海外代理常收 $299–$1,995/月或 4%–6% 抽佣 |
| **余额安全保障** | **未消耗余额 100% 原路退转，不压款** | 封户余额常被冻结难追回 | 英文工单排队，退款周期长 |
| **特殊垂直类目支持** | **支持 1 对 1 私密合规评估与定制通道** | 触发即永封 | 标准化代理直接拒接 |

深入成本拆解见 [`docs/Agency-vs-Personal-Ad-Account.md`](docs/Agency-vs-Personal-Ad-Account.md) 与 [在线对比专页](https://ai.wanhe.info/compare/agency-ad-account-vs-personal-ad-account/)。

---

## 七、高频排错 FAQ（10 题）

1. **可以往 `configs/prohibited_words_cn_en.json` 里自己加细分行业的违禁词吗？** 可以！JSON 结构完全开放，新增规则对象（`id`、`severity`、`category`、`terms`、`rewrite`）后 CLI 会自动加载生效。
2. **CLI 扫描时是否需要联网？** 不需要，100% 读取本地 JSON 词库离线运行，适合企业内网和 CI 门禁。
3. **为什么不直接把违禁词删掉，而是给「柔化改写建议」？** 硬删卖点会让广告失去点击率；用体感对比、场景叙事与透明保障替代极限词，既过审又保转化。
4. **独立站还没开始投 Google Ads，怎么提前避免 GMC 误导性陈述？** 先完整核对 [`docs/GMC-Misrepresentation-Fix.md`](docs/GMC-Misrepresentation-Fix.md)，重点确认 Contact Us、Shipping Policy、Refund Policy、Terms of Service 四页信息完全一致。
5. **新手第一次投 Meta / TikTok，不知道怎么配 Pixel 和测品预算怎么办？** 去 [ads.wanhe.info](https://ads.wanhe.info/) 扫码备注 **`Ads`**，免费领取《2026 提高 ROI/ROAS 转化实战手册 + 新手 0→1 投流图文教程》。
6. **企业户开通后，余额用不完或者换品停投能退吗？** 可以，支持跨户转移或 100% 原路退回未消耗余额。
7. **投放期间老被 Meta 跳人脸验证怎么办？** 通常是投手网络出口飘移或多人共用机房 IP 导致，建议给核心投放工位配固定独享双 ISP 家宽（见 [isp.wanhe.info](https://isp.wanhe.info/)）。
8. **如何批量扫描整份 CSV 广告报表自动分拣止损组与扩量组？** 搭配我们同系列的 [`wanhe-ad-automation-kit`](https://github.com/wanhelove-max/wanhe-ad-automation-kit) 中的 `roas_watchdog.py`。
9. **广告素材（主图套图、带货短视频）产率跟不上测品速度怎么办？** 使用 **[WANHE Studio (`wanhe.info`)](https://wanhe.info)** 及免费工具 **[studio.wanhe.info](https://studio.wanhe.info/)**，1 张白底图批量出全套主图与复刻爆款短视频。
10. **单元测试在 Windows 下怎么跑？** 在仓库根目录执行 `python -m unittest discover -s tests -v`，看到 `Ran 2 tests ... OK` 即全部通过。

---

## 八、微信免费 18 项独立站预检、WANHE 全生态与 Star History

扫码添加 WANHE Ads 投流顾问并备注 **`Ads`**，免费帮你做开户前 18 项独立站预检 + 赠送《ROI 转化与新手 0→1 投流实战手册》：

<p align="left">
  <img src="assets/wechat-qr.png" alt="WANHE AI 广告开户顾问微信二维码" width="180" />
</p>

| WANHE 生态入口 | 域名 / 仓库 | 解决什么问题 |
| :--- | :--- | :--- |
| **WANHE Ads（极速开户专站）** | [ads.wanhe.info](https://ads.wanhe.info/) | Meta / TikTok / Google 1–2 天免催审开户、ROI 模拟器与 130+ 违禁词柔化 |
| **WANHE Studio（视觉素材云）** | [studio.wanhe.info](https://studio.wanhe.info/) · [wanhe.info](https://wanhe.info) | 26+ 电商商拍/短视频工作流 + 5 大免登免费素材工具 |
| **WANHE ISP &amp; WANHE Net** | [isp.wanhe.info](https://isp.wanhe.info/) · [net.wanhe.info](https://net.wanhe.info/) | 独享双 ISP 防关联家宽、预调多 WiFi 软路由与免费 7 路由 IP 体检站 |
| **WANHE Growth &amp; Sub &amp; Hub** | [growth.wanhe.info](https://growth.wanhe.info/) · [sub.wanhe.info](https://sub.wanhe.info/) · [ai.wanhe.info](https://ai.wanhe.info/) | 50+ 社媒矩阵增长中台、Claude/GPT/Gemini/Grok 订阅与全生态商城 |

### 同系列中文实战开源指南
- 🤖 [ChatGPT Plus / Pro &amp; Codex 国内开通与成本测算 CLI](https://github.com/wanhelove-max/chatgpt-plus-pro-daichong-2026)
- 🛡️ [Claude Pro / Max 国内稳用、美服云端、防封号与环境体检 CLI](https://github.com/wanhelove-max/claude-pro-max-daichong-2026)
- 🔒 [WANHE-ClaudeGuard v2.1（Win/Mac/Linux 三端防封守护桌面端）](https://github.com/wanhelove-max/wanhe-claude-guard)
- 📡 [TikTok 0 播放 / WhatsApp 外贸号防封 / 软路由物理隔离规划 CLI](https://github.com/wanhelove-max/tiktok-claude-fangfeng-ruanluyou)

### Star History

[![Star History Chart](https://api.star-history.com/svg?repos=wanhelove-max/meta-tiktok-guanggaohu-weijinci&type=Date)](https://star-history.com/#wanhelove-max/meta-tiktok-guanggaohu-weijinci&Date)

---

## 九、开源协议与合规声明

- 基于 **[MIT License](LICENSE)** 开源 © 2026 [WANHE AI](https://ai.wanhe.info/)。
- 本工具旨在辅助商家自查广告文案与独立站政策一致性，请始终遵守目标投放国家/地区的法律法规与广告平台最新政策。
