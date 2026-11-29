# Google GMC 误导性陈述（Misrepresentation）与 Meta 广告拒审 18 项自查清单

> 在线互动打分工具：[https://ai.wanhe.info/tools/ad-compliance/](https://ai.wanhe.info/tools/ad-compliance/)  
> 线上深度排错页：[https://ai.wanhe.info/troubleshoot/meta-gmc-account-suspended-fix/](https://ai.wanhe.info/troubleshoot/meta-gmc-account-suspended-fix/)

## 一、独立站主体与真实性核查（GMC 封户头号原因）
1. **页脚与 Contact Us 完整一致**：必须展示真实的公司主体名称、详细联系地址、企业域名邮箱（避免仅留 QQ/Gmail）、营业时间与联系电话；
2. **退换货与运费政策清晰透明**：写明具体处理时效（Handling Time）、物流天数、退货地址与退款到账周期，与 GMC 后台设置一字不差；
3. **价格与货币全链路一致**：商品详情页、购物车、结算页及 Feed 中的价格、税费、运费完全匹配，严禁结账突然冒出隐藏加价。

## 二、促销文案与合规红线（Meta / TikTok 高频拒审点）
1. **严禁全站虚假大折扣**：不要全店常年挂「90% OFF / 仅剩最后 1 件 / 倒计时无限重置」；
2. **杜绝直指个人痛点与外貌焦虑**：不要在英文广告里写 `Are you fat?`、`Hate your wrinkles?`，改用正向场景体验；
3. **杜绝医疗疗效与前后对比图**：美妆/保健/功能类目切勿承诺「7 天见效」「彻底治愈」，先用本仓库 `scripts/ad_weijinci_scanner.py` 跑一遍再上线素材。

## 三、开户与 BM 防关联环境
1. 提交企业户开户资料前，先把上述 6 点与独立站隐私条款、支付方式图标（仅展示你真实开通的支付方式！）逐项核对；
2. 登录 BM 管理企业广告户请固定纯净静态住宅 IP 或企业级软路由，避免共享节点反复切国导致 BM 受限。
