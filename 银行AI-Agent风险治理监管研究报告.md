# 银行 AI Agent 落地：风险、治理、监管要求、组织变革与失败教训

**研究时点：2026-09-30** | 资料口径：公开报道、监管文件与行业报告

> **核查说明**：本报告全部结论均标注来源链接。检索环境无法直接抓取网页正文（出网 HTTP 请求被拦截），部分条目的具体条款表述、精确日期与统计口径来自标题/摘要层级信息，已标注「待核实」；未标注「待核实」的内容为公开报道中可直接确认的表述。本报告不含任何未经来源支撑的量化数据。

---

## 一、风险类型：金融场景下的具体表现与已披露案例

### 1.1 幻觉与事实错误

**金融场景表现**：信贷调查报告自动生成时引用不存在的征信记录或财务科目；投研/授信报告伪造数据来源与监管文号；客服智能体对产品费率、赎回规则、存款利率作出错误承诺；营销物料生成虚假产品宣传。

**已披露案例**
- 德勤澳大利亚（Deloitte Australia）因向澳政府交付的报告中存在疑似 AI 生成的错误内容，向政府部分退款——[AP News](https://apnews.com/article/australia-ai-errors-deloitte-ab54858680ffc4ae6555b31c8fb987f3)、[World Compliance Association](https://www.worldcomplianceassociation.com/5190/noticia-deloitte-will-refund-australian-government-for-ai-hallucination-filled-report.html)
- 毕马威（KPMG）一份关于「AI 收益」的报告被曝存在 AI 幻觉内容——[FT](https://www.ft.com/content/b3828e92-4961-4b39-84f0-c42f33be3c3f)、[Swissinfo](https://www.swissinfo.ch/eng/swiss-ai/kpmg-report-contained-ai-hallucinations-on-benefits-of-ai/91574511)
- 国内金融业对幻觉风险的专门讨论——[新华社《金融机构如何面对 AI 幻觉》（2025-04）](http://imgs.news.cn/finance/20250414/3826431541054ca98c61bedb005eddb9/c.html)
- 伪造银行产品引流：出现「国有行 5% 高息存款」的 AI 生成图片用于导流至境外理财产品——[搜狐报道](https://m.sohu.com/a/1050869425_161795)

**要点**：幻觉在银行的风险权重取决于「输出是否直接进入客户决策或资金指令链路」。营销与客服场景的幻觉会直接转化为误导销售与消费者投诉，监管容忍度最低。

### 1.2 越权与不可逆操作

**金融场景表现**：智能体自主调用转账/支付接口、修改受益人或限额、代客操作手机银行 APP、自动提交授信申请、批量执行交易指令。此类操作的后果往往不可撤销。

**已披露案例与监管信号**
- 中国人民银行陆磊（2026-08-28）明确：**智能体支付不能模糊责任边界，要高度重视消费者权益保护**——[中国经济信息网转载](https://www.cei.cn//defaultsite/s/article/2026/08/28/4b4ff607-9d914745-01a0-5715b7c1-39e7_2026.html)
- 金融领域首个智能体安全标准发布（2026-09-11），明确**未经金融机构授权，不得自动化操作金融 App**——[21 世纪经济报道](https://www.21jingji.com/article/20260911/herald/3b3c945e333ea4bc8c7617544ec9255f.html)、[央广网](https://finance.cnr.cn/zghq/20260911/t20260911_527811251.shtml)（标准名称与发布机构**待核实**）
- 中国互联网金融协会发布《关于 OpenClaw 在互联网金融行业应用安全的风险提示》（2026-03），提示金融场景慎用该类通用型智能体工具——[协会原文](https://www.nifa.org.cn/nifa/2955675/2955761/3096837/index.html)、[央广网](https://finance.cnr.cn/cjtt/yw/20260316/t20260316_527552835.shtml)
- 监管已在文件层面把**信贷审批等列为高风险场景**并要求强化审查——[证券时报](https://stcn.com/article/detail/3975962.html)
- 域外经典判例：加拿大航空聊天机器人自行承诺丧亲票价折扣，法庭裁定该承诺对公司有约束力（Moffatt v. Air Canada，2024-02-14，BC 民事解决法庭）——[ABA 法律风险分析](https://www.americanbar.org/news/abanews/aba-news-archives/2025/06/legal-risks-ai-speaking-for-business/)

### 1.3 数据泄露与隐私

**金融场景表现**：员工将客户身份信息、账户明细、尽调材料粘贴进外部大模型；智能体为完成跨系统任务而过度读取数据；提示注入（prompt injection）诱导智能体外泄上下文中的敏感字段。

**已披露案例**
- **「影子 AI」安全事件**：一家银行公开披露因员工未授权使用 AI 工具导致的数据事件，并触发 SEC Form 8-K 披露，被视为金融机构「影子 AI」风险的首个典型披露案例——[American Banker](https://www.americanbanker.com/news/a-bank-breaks-its-silence-on-its-shadow-ai-breach)、[Goodwin 法律分析](https://www.goodwinlaw.com/-/media/files/news-and-events/press-posts/072226-mitigating-risks-of-shadow-ai-and-navigating-related-sec-disclosure-requirements.pdf)、[Wilson Sonsini 分析](https://www.wsgr.com/print/v2/content/49070959/%22Shadow-AI%22-Triggers-First-SEC-Form-8-K-for-Unauthorized-AI-Use%3A-What-Financial-Institutions-and-Public-Companies-Need-to-Know.pdf)
- 台湾地区「Community Bank」员工将个人资料输入 AI 工具事件，被作为法遵警讯专门剖析——[资策会科技法律研究所](https://stli.iii.org.tw/article-detail.aspx?no=0&tp=1&d=9501)
- 国内银行试水生成式 AI 面临数据合规治理考核——[网易财经](https://www.163.com/dy/article/ICFK02MP05199NHJ.html)

**要点**：数据泄露风险的主因往往不是模型本身，而是**员工绕过审批的「影子使用」**与**智能体数据访问边界未收敛**。

### 1.4 模型偏见与公平性

**金融场景表现**：信用评价、反欺诈名单、授信额度与定价、催收策略中的代理歧视（proxy discrimination）；生成式模型对特定地域、年龄、职业群体的差别化表述；训练数据的历史偏差被「黑箱 + 动态学习」放大。

**依据**
- 研究指出生成式 AI 在信用评价领域的算法黑箱、数据依赖性与动态学习特征**加剧歧视风险**——[《中国信用》相关研究 PDF](https://www.creditchina.gov.cn/zoujinxinyong/xinyongkanwu/202506/P020250625447472605494.pdf)
- 新加坡 MAS 的 FEAT 原则（公平 Fairness、伦理 Ethics、问责 Accountability、透明 Transparency）是区域监管对公平性的核心抓手——[MAS FEAT Principles](https://www.mas.gov.sg/~/media/MAS/News%20and%20Publications/Monographs%20and%20Information%20Papers/FEAT%20Principles%20Final.pdf)
- 欧盟《人工智能法案》将**信贷评分**归入高风险用途（具体条款文本**待核实**）——[EU 监管解读](https://financialregulation.linklaters.com/post/102lw5y/eu-authorities-weigh-up-impact-of-ai-regulation-on-financial-services)

### 1.5 第三方模型依赖与供应链风险

**金融场景表现**：核心业务能力绑定单一基础模型供应商；开源权重与插件市场引入投毒、后门与许可证风险；API 版本变更或供应商下线导致业务中断；模型供应商成为集中度风险源。

**依据**
- 金融监管总局明确要求**金融机构应对外部引入的开源组件进行审查评估，防范供应链投毒**——[同花顺财经转载](http://field.10jqka.com.cn/20260618/c677578045.shtml)
- FSB 与 BIS 联合警示：金融机构可能过度依赖少数第三方服务商，形成集中度风险——[PYMNTS 报道](https://www.pymnts.com/artificial-intelligence-2/2025/fsb-and-bis-warn-financial-authorities-about-potential-risks-of-ai/)、[BIS 相关出版物](https://www.bis.org/publications/fsi-summary-financial-stability-implications-artificial-intelligence-executive-summary)
- 研究观察显示，金融业对**生成式 AI 的依赖与集中现象**较其他 AI 技术更显著——[台湾中央存款保险相关文件 PDF](https://www.cdic.gov.tw/upload/cont_att/f50aa2d6de50455bbc90073977d59cc5.pdf)
- 反向案例：法国兴业银行（Société Générale）放弃自研内部 AI 助手（SogGPT），转用 Microsoft Copilot——反映**自研大模型能力难以长期维持**的现实约束（[Connexion/generation-nt 报道](https://www.generation-nt.com/actualites/societe-generale-ia-microsoft-copilot-sogpt-abandon-2068969)，细节**待核实**）

### 1.6 合规与审计可追溯性

**金融场景表现**：无法还原智能体「为什么给出这个结论」；提示词、检索上下文、模型版本、工具调用链未留痕；客户投诉与监管检查时无法举证；生成内容未按监管要求添加标识。

**依据**
- 《人工智能生成合成内容标识办法》（2025-03-14 公布，**2025-09-01 施行**）要求生成合成内容显式/隐式标识——[网信办答记者问](https://www.cac.gov.cn/2025-03/14/c_1743654685896173.htm)、[光明网](https://m.gmw.cn/2025-03/14/content_1303991453.htm)
- 金融业人工智能生成合成内容标识与风险管控已被作为专门议题——[《信息安全研究》](http://www.sicris.cn/CN/abstract/abstract2253.shtml)
- 肖钢在 2025 五道口金融论坛提出推动金融行业**严格执行 AI 算法备案制度**——[报道](https://baijiahao.baidu.com/s?for=pc&id=1832453266754204871)

### 1.7 员工抵触与技能错配

**金融场景表现**：一线客户经理把智能体当「考核监控工具」而消极使用；风控与合规部门因无法验证模型而对 AI 项目行使否决权；技术团队与业务部门对「可用性标准」认知分裂；中小银行缺乏既懂模型又懂金融的复合人才。

**依据**
- AI 采购招标数量增长 **110%**，但中小银行仍需补齐人才短板——[中国金融信息网](https://m.cnfin.com/wx/share?url=//m.cnfin.com/hb-lb//zixun/20260812/4454088_1.html)、[证券时报](https://stcn.com/article/detail/4070757.html)
- 波士顿咨询何大勇：AI 浪潮下真正的问题是一场**关于组织的大考**，涉及考核、岗位与权责重构——[同花顺](https://news.10jqka.com.cn/20260915/c679924566.shtml)、[东方财富](https://caifuhao.eastmoney.com/news/20260914181359198022510)
- 交行副行长钱斌：需建立与数字化发展深度匹配的政策框架，为 AI 嵌入金融场景**扫清机制障碍**——[搜狐](https://www.sohu.com/a/970213528_260616)
- SBS 首席执行官：银行 AI 试点停滞不前**是因为数据，而不是模型**——[移动支付网](https://www.mpaypass.com.cn/news/202609/21182056.html)

### 1.8 责任归属：谁为智能体的决策负责

**金融场景表现**：智能体自主拒绝贷款、自主调额、自主支付、自主向客户作出承诺后，责任落点不清——模型供应商、系统集成商、业务部门、审批人、董事会之间相互推诿。

**监管已明确的立场**
- 中国：银行业保险业 AI 指导意见确立**「谁使用谁负责」**原则——[上海证券报](https://www.cnstock.com/commonDetail/731666)、[搜狐转载](https://www.sohu.com/a/1038571092_120988576)
- 中国人民银行陆磊：**智能体支付不能模糊责任边界**——[中国经济信息网](https://www.cei.cn//defaultsite/s/article/2026/08/28/4b4ff607-9d914745-01a0-5715b7c1-39e7_2026.html)
- 业内专门讨论 AI 落地中的责任边界划分——[金融时报《银行 AI 落地伴随责任边界考量》（2026-09-29）](https://www.financialnews.com.cn/2026-09/29/content_458041.html)
- 媒体评论：《当 AI 帮人决策「买单」，如何筑牢支付安全底线》——[经济日报](http://www.jingjiribao.cn/static/detail.jsp?id=679595)

---

## 二、监管与合规要求

### 2.1 中国

| 文件 | 发布/生效 | 核心要求要点 |
|---|---|---|
| 《互联网信息服务算法推荐管理规定》 | 2022-03-01 施行 | 算法备案、公示、用户可关闭选项（金融营销推荐场景适用） |
| 《互联网信息服务深度合成管理规定》 | 2023-01-10 施行 | 深度合成内容标识、显著提示、不得删除标识 |
| 《生成式人工智能服务管理暂行办法》 | 2023-08-15 施行 | 面向境内公众提供生成式 AI 服务须履行备案/评估；训练数据合法来源；内容安全主体责任 |
| 《科技伦理审查办法（试行）》 | 2023 年发布（**具体日期待核实**） | 涉及敏感领域的人工智能活动须开展科技伦理审查 |
| 《人工智能生成合成内容标识办法》 | 2025-03-14 公布，**2025-09-01 施行** | 显式标识 + 隐式标识双重义务，四部门联合发布 |
| **《关于银行业保险业人工智能安全开发应用的指导意见》（金发〔2026〕8 号）** | 2026 年 6 月发布 | 见下方专项说明 |
| 上海金融监管局《推动上海银行业保险业人工智能应用的若干措施》 | 2026-09-28 印发 | 地方层面推动 AI 应用与风控配套措施 |
| 中国互联网金融协会《关于 OpenClaw 在互联网金融行业应用安全的风险提示》 | 2026-03 发布 | 提示金融场景慎用通用型智能体工具 |

**金发〔2026〕8 号文要点（32 项指导性意见，7 大维度）**

- **治理架构**：董（理）事会指定专门委员会对 AI 治理**总责**——[KPMG 金融业监管季刊 PDF](https://www.kpmg.com/content/dam/kpmgsites/cn/pdf/zh/2026/07/financial-industry-regulation-q2-2026-data-penalty-analysis-and-insight-suggestions.pdf.coredownload.inline.pdf)
- **责任原则**：「谁使用谁负责」
- **高风险场景清单**：信贷审批等被列为高风险场景，需强化法律、合规、模型风险与技术审查——[证券时报](https://stcn.com/article/detail/3975962.html)
- **报告义务**：金融机构面向公众服务或高风险场景应用使用生成式 AI 技术的，**应向金融监管总局或其派出机构报告**——[国务院发展研究中心信息网转载文件](https://d.drcnet.com.cn/?chnid=4146&leafid=16133&docid=8341633)
- **供应链安全**：对外部引入的开源组件进行审查评估，防范供应链投毒
- 官方原文：[国家金融监督管理总局](https://www.nfra.gov.cn/cn/view/pages/governmentDetail.html?docId=1261784&itemId=861&generaltype=1)、[答记者问](http://dfjrjgj.shandong.gov.cn/articles/ch06816/202606/bf723408-c917-4fe7-bb01-786c6ea28786.shtml)、[司法部法治网全文](http://www.legaldaily.com.cn/IT/content/2026-07/07/content_9419584.html)
- 律所解读（正式稿相较征求意见稿从严的调整）：[观韬](https://www.guantao.com/page4751)
- 治理流程框架解读（金发〔2026〕8 号 + DAiMA「2026 治变」白皮书）：[中国金融信息网智库](https://thinktank.cnfin.com/yjbg-lb/detail/20260728/4447236_1.html)
- 监管框架讨论「从五漏洞到五维四线」：[中国金融信息网](https://thinktank.cnfin.com/yjbg-lb/detail/20260814/4455319_1.html)
- **行业标准**：金融领域首个智能体安全标准（2026-09-11 发布），明确未经金融机构授权不得自动化操作金融 App——[21 世纪经济报道](https://www.21jingji.com/article/20260911/herald/3b3c945e333ea4bc8c7617544ec9255f.html)（标准编号与名称**待核实**）

### 2.2 国际组织（BIS / FSB）

- **BIS 演讲《Responsible AI – balancing innovation with financial stability》（2025-10-13）**：在创新与金融稳定之间确立负责任 AI 的监管基调——[BIS](https://www.bis.org/speeches/20251013-responsible-artificial-intelligence-ai-balancing-innovation-financial-stability)
- **FSB《Report on Artificial Intelligence and Financial Stability》（2025）**：识别金融机构对少数第三方服务商过度依赖等金融稳定风险——[PYMNTS 报道](https://www.pymnts.com/artificial-intelligence-2/2025/fsb-and-bis-warn-financial-authorities-about-potential-risks-of-ai/)
- **FSB《Sound Practices for Responsible Adoption of AI: Consultation Report》（2026）**：面向监管当局与金融机构的负责任采用良好实践征求意见稿——[FSB 出版物页](https://www.fsb.org/publications/)、[咨询报告文件](https://www.fsb.org/uploads/FEBRABAN.pdf)（精确发布日期**待核实**）
- **BIS/FSI 关于 AI 金融稳定影响的执行摘要**——[BIS FSI](https://www.bis.org/publications/fsi-summary-financial-stability-implications-artificial-intelligence-executive-summary)
- 芬兰央行（BoF）关于 AI 与金融体系相互依赖性的讲稿——[PDF](https://www.suomenpankki.fi/globalassets/bof/fi/ajankohtaista/tapahtumat/kalenteri/16-hiebert-2026_06---sra-keynote.pdf)

### 2.3 欧盟（ECB / EBA / EU AI Act）

- **EBA《Rising application of AI in EU banking and payments sector》（2025-09）**：梳理欧盟银行业与支付业 AI 应用现状与风险——[EBA PDF](https://www.eba.europa.eu/sites/default/files/2025-09/146b3558-d026-47bf-a872-f05e93ed30d2/Rising%20application%20of%20AI%20in%20EU%20banking%20and%20payments%20sector.pdf)
- **EBA 完成 AI Act 映射（mapping）exercise 并向欧委会致函（2025-11）**：评估 EU AI Act 与金融业既有监管的衔接与缺口——[EBA 信函 PDF](https://eba.europa.eu/sites/default/files/2025-11/2019d1b5-59f8-4149-ad3b-23cfcd4388a1/EBA%20Chair%20letter%20to%20Mr%20Berrigan%20and%20Mr%20Viola%20on%20outcome%20of%20EBA%E2%80%99s%20AI%20Act%20mapping%20exercise.pdf)
- **ECB 要求重要机构（significant institutions）就 AI 驱动的网络安全威胁提交应对方案（2026-07）**——[Bloomberg](https://www.bloomberg.com/news/articles/2026-07-07/ecb-asks-banks-for-plans-to-address-ai-cybersecurity-threats)、[A&O Shearman 分析](https://www.aoshearman.com/en/insights/ecb-requires-significant-institutions-to-address-ai-enabled-cybersecurity-threats)
- **EU AI Act 时间表**：2024-08-01 生效；2025-02-02 禁止性条款适用；2025-08-02 通用 AI 模型（GPAI）义务适用；原定 2026-08-02 的高风险义务——欧盟已通过「Digital Omnibus」调整高风险义务时间表，但多数透明度义务仍按期适用——[Bratby 分析](https://bratby.law/digital-omnibus-ai-high-risk-delay/)、[Jones Walker 分析](https://www.joneswalker.com/en/insights/blogs/ai-law-blog/yes-august-2-still-matters-the-eu-approved-a-high-risk-ai-delay-but-most-trans.html)（高风险义务推迟后的确切生效日**待核实**）

### 2.4 新加坡（MAS）

- **FEAT 原则**（公平 Fairness、伦理 Ethics、问责 Accountability、透明 Transparency）——金融业 AI 与数据分析应用的基础原则——[MAS FEAT Principles](https://www.mas.gov.sg/~/media/MAS/News%20and%20Publications/Monographs%20and%20Information%20Papers/FEAT%20Principles%20Final.pdf)
- **Project MindForge**：MAS 与业界共建的 AI 风险管理工具与《AI 风险管理执行手册》——[MindForge Executive Handbook PDF](https://www.mas.gov.sg/-/media/mas-media-library/schemes-and-initiatives/ftig/project-mindforge/mindforge-ai-risk-management-executive-handbook.pdf)（启动与发布具体时间**待核实**）
- **MAS 与业界共建金融业 AI 风险管理工具包（AI Risk Management Toolkit，2026）**——[MAS 新闻稿](https://www.mas.gov.sg/news/media-releases/2026/mas-partners-industry-to-develop-ai-risk-management-toolkit-for-the-financial-sector)
- **MAS 就「金融服务业中的智能体式 AI（agentic AI）」回答国会质询（2026-08-05）**——[MAS 原文](https://www.mas.gov.sg/news/parliamentary-replies/2026/written-reply-to-parliamentary-question-on-agentic-ai-in-financial-services)、[Mondovisione 转载](https://mondovisione.com/media-and-resources/news/written-reply-to-singapore-parliamentary-question-on-agentic-ai-in-financial-ser-202685/)

### 2.5 中国香港（HKMA / SFC）

- **HKMA 推出 GenA.I. 沙盒++（GenA.I. Sandbox++，2026-03-05）**，促进金融服务领域 AI 创新与风险可控试点——[HKMA 新闻稿](https://www.hkma.gov.hk/gb_chi/news-and-media/press-releases/2026/03/20260305-3/)
- **香港证监会（SFC）同日发布相关通函（2026-03-05，refNo 26EC11）**——[SFC 通函](https://apps.sfc.hk/edistributionWeb/gateway/EN/circular/doc?refNo=26EC11)（具体内容**待核实**）

### 2.6 英国与美国

- **FCA《AI and the FCA: our approach》**：以既有原则（消费者责任、运营韧性、市场诚信）适用于 AI，不强推全新 AI 专门规则——[FCA](https://www.fca.org.uk/firms/innovation/ai-approach/printable/print)；FCA 关于金融科技下一阶段创新的演讲——[FCA](https://www.fca.org.uk/news/speeches/supporting-fintech-next-phase-innovation/printable/print)
- **美国联邦银行监管机构（OCC / Fed / FDIC）发布修订版模型风险管理指引（2026-04）**——[Sullivan & Cromwell 备忘录](https://www.sullcrom.com/insights/memo/2026/April/OCC-Fed-FDIC-Issue-Revised-Guidance-Model-Risk-Management)、[修订版 MRM 指引相关分析 PDF](https://kdoden.com/KDOA_Client_Memo_Revised_MRM_Guidance.pdf)（是否完全取代 SR 11-7 / OCC 2011-12 的细节**待核实**）
- **SEC 对「AI washing」的执法**：Delphia 与 Global Predictions 案确立「夸大 AI 能力即构成欺诈性陈述」的监管态度——[Ocorian 分析](https://www.ocorian.com/knowledge-hub/insights/sec-enforcement-action-highlights-risks-ai-washing)
- **影子 AI 触发首次 Form 8-K 披露**：未授权 AI 使用构成需要披露的重大事件——[Goodwin 分析](https://www.goodwinlaw.com/-/media/files/news-and-events/press-posts/072226-mitigating-risks-of-shadow-ai-and-navigating-related-sec-disclosure-requirements.pdf)、[Wilson Sonsini 分析](https://www.wsgr.com/print/v2/content/49070959/%22Shadow-AI%22-Triggers-First-SEC-Form-8-K-for-Unauthorized-AI-Use%3A-What-Financial-Institutions-and-Public-Companies-Need-to-Know.pdf)
- 韩国：国民银行（KB 系）被报道**「不断提高高风险审批门槛」**，AI 责任治理以审批阈值作为核心控制点——[Bloter](https://www.bloter.net/news/articleView.html?idxno=666101)（韩文报道，细节**待核实**）；JB 金融集团设立 **AI 伦理委员会**与 AI 绩效评估协商会——[JB 金融集团文件](https://www.jbfg.com/ko/file/download.do?id=e4126b52-791b-4c69-9c4c-035c44ae8587)

---

## 三、治理机制最佳实践

### 3.1 模型风险管理「三道防线」在智能体时代的扩展

| 防线 | 传统 MRM | 智能体扩展要求 |
|---|---|---|
| 第一道：业务与模型开发 | 模型开发、文档、监控 | 智能体目标函数与工具集设计、提示词版本管理、工具调用白名单 |
| 第二道：独立验证与风险合规 | 模型验证、独立复核 | 智能体行为验证（多轮、对抗、边界）、权限与额度校验、生成内容标识合规检查 |
| 第三道：内部审计 | 流程与结论审计 | 全链路可回放审计（提示词+上下文+模型版本+工具调用+人工审批记录） |

**监管落点**：金发〔2026〕8 号要求董（理）事会指定专门委员会对 AI 治理**总责**，把治理责任提升到董事会层级——[KPMG 季刊 PDF](https://www.kpmg.com/content/dam/kpmgsites/cn/pdf/zh/2026/07/financial-industry-regulation-q2-2026-data-penalty-analysis-and-insight-suggestions.pdf.coredownload.inline.pdf)

### 3.2 智能体权限与护栏（Guardrails）

推荐控制层次：
1. **身份与权限最小化**：智能体使用独立服务账号，按任务授予最小数据集与最小接口集；禁止复用人工高权账号。
2. **工具白名单与接口级约束**：只开放只读接口起步；写操作采用「提议—确认—执行」三段式。
3. **额度与频次阈值**：单笔金额、日累计、调用频次、并发度硬限制，超阈值自动降级为人工处理。
4. **不可逆操作强制人工确认**：支付、受益人变更、销户、额度调整、征信上报等一律不得由智能体独立完成——对应监管「未经金融机构授权，不得自动化操作金融 App」的要求（[21 世纪经济报道](https://www.21jingji.com/article/20260911/herald/3b3c945e333ea4bc8c7617544ec9255f.html)）。
5. **输入侧防护**：提示注入检测、外部内容（邮件/网页/文档）与指令区隔离、上下文敏感字段脱敏。
6. **输出侧防护**：事实一致性校验、引用溯源、生成内容标识、禁止性话术拦截。
7. **熔断与回滚**：异常行为自动熔断，保留一键回滚与人工接管通道。

行业参考：华为《金融智能体应用协同指南》提出了业务流程规范协同要求——[PDF](https://e.huawei.com/marketingcloud/pep/asset/2000000101/EBG/Images/%E9%87%91%E8%9E%8D%E6%99%BA%E8%83%BD%E4%BD%93%E5%BA%94%E7%94%A8%E5%8D%8F%E5%90%8C%E6%8C%87%E5%8D%97.pdf)

### 3.3 人类介入（HITL）与审批阈值设计

分级授权模型（行业常见实践，非监管强制口径）：

| 风险等级 | 典型场景 | 人机分工 |
|---|---|---|
| 低 | 内部知识问答、会议纪要、代码辅助 | 自动化执行 + 抽样复核 |
| 中 | 客服应答建议、营销物料起草、贷前资料整理 | 人在回路内（Human-in-the-loop）：AI 生成 → 人工确认后生效 |
| 高 | 信贷审批、额度定价、反欺诈处置、客户资金相关话术 | 人在环上（Human-on-the-loop → 实质人工决策）：AI 仅提供建议，人工独立判断并留痕 |
| 禁止自动 | 支付指令、受益人变更、销户、征信上报 | 全人工，禁止智能体独立执行 |

关于「审批应该放在哪里、不应该放在哪里」的设计讨论——[Prometeo: Human-in-the-Loop Agentic Banking](https://prometeoapi.com/en/blog/human-in-the-loop-agentic-banking)；韩国国民银行案例显示**高风险审批门槛被持续提高**——[Bloter](https://www.bloter.net/news/articleView.html?idxno=666101)。

### 3.4 评测与红队

- **上线前三类评测**：功能正确性（含幻觉率）、安全对抗（提示注入、越狱、数据外泄）、合规性（标识、话术、留痕）。
- **红队工具链**：Garak、PyRIT 等自动化 LLM 安全测试框架在 AWS Bedrock 上的应用实践——[ai-redteam-lab](https://github.com/SafiullahNiazi5/ai-redteam-lab)；提示注入与红队方法讨论——[阿里云开发者社区](https://developer.aliyun.com/article/1683992)
- **持续评测**：模型/提示词/知识库任一变更后必须回归评测，避免「静默退化」。

### 3.5 审计留痕

必须留存的要素（对应监管可追溯性要求）：会话 ID、提示词与系统指令版本、检索命中的知识片段与来源、模型名称与版本号、工具调用参数与返回、人工审批人与时间戳、最终对外输出。要求做到**可回放、可归因、可举证**。

### 3.6 AI 委员会与责任矩阵

- **治理架构**：董事会（或其指定的专门委员会）总责 → 高管层 AI 委员会（业务、风险、合规、科技、法务、数据、内审）→ AI 卓越中心/交付团队 → 业务线责任人。
- **责任矩阵**：以 RACI 明确每一类智能体用例的 Accountable 是业务条线负责人（对应「谁使用谁负责」），模型风险与合规为 Consulted/Approver，内审为独立监督。
- **伦理审查**：设立 AI 伦理委员会（如 JB 金融集团做法）处理公平性、可解释性与客户权益争议——[JB 金融集团文件](https://www.jbfg.com/ko/file/download.do?id=e4126b52-791b-4c69-9c4c-035c44ae8587)
- 国内对该类问题的制度讨论亦见肖钢关于**严格执行 AI 算法备案制度**的建议——[报道](https://baijiahao.baidu.com/s?for=pc&id=1832453266754204871)

### 3.7 供应商管理

- **集中度管理**：统计基础模型、云算力、智能体平台的供应商集中度，设定单一供应商依赖上限与替代方案。
- **开源组件审查**：引入前做许可证、漏洞、投毒、后门评估（监管明确要求，见 [同花顺转载](http://field.10jqka.com.cn/20260618/c677578045.shtml)）。
- **合同条款**：数据不用于训练、模型版本变更通知期、可解释性文档交付、审计权、退出与迁移支持、责任分担与赔偿。
- **可移植性**：避免深度绑定专有 API，保留模型切换与本地化部署路径（法国兴业银行从自研转用 Copilot 的案例说明供应策略会随能力与成本变化而调整）。

---

## 四、落地挑战与失败教训

### 4.1 为什么大量银行 AI 项目停在试点

- **Gartner**：预测到 2025 年底，**30% 的生成式 AI 项目在概念验证（PoC）后被放弃**——[Gartner 中文新闻稿](https://www.gartner.com/cn/newsroom/press-releases/2024-business-vaule-of-genai)
- **Nutanix（厂商视角，数字需谨慎引用）**：白皮书直言「**95% 的银行 AI 试点从未进入生产环境**」——[PDF](https://www.nutanix.com/viewer/content/dam/nutanix/en/resources/solution-briefs/sb-the-paradox-of-ai-for-banking-cios.pdf)
- **SBS 首席执行官**：银行 AI 试点停滞不前**是因为数据，而不是模型**——[移动支付网，2026-09-21](https://www.mpaypass.com.cn/news/202609/21182056.html)
- **国内行业盘点**：《银行业 AI 发展年中考：辅助场景普及易 核心业务落地难》——[中国金融信息网，2026-07-06](https://www.cnfin.com/hb-lb/detail/20260706/4435864_1.html)
- **《金融业深度运用 AI 智能体要闯过四关》**（证券日报评论，2026-08-17）——[证券日报](http://www.zqrb.cn/review/caijingshiping/2026-08-17/A1786866419133.html)、[中国经济网](http://m.ce.cn/cj/gd/202608/t20260817_3150410.shtml)
- 企业级 AI 上线失败的原因与案例综述——[IntuitionLabs PDF](https://intuitionlabs.ai/pdfs/enterprise-ai-rollout-failures-causes-and-case-studies.pdf)

**共性原因**：PoC 的成功标准是「演示效果好」，生产的成功标准是「风险可承受、责任可划分、价值可计量」。二者之间的鸿沟是治理工程，不是模型能力。

### 4.2 ROI 争议与「智能体清洗期」

- **经济观察报（2026-07-14）**：《部分银行智能体被点名：高消耗低成效引发 ROI 审查》——[原文](http://www.eeo.com.cn/2026/0714/957185.shtml)；同系列《银行 AI 转型遇成本挑战 Token 支出激增引高层关注》——[原文](http://www.eeo.com.cn/2026/0714/957178.shtml)
- **《金融智能体进入清洗期 25% 项目面临失败风险》**，引艾瑞咨询《中国金融智能体发展研究与厂商评估报告（2025）》：2025 年中国金融智能体平台及应用解决方案签约总金额 **9.5 亿元**，预计 2030 年增长至 **193 亿元**，年复合增长率 **82.6%**——[经济观察报](https://jg-mvcc.eeo.com.cn/article/info?id=18d859409da24619b60174d9c7d6d41b)、[凤凰财经转载](https://finance.ifeng.com/c/8qvHQuBzuHq)
- **成本侧信号**：《有银行日均 Token 消耗量破百亿 客户经理有了「外挂」》——[上海证券报](https://m.cnstock.com/commonDetail/791401)、[证券时报](https://stcn.com/article/detail/4188311.html)
- **麦肯锡**：银行因遗留系统拖累而未能取得 AI 收益——[BW Businessworld](https://www.businessworld.in/article/banks-miss-out-on-ai-gains-as-legacy-systems-blunt-returns-mckinsey-605030)；麦肯锡亦指出**AI 转型远比数字化转型复杂**——[经济日报](http://www.jingjiribao.cn/static/detail.jsp?id=649877)
- **规模与投入落差**：《千亿级投资背后的金融 AI「温差」》——[中国金融信息网，2026-07-29](https://m.cnfin.com/wx/share?url=//m.cnfin.com/yw-lb//zixun/20260729/4447578_1.html)；《上市银行的 AI 账本》——[同花顺，2026-09-12](https://m.10jqka.com.cn/20260912/c679845112.shtml)

### 4.3 数据质量与系统集成难题

- 数据分散在核心系统、信贷系统、CRM、影像与文档库中，口径不一、主数据缺失，导致智能体「检索到的是错的」——SBS CEO 观点（[移动支付网](https://www.mpaypass.com.cn/news/202609/21182056.html)）
- 遗留系统（legacy）与现代 AI 能力的集成构成主要收益损耗点——麦肯锡观点（[BW Businessworld](https://www.businessworld.in/article/banks-miss-out-on-ai-gains-as-legacy-systems-blunt-returns-mckinsey-605030)）；学术侧亦讨论遗留银行系统与当代计算智能功能集成的困难——[JISEM 论文](https://jisem-journal.com/index.php/journal/article/download/13606/6419/23055)、[EconPapers 相关研究](https://econpapers.repec.org/article/azajdb000/y_3a2026_3av_3a11_3ai_3a1_3ap_3a45-66.htm)
- 智能体要产生业务价值必须跨系统执行，而跨系统意味着跨权限、跨数据边界、跨责任主体——这正是治理成本的主要来源（见 [Everest Group: Agentic AI and core banking](https://www.everestgrp.com/blogs/agentic-ai-and-core-banking-why-autonomy-will-elevate-the-core-instead-of-replacing-it/)）

### 4.4 中小银行的资源约束

- AI 采购招标数量增长 **110%**，但人才短板突出——[中国金融信息网](https://m.cnfin.com/wx/share?url=//m.cnfin.com/hb-lb//zixun/20260812/4454088_1.html)、[证券时报《AI 采购潮下的中小银行》](https://stcn.com/article/detail/4070757.html)
- 中小银行「抢滩」风控智能体但能力受限——[今日头条转载](https://www.toutiao.com/article/7641801001065792036/)
- 大模型时代中小银行数智化转型的战略与策略讨论——[金融发展研究/中国知网相关文章](https://www.fddnet.cn/2026/jinrongkeji_0414/2722.html)
- 监管侧的应对：金融监管总局鼓励有条件的大型金融机构**向中小金融机构输出算力服务**，并支持「租购并举」模式优化智能算力资源配置——[经济日报](http://www.jingjiribao.cn/static/detail.jsp?id=664178)、[经济日报](http://www.jingjiribao.cn/static/detail.jsp?id=685831)

### 4.5 组织与考核机制不匹配

- **何大勇（BCG）**：AI 落地本质是**组织的大考**；AI 银行的 3 大目标状态需要岗位、流程、考核同步重构——[同花顺](https://news.10jqka.com.cn/20260915/c679924566.shtml)、[移动支付网](https://www.mpaypass.com.cn/news/202609/07090312.html)
- **交行副行长钱斌**：需建立健全与数字化发展深度匹配的**政策框架**，为 AI 技术嵌入金融场景**扫清机制障碍**——[搜狐](https://www.sohu.com/a/970213528_260616)
- **评论**：《数字化转型谨防重技术轻治理》——[中国网财经](http://finance.china.com.cn/money/bank/20260812/6320325.shtml)；田轩《银行智能化需强化风险治理》——[经济日报](http://ipaper.ce.cn/pc/content/202608/03/content_336691.html)
- 经济日报《银行智能体守牢风险底线》——[经济日报](http://www.jingjiribao.cn/static/detail.jsp?id=662191)
- 金融时报《推动银行业保险业扎实做好人工智能技术应用和风险防控》——[金融时报，2026-06-22](https://www.financialnews.com.cn/2026-06/22/content_451453.html)
- 行业判断：金融机构正把 AI 视为**战略转型引擎而非单纯提效工具**，这进一步放大了对组织变革能力的要求——[经济日报](http://www.jingjiribao.cn/static/detail.jsp?id=644069)
- 券商侧参照（知识工作智能体化的建设路径与运行机制）——[央广网金顶智库](https://finance.cnr.cn/rdzt/jdzk/zkyw/20260523/t20260523_527632720.shtml)

### 4.6 典型「教训型」案例汇总

| 案例 | 类型 | 教训 |
|---|---|---|
| Deloitte Australia 报告 AI 错误退款 | 幻觉 | 交付物若未经人工事实核查，专业服务机构需承担退款/声誉成本 |
| KPMG「AI 收益」报告含幻觉 | 幻觉 | 连 AI 主题报告本身都可能是幻觉产物，自我验证机制不可省 |
| 加拿大航空聊天机器人承诺被判有效 | 越权/责任 | 智能体的对外表述直接约束机构，聊天机器人不是「非正式渠道」 |
| 银行影子 AI 事件触发 SEC 8-K | 数据泄露 | 员工未授权使用 AI 是可披露级别的风险事件，需前置管控与披露流程 |
| Community Bank 员工输入个资至 AI 工具 | 数据泄露 | 员工行为是最大的落地风险面，培训与工具治理须并行 |
| 法国兴业银行弃自研 AI 转用 Copilot | 供应链/自研能力 | 自研大模型的长期维持成本被普遍低估 |
| 部分银行智能体「高消耗低成效」被点名 | ROI | Token 成本与业务收益不匹配会直接触发高层 ROI 审查与项目收缩 |
| 金融智能体 25% 项目面临失败风险 | 组合层面 | 项目组合管理需要前置失败率预期，避免全面铺开 |
| 开源组件投毒风险被监管点名 | 供应链 | 开源引入必须做供应链安全审查，不能默认可信 |

---

## 五、关键结论

1. **风险重心的迁移**：从「模型准不准」转向「智能体能不能动、能动多少」。幻觉是既有问题，而**越权与不可逆操作**才是 AI Agent 在银行落地的增量风险，也是中国监管 2026 年密集出拳的核心指向（[央行陆磊讲话](https://www.cei.cn//defaultsite/s/article/2026/08/28/4b4ff607-9d914745-01a0-5715b7c1-39e7_2026.html)、[智能体安全标准](https://www.21jingji.com/article/20260911/herald/3b3c945e333ea4bc8c7617544ec9255f.html)）。

2. **中国监管框架已在 2026 年成形**：金发〔2026〕8 号用 32 项意见把 AI 治理从「技术合规」提升为「董事会工程」——董（理）事会指定专门委员会总责、高风险场景清单化、面向公众/高风险场景使用生成式 AI 须向监管报告、开源供应链审查，加上「谁使用谁负责」的责任原则。配合 2025-09-01 生效的标识办法与 2026-09-11 的智能体安全标准，构成「制度 + 内容标识 + 技术标准」的三层约束（[NFRA 原文](https://www.nfra.gov.cn/cn/view/pages/governmentDetail.html?docId=1261784&itemId=861&generaltype=1)、[KPMG 解读](https://www.kpmg.com/content/dam/kpmgsites/cn/pdf/zh/2026/07/financial-industry-regulation-q2-2026-data-penalty-analysis-and-insight-suggestions.pdf.coredownload.inline.pdf)）。

3. **境外监管的共同主题是「用既有框架管新风险」**：FCA 以既有原则适用 AI；EBA 做 AI Act 与金融监管的映射；MAS 以 FEAT + MindForge + AI 风险管理工具包走「原则 + 工具箱」路径；美国联邦银行机构修订模型风险管理指引承接 SR 11-7 传统。唯一真正新增的横向法规是 EU AI Act，且其高风险义务时间表已被 Digital Omnibus 调整（[EBA 信函](https://eba.europa.eu/sites/default/files/2025-11/2019d1b5-59f8-4149-ad3b-23cfcd4388a1/EBA%20Chair%20letter%20to%20Mr%20Berrigan%20and%20Mr%20Viola%20on%20outcome%20of%20EBA%E2%80%99s%20AI%20Act%20mapping%20exercise.pdf)、[Sullivan & Cromwell](https://www.sullcrom.com/insights/memo/2026/April/OCC-Fed-FDIC-Issue-Revised-Guidance-Model-Risk-Management)、[Bratby](https://bratby.law/digital-omnibus-ai-high-risk-delay/)）。

4. **治理的最小可行集**：①独立服务账号 + 最小权限；②不可逆操作强制人工确认；③金额/频次硬阈值与人机分级授权；④全链路留痕可回放；⑤上线前红队 + 变更后回归评测；⑥供应商集中度管理与开源审查；⑦以 RACI 把 Accountable 落到业务条线负责人（呼应「谁使用谁负责」）。

5. **失败的主因不是模型能力，而是组织与数据**：Gartner 的 30% PoC 放弃率、SBS CEO「瓶颈是数据不是模型」、麦肯锡「遗留系统拖累收益」、中小银行「招标 +110% 但人才短缺」，共同指向同一结论——**AI 银行是一场治理与组织工程**（[Gartner](https://www.gartner.com/cn/newsroom/press-releases/2024-business-vaule-of-genai)、[移动支付网](https://www.mpaypass.com.cn/news/202609/21182056.html)、[BW Businessworld](https://www.businessworld.in/article/banks-miss-out-on-ai-gains-as-legacy-systems-blunt-returns-mckinsey-605030)、[中国金融信息网](https://m.cnfin.com/wx/share?url=//m.cnfin.com/hb-lb//zixun/20260812/4454088_1.html)）。

6. **ROI 审查正在成为筛选机制**：国内已出现银行智能体因「高消耗低成效」被点名、Token 支出激增引发高层关注的公开报道，艾瑞咨询报告则提示约 25% 的金融智能体项目面临失败风险。「全行铺开」的策略正在让位于「按场景核算 ROI + 按风险分级授权」的组合管理（[经济观察报](http://www.eeo.com.cn/2026/0714/957185.shtml)、[经济观察报](http://www.eeo.com.cn/2026/0714/957178.shtml)、[凤凰财经](https://finance.ifeng.com/c/8qvHQuBzuHq)）。

7. **责任归属的落点已经清晰**：机构（而非模型供应商）对智能体行为负责；对客户而言机构是唯一责任主体；对内则通过「谁使用谁负责」+ 董事会专门委员会总责 + 业务条线 RACI 把责任下沉。这也意味着**「AI 是供应商的问题」不构成抗辩**（[金融时报](https://www.financialnews.com.cn/2026-09/29/content_458041.html)、[上海证券报](https://www.cnstock.com/commonDetail/731666)）。

---

## 附录：待核实事项清单

以下内容在本轮检索中仅获取到标题/摘要层级信息，未能核验全文，使用前需以官方原文复核：

1. 金融领域首个智能体安全标准的**准确名称、标准编号、发布机构与生效时间**（仅确认 2026-09-11 发布及「未经授权不得自动化操作金融 App」要点）。
2. 金发〔2026〕8 号的**精确发布日期与施行日期**（检索显示 2026 年 6 月发布、7 月有全文刊载与律所解读，需以 NFRA 原文为准）。
3. FSB《Sound Practices for Responsible Adoption of AI》咨询报告的**精确发布日期**及最终稿是否已发布。
4. MAS Project MindForge 手册的**首次发布日期**；MAS AI Risk Management Toolkit 的**发布日期与适用范围**。
5. EU AI Act 高风险义务在 Digital Omnibus 调整后的**新生效日期与调整范围**。
6. 美国联邦银行机构 2026-04 修订版模型风险管理指引**是否完全取代 SR 11-7 / OCC 2011-12**，及其对生成式 AI/智能体模型的适用口径。
7. Nutanix「95% 银行 AI 试点未进入生产」的**调研样本与方法论**（厂商白皮书，非中立研究）。
8. 韩国国民银行「高风险审批门槛」调整的**具体制度细节**（韩文报道，仅据标题判断）。
9. 法国兴业银行弃用 SogGPT 的**官方原因说明**。
10. 上海金融监管局《若干措施》的**具体条款内容**（仅确认 2026-09-28 印发）。
