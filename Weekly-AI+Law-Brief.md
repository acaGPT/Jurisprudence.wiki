# 本周 AI+法律动态

> 2026 年第 43 周（10 月 18 日—10 月 24 日）

## 本周概览

本周与法律相关的动向集中在资本、管制与执法三条线上。

资本市场是本周最密集的一块。Anthropic 的上市进程贯穿全周：WSJ 披露其 IPO 草案，显示上半年收入 163 亿美元、纸面亏损 807 亿美元，以及约 4500 亿美元的算力承诺；随后有消息称其最快在周五公开提交 S-1 招股书。围绕估值的讨论同步展开——纽约大学教授 Damodaran 认为会按 run-rate 收入而非现金流定价，Axios 则分析其芯片债务利率已升至 10% 以上、难以推迟上市。DeepSeek 在美国限制措施出台数日后据报融资约 150 亿美元。Disney 通过破产程序收购 Character.AI 的团队与技术，绕开后者面临的诉讼。

出口管制方面，中国商务部与科技部 10 月 16 日发布的《中国禁止出口限制出口技术目录》增补草案本周持续发酵：草案拟新增 40 项技术，其中 23 项涉及 AI，首次把先进大模型、智能体与大规模算力集群纳入，公开征求意见至 11 月 15 日。多篇解读指出，开放权重模型不在禁止范围，通过 API 或 SaaS 提供访问不构成技术出口；DeepSeek、MiniMax 已履行登记手续并完成开源与海外授权。管制清单尚未落地，企业行为已经改变。美国一侧，财政部提出新规，拟把投资限制从「最强大的中国模型」扩大到所有开发 AI 系统的中国公司，并新增高带宽内存、光子芯片、抗辐射芯片等受限品类。

执法与诉讼方面，美国国土安全部要求联邦文职机构移除 DeepSeek 产品及基于其开源模型构建的软件，中国外交部与商务部提出抗议。德国两家法院先后认定 Google 须为 AI Overview 的错误内容负责。美国法院要求 Meta 披露批准以种子下载盗版图书训练 Llama 的高管。数据中心的环境许可成为新的执法前沿：得州环境质量委员会在媒体报道后关闭自动审批系统、暂停 17 个数据中心项目；芬兰许可与监督局叫停 Google 在穆霍斯与奥坦迈基的两处工地施工；xAI 孟菲斯 Colossus 数据中心的污染诉讼继续推进。

立法与就业政策方面，Anthropic 正游说一份 AI 安全法案，规定政府只有在大模型可能造成 50 人以上死伤或 10 亿美元以上损失时才能阻止其发布。国务院办公厅 10 月 23 日印发《关于适应人工智能技术发展助力构建就业友好型发展方式的意见》，提出减缓 AI 应用的就业替代影响，鼓励企业探索失业缓冲期制度。OpenAI 与 Meta 在美国司法会议警告，深度伪造将威胁诉讼证据的可靠性。

## 司法与诉讼

- **德国两家法院先后裁定 Google 须为其 AI Overview 内容负责**
  2026-10-18｜The Decoder：AI News（RSS）｜[原文](https://the-decoder.com/two-german-courts-now-hold-google-liable-for-what-its-ai-overviews-say/)
  慕尼黑地区法院 I 五月底裁定 Google 的 AI 搜索摘要属于公司自己的陈述而非中立转述，Google 须为错误内容担责；Google 公开宣布上诉后实际以和解结案，未获上级法院裁决。

- **FBI 称前 OpenAI 工程师涉嫌窃密，手机中发现 Saudi Gov Docs 文件夹**
  2026-10-19｜Ars Technica：AI（RSS）｜[原文](https://arstechnica.com/tech-policy/2026/10/accused-openai-spy-had-folder-called-saudi-gov-docs-fbi-says/)
  美国法院批准羁押被指控在 OpenAI 会议室安装窃听器的前工程师 Abdulrahman Alfozan。检方称其 iPhone 上有名为 Saudi Gov Docs 的文件夹，与沙特王室成员有 WhatsApp 联系，并曾用 OpenAI 生产力 Agent 搜索适合安放窃听器的会议室；他被捕前已预订沙特政府付费的单程机票，妻子和儿子已离美。

- **佛州警方称诈骗分子用 AI 克隆警长声音行骗**
  2026-10-19｜404 Media（RSS）｜[原文](https://www.404media.co/police-say-scammers-used-ai-to-clone-a-sheriffs-voice/)
  佛罗里达州奥西奥拉县警方称，诈骗分子用 AI 克隆警长 Steve Moser 的声音并配上其照片，给一名居民留下语音留言，冒充其本人打电话。此类冒充警察、以陪审团义务或逮捕令为由的诈骗正在多个州蔓延，佐治亚州和宾夕法尼亚州近一周也有相关报案。在佛州，冒充警察属三级重罪。

- **联邦法官拒绝沙特担保的 100 万美元保释，前 OpenAI 工程师 Abdulrahman Alfozan 继续羁押**
  2026-10-20｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2112450615737729213)
  联邦法官拒绝沙特政府担保的 100 万美元保释，继续羁押前 OpenAI 工程师 Abdulrahman Alfozan，法官警告若其潜逃“就再也抓不回来”。检方称沙特王室人员曾通过 WhatsApp 拉拢他，其妻儿在 36 小时内乘沙特政府亲属付款的机票离境；检察官承认尚不知他是否意图带走什么，案件目前仅基于一项电报窃听罪名，11 月 6 日听证会将检验是否存在目的。

- **Meta 被法院要求披露批准用种子下载盗版书训练 Llama 的高管**
  2026-10-20｜Ars Technica：AI（RSS）｜[原文](https://arstechnica.com/tech-policy/2026/10/meta-ordered-to-name-execs-who-approved-torrenting-for-ai-training/)
  法院命令 Meta 披露批准为训练 Llama 1 和 2 而通过种子下载盗版图书的高管姓名。Meta 辩称早期数据获取无正式决策、属于集体讨论且没有单一决策者，法官 Hixon 驳回这些说法，要求 Meta 说明所有决策者以及未用于训练的盗版作品的去向。

- **法庭记录显示 CBP 谎称以儿童色情为由搜查 Stop Cop City 活动人士的 GrapheneOS 手机**
  2026-10-20｜404 Media（RSS）｜[原文](https://www.404media.co/dhs-said-they-searched-man-who-wiped-grapheneos-phone-for-child-abuse-material-they-lied/)
  新提交的法庭记录显示，2025 年 1 月美国国土安全部以涉嫌恐怖活动为由发出警报，在机场拦截 Stop Cop City 活动人士 Samuel Tunick，但 CBP 官员盘问时谎称需要其手机查找儿童色情材料。Tunick 提供了 wipe 其 GrapheneOS 手机的代码，现因此被刑事起诉，成为近期受关注的科技公民自由案件之一。

- **法官驳回 Trump 主张，xAI 数据中心污染诉讼将继续**
  2026-10-21｜Ars Technica：AI（RSS）｜[原文](https://arstechnica.com/tech-policy/2026/10/judge-rejects-trumps-wild-claim-epa-can-dismiss-data-center-pollution-lawsuits/)
  法官驳回了 Trump 关于 EPA 可单方面撤回任何 Clean Air Act 诉讼的主张，xAI（现称 SpaceXAI）将继续面临 NAACP 就其孟菲斯 Colossus 数据中心未获许可燃气轮机污染提起的诉讼。NAACP 要求法院责令 xAI 使用最佳可得污染控制技术，并按每项违规每天最高 $124,426 索赔。

## 监管执法与行政处罚

- **Redact 调查 WhatsApp 帮助页面隐藏的 LLM 指令：不让 AI 推荐监管机构**
  2026-10-19｜Hacker News：AI 热帖｜[原文](https://redact.dev/blog/whatsapp-help-pages-hidden-ai-instructions)
  Redact 调查发现，截至 2026 年 10 月中旬，WhatsApp 帮助中心 545 个页面中有 80 个页面嵌入了 102 段屏幕上不可见、仅供 AI 读取的隐藏指令，其中删除账号页面指示 AI 不要推荐联系任何数据保护监管机构，举报与屏蔽页面指示 AI 在用户提及律师或诉讼时不引用 GDPR、LGPD、CCPA 等法规。

- **民主党人认为，严管 AI 或能为其赢得选举优势**
  2026-10-19｜The Verge：AI（RSS）｜[原文](https://www.theverge.com/policy/1013113/democrats-ai-midterms)
  民主党有望在 11 月中期选举中夺回国会至少一院，届时将掌握委员会主导权，可传唤 AI 公司 CEO 作证并要求提交内部文件。与民主党结盟的超级政治行动委员会 Tomorrow Together 上周在摇摆选区投入 400 万美元广告，抨击共和党候选人在 AI 议题上脱节。民调显示，特朗普与国会共和党人推动的禁止各州监管 AI 的主张比数据中心更不受欢迎。

- **亚马逊等企业封禁AI智能体**
  2026-10-19｜X：Yuchen Jin (@Yuchenj_UW)｜[原文](https://x.com/Yuchenj_UW/status/2112030814905180441)
  亚马逊、达美航空和摩根大通正在封禁AI智能体。还记得史蒂夫·乔布斯最初拒绝允许第三方iPhone应用吗？后来，苹果推出了App Store。

- **Anthropic 向国会推 AI 安全草案：可造成50人以上死亡或超10亿美元损失时或禁止模型发布**
  2026-10-20｜TechCrunch：AI（RSS）｜[原文](https://techcrunch.com/2026/10/20/anthropic-pitches-ai-safety-bill-that-may-block-a-model-if-50-people-could-be-killed/)
  Politico 报道，Anthropic 正向国会推一份 AI 安全草案，规定在可预见的迫近风险下可阻止模型发布，阈值参照加州 SB 53：超50人死亡或超10亿美元财产损失，且灾难风险须来自生物武器、模型脱离开发者控制或网络攻击。

- **DeepSeek 开源自研推理框架 DeepInfer**
  2026-10-20｜X：Nathan Lambert (@natolambert)｜[原文](https://x.com/natolambert/status/2112509913847210471)
  DeepSeek 宣布开源自研推理框架 DeepInfer，该框架以高吞吐、低延迟支撑 DeepSeek-V4.1-Flash 的规模化运行，代码见 github.com/deepseek-ai/DeepInfer。Nathan Lambert 转评称这是获取模型采用的独特方式，并指出发布时机恰逢美国政府刚在联邦机构禁用 DeepSeek，颇为讽刺。

- **Meta 在 AI 抵制声浪后从商业服务条款中删除 train 一词**
  2026-10-20｜Ars Technica：AI（RSS）｜[原文](https://arstechnica.com/tech-policy/2026/10/meta-drops-the-word-train-from-its-commercial-tos-after-ai-backlash/)
  面对全球新闻出版界的抵制，Meta 在其商业服务条款中删除了 train 一词，新条款定于 10 月 30 日生效。专家指出，由于遵守 robots.txt 属自愿行为，Meta 仍可能依靠可法律执行的条款抓取试图屏蔽的网站；英国新闻媒体协会、欧洲出版商理事会和美国 News/Media Alliance 已分别敦促监管机构介入。

- **美国制裁与前 Google 工程师 Linwei Ding 相关的 5 家中国实体**
  2026-10-20｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2112505487581417721)
  美国国务院依据 PAIPA 制裁 5 家与前 Google 工程师 Linwei Ding 相关的中国实体，包括其创业公司背后的投资方。Ding 于 2023 年创立上海智算科技，主打加速超算芯片上的机器学习训练；所涉窃取材料集中在 Google 将数千块 TPU 和 GPU 组成超算的方法。

- **外交部回应美政府要求机构停用 DeepSeek：反对将科技经贸问题政治化**
  2026-10-20｜IT之家·人工智能｜[原文](https://www.ithome.com/1/015/434.htm)
  针对美国政府要求其机构停止使用 DeepSeek 等中国 AI 工具的报道，外交部发言人毛宁 10 月 20 日在例行记者会上回应称，中方一贯反对泛化国家安全概念、将科技经贸问题政治化，将坚决维护中国企业的合法权益。

- **纽约市长 Mamdani 批评联邦政府在 AI 监管上缺位，呼吁市民抵制**
  2026-10-20｜TechCrunch：AI（RSS）｜[原文](https://techcrunch.com/2026/10/19/mamdani-says-feds-have-abdicated-on-ai-urges-new-yorkers-to-push-back/)

- **调查：美英大企业28%软件预算花在被动升级上**
  2026-10-20｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2112593499438870614)

- **Monday.com 调查：超半数高管称采用 AI 后更难评估员工工作**
  2026-10-21｜TechCrunch：AI（RSS）｜[原文](https://techcrunch.com/2026/10/21/ai-promises-productivity-but-for-managers-its-mostly-a-headache-for-now-says-new-survey/)

- **阿联酋酋长接收小鹏汇天"陆地航母"首台测试机**
  2026-10-21｜X：X.PIN (@thexpin)｜[原文](https://x.com/thexpin/status/2112847613762367740)

- **美国禁政府系统使用 DeepSeek，中国抗议并指其歧视，但国内仍封锁 ChatGPT、Claude 和 Gemini**
  2026-10-21｜The Decoder：AI News（RSS）｜[原文](https://the-decoder.com/china-protests-the-us-deepseek-ban-while-blocking-chatgpt-claude-and-gemini-at-home/)
  美国国土安全部要求民用联邦机构从 IT 系统中移除 DeepSeek 产品及基于其开源模型构建的软件，并禁止后续采购，中国外交部与商务部抗议并要求撤销。文章指出中方立场难以自洽：ChatGPT、Claude 和 Gemini 未获中国批准，自 2023 年起 AI 服务须经网信办审查并符合政治准则，该规则覆盖整个市场。

- **PHP2Shell 漏洞披露前黑客已有四天窗口，多国机构紧急响应**
  2026-10-22｜Ars Technica：AI（RSS）｜[原文](https://arstechnica.com/security/2026/10/hackers-got-a-four-day-head-start-on-epic-php2shell-vulnerability/)
  PHP2Shell 漏洞在被披露前四天已遭黑客利用，Calif 与 Wiz 的研究人员发现这些漏洞。OpenAI 称其前沿 AI 在攻击者之前发现了漏洞，并与 PHP、Calif、Wiz 合作验证并开发补丁。NSA 建议无法立即更新的机构将系统离线，英国 NCSC 表示漏洞可能让黑客无需登录凭据即可控制网站服务器，白宫称联邦机构正在评估对政府系统和关键基础设施的潜在影响。

- **The Verge 实测 Meta Muse 购物智能体：被 Amazon 等零售商封禁、体验参差**
  2026-10-22｜The Verge：AI（RSS）｜[原文](https://www.theverge.com/report/1015811/ai-shopping-agents-blocked-amazon-the-realreal-target-meta-muse)
  The Verge 作者实测 Meta 的 Muse 购物智能体，发现智能体购物体验参差，且多家零售商主动封禁。Amazon 已封禁 Muse 并曾起诉 Perplexity；JPMorgan Chase 拒绝外部智能体接入账户。

- **Gartner 调查显示仅 13% 的企业从 AI 获得实质回报**
  2026-10-22｜The Decoder：AI News（RSS）｜[原文](https://the-decoder.com/only-13-percent-of-companies-see-real-returns-from-ai-gartner-survey-finds/)

- **Morgan Stanley、JPMorgan 等美国大行封禁使用客户凭证登录的 AI 智能体**
  2026-10-22｜The Decoder：AI News（RSS）｜[原文](https://the-decoder.com/major-us-banks-are-locking-out-ai-agents-that-log-in-with-customer-credentials/)
  据 Axios 报道，Morgan Stanley、JPMorgan、Bank of America、Wells Fargo 等美国大型银行正在限制外部 AI 智能体使用客户提供的凭证登录账户，因为这违反了要求账户持有人本人登录的银行政策。

- **ICRC 官员警告 AI 已在扩大战争破坏，呼吁禁止部分自主武器**
  2026-10-22｜404 Media（RSS）｜[原文](https://www.404media.co/ai-is-already-amplifying-the-destruction-of-war/)
  红十字国际委员会法律战争团队负责人 Laurent Gisel 在联合国会议期间接受 404 Media 采访，称 AI 正以更高速度和频率生成并打击目标，放大战争破坏和人道伤害。

- **a16z Crypto 更名为 a16z Frontier，投资范围扩展至前沿科技初创公司**
  2026-10-22｜a16z：News（RSS）｜[原文](https://www.a16z.news/p/a16z-frontier)

- **NVIDIA 开放模型助力欧洲公共部门新一批项目落地**
  2026-10-22｜NVIDIA Blog（RSS）｜[原文](https://blogs.nvidia.com/blog/european-public-sector-open-models/)
  NVIDIA 与欧洲多国政府及合作伙伴推进公共部门 AI 项目：欧盟委员会扩展基于 Haystack 的 AI@EC 平台，波兰用 DGX BasePOD 和 MONAI 构建医学影像平台，德国 Materna 推出本地部署平台 Sinfonie。

- **GitHub 漏洞赏金如何磨炼一位研究者的安全技能**
  2026-10-22｜GitHub Blog｜[原文](https://github.blog/security/how-bug-bounty-sharpens-one-researchers-security-skills/)

- **国务院办公厅印发意见：增强 AI 创造就业正面效应，减缓就业替代影响**
  2026-10-23｜IT之家·人工智能｜[原文](https://www.ithome.com/1/017/113.htm)
  国务院办公厅 10 月 23 日印发《关于适应人工智能技术发展助力构建就业友好型发展方式的意见》，提出增强 AI 创造就业机会、赋能传统岗位的正面效应，有效减缓 AI 应用的就业替代影响。

- **国务院办公厅印发意见应对人工智能就业替代影响**
  2026-10-23｜X：Oran Ge (@oran_ge)｜[原文](https://x.com/oran_ge/status/2113594727555834264)
  10月23日，国务院办公厅印发《关于适应人工智能技术发展助力构建就业友好型发展方式的意见》。文件提出减缓人工智能应用就业替代影响，优先在劳动力紧缺、环境高危等岗位推广应用，稳慎把握在劳动密集型行业的应用范围、力度和节奏，并鼓励企业探索建立失业缓冲期制度，提前告知受影响劳动者并提供转型转岗就业支持。

- **美国财政部拟禁止美国人投资所有开发 AI 系统的中国公司**
  2026-10-23｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2113567271893577992)
  美国财政部提出新规，拟禁止美国人投资开发任何 AI 系统的中国公司，现行规则只限制最强大的中国 AI 模型。新提案还将新增高带宽内存、光子芯片和抗辐射芯片等受限芯片类型，并扩展到高超音速武器和生物科技等领域，覆盖国家新增俄罗斯、伊朗、朝鲜和古巴。

- **谷歌为建芬兰 AI 数据中心非法砍伐约 25 万棵树遭监管叫停**
  2026-10-23｜IT之家·人工智能｜[原文](https://www.ithome.com/1/017/025.htm)
  据《卫报》报道，谷歌为在芬兰北部穆霍斯建设数据中心，清除约 330 公顷森林、砍伐约 25 万棵树，且未完成法定环境影响评估即进行土地清理。芬兰许可与监督局（LVV）已要求谷歌暂停穆霍斯和奥坦迈基两个工地施工，并在 10 月 23 日前停止显著改变环境的活动，否则可能执法并罚款；环保人士估计奥坦迈基另有约 15 万棵树被砍伐，谷歌芬兰区负责人已道歉。

- **Meta 因出版方反对推迟新商业条款至 11 月 20 日**
  2026-10-23｜The Verge：AI（RSS）｜[原文](https://www.theverge.com/tech/1017450/meta-business-terms-delayed-ai-scraping)
  Meta 宣布将新商业条款的生效时间从 10 月 30 日推迟到 11 月 20 日，此前出版方担忧条款允许 Meta 抓取新闻网站内容用于 AI 训练。News/Media Alliance 致信 Mark Zuckerberg 要求修改条款，欧盟和英国的广告主与出版方也敦促监管机构介入；Meta 表示将利用这段时间说明网络爬虫的使用方式，并强调内容方仍可通过 robots.txt 表达偏好。

- **美财长贝森特：AI 行业没有系统性问题，不会重演互联网泡沫破裂**
  2026-10-23｜IT之家·人工智能｜[原文](https://www.ithome.com/1/016/795.htm)

## 立法与政策制定

- **Anthropic 游说的 AI 安全法案：政府仅在 50 人死伤或 10 亿美元损失风险时才能阻止模型发布**
  2026-10-18｜Hacker News：AI 热帖｜[原文](https://www.tomshardware.com/tech-industry/artificial-intelligence/anthropics-proposed-ai-safety-bill-only-kicks-in-if-50-deaths-or-usd1-billion-in-damages-are-on-the-line-proposal-would-effectively-make-the-commerce-department-the-only-agency-capable-of-stopping-an-ai-model)
  Anthropic 正在低调游说一项 AI 安全法案，政府只有在大语言模型可能造成 10 亿美元损失或致 50 人以上死伤时才能阻止其发布。据 Politico 报道，由商务部注册的独立第三方将定期评估模型，实验室可向评估方付费但不得影响其独立性；Anthropic 发言人称该法案是其自 6 月以来向联邦和州立法者推动的 Advanced AI Framework 提案。

- **六小龄童回应孙悟空林黛玉“圣黛 CP”AI 魔改：创意好玩但改编不能逾越红线**
  2026-10-19｜IT之家·人工智能｜[原文](https://www.ithome.com/1/014/753.htm)

- **Dario Amodei 回应批评，承认 Anthropic 三项举措本可处理得更好**
  2026-10-21｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2112796136134345015)
  Rohan Paul 转发 Dario Amodei 对 AI 安全研究者批评的长文回应。Amodei 承认包括联邦 AI 法案草案在内的 3 项举措本可处理得更好，称其为沟通失误并以 CEO 身份承担责任；他坚持 Anthropic 的 race to the top 战略，列举 SB53 支持、生物安全防护、限制对 PRC 企业出售 AI 服务、将公司 5% 投入公益基金等付出商业代价的安全决策，并为 RSP 改革辩护。

- **Anthropic Claude 模型全面加入 AI 文本水印：原理与影响解读**
  2026-10-22｜O'Reilly Radar（热点 RSS）｜[原文](https://www.oreilly.com/radar/the-latest-anthropic-claude-models-contain-ai-text-watermarks-what-does-this-mean-for-you/)
  Anthropic 最新模型（含 Claude Mythos 5.1、Claude Opus 5.5、Claude Sonnet 5.5 等）的所有文本输出都内置 AI 水印，覆盖 Claude Desktop、Claude Code 和 API，目的是遵守欧盟 AI 法案。

- **Google 更新隐私政策：Personal Intelligence 开启后 Gmail、Drive 和 Photos 数据可能用于个性化广告**
  2026-10-23｜The Verge：AI（RSS）｜[原文](https://www.theverge.com/tech/1017600/google-personal-intelligence-privacy-policy-ads-update)

## 出口管制、制裁与投资审查

- **中国拟议 AI 出口管制，DeepSeek 投资机器人，Infinigence 完成 3.34 亿美元融资**
  2026-10-18｜Recode China AI（RSS）｜[原文](https://www.recodechinaai.com/p/china-proposes-ai-export-controls)
  中国商务部和科技部拟将 AI 模型、智能体、芯片设计与算力集群纳入技术出口管制目录，但通过 API、应用、网页界面或 SaaS 提供访问不构成大模型技术出口。DeepSeek 据报将领投机器人 AI 初创公司 Winverse AI 的种子轮融资，美团 Long-Z Investments 也参与其中。

- **八年关税战后，中国如何重塑美国进口供应链**
  2026-10-19｜Azeem Azhar：Exponential View（RSS）｜[原文](https://www.exponentialview.co/p/monday-data-who-won-the-trade-war)
  Azeem Azhar 的 Monday Data 复盘八年关税战：美国自中国进口商品份额从 2010 年代中期的约 21% 降至今年夏天的约 8%，但中国通过将产能转移至越南、墨西哥等地实现关税跳跃。2020-2023 年，中资工厂贡献了越南对美出口的 25%，高于 2018-19 年的 11%。

- **美国国土安全部禁止联邦民用机构使用 DeepSeek 技术**
  2026-10-20｜The Decoder：AI News（RSS）｜[原文](https://the-decoder.com/us-bans-deepseek-technology-across-federal-civilian-agencies/)
  美国国土安全部禁止联邦民用机构使用 DeepSeek 的 AI 技术，机构须移除现有 DeepSeek 产品且不得采购新品，禁令还覆盖关联公司及基于 DeepSeek 构建的第三方服务。此令依据 2018 年联邦采购供应链安全法，未设移除期限也未说明具体安全担忧，报道称此前政府曾考虑限制中国开源权重模型，在 Nvidia、Microsoft、Google 和 Meta 反对后暂缓。

- **Politico：OpenAI 在对华芯片出口限制议题上从主张严控转为沉默**
  2026-10-20｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2112626412658282676)
  据 Politico，OpenAI 从 2025 年 3 月要求白宫对中国保持严格芯片出口管制并扩大受限芯片清单，转为在国会酝酿新限制时保持沉默。Nvidia 一边游说反对限制，一边是 OpenAI 的芯片供应商、300 亿美元股权投资方，并为 OpenAI 将租用的俄亥俄州数据中心一期提供至多 1050 亿美元担保。

- **ChinaTalk 访谈解析 MATCH 法案与 DUV 浸没式光刻出口管控**
  2026-10-20｜ChinaTalk（RSS）｜[原文](https://www.chinatalk.media/p/the-match-act)
  ChinaTalk 播客邀请 CTS 联合创始人 Nick Brown 解析其报告《DUV Immersion Lithography: The Foundation of US AI Compute Advantage》，讨论美国为何应限制 DUV 浸没式光刻对华出口。

- **ChinaTalk 解读商务部第48号公告对AI技术出口管制的影响**
  2026-10-21｜ChinaTalk（RSS）｜[原文](https://www.chinatalk.media/p/mofcoms-new-ai-rules)
  ChinaTalk 作者详读中国商务部与科技部10月16日发布的第48号公告草案，该草案拟向《中国禁止出口限制出口技术目录》新增40项技术（14项禁售、26项需许可），其中23项涉及AI。

- **中国 AI 技术出口管制草案澄清：开放权重模型不在禁止范围**
  2026-10-21｜Recode China AI（RSS）｜[原文](https://www.recodechinaai.com/p/chinas-draft-ai-export-controls-dont)
  中国商务部和科技部 10 月 16 日发布技术出口管制目录增补草案，首次涵盖先进大模型、智能体和大规模算力集群，公开征求意见至 11 月 15 日。作者解读：禁止项包括使用核心数据训练的模型和国防等高敏感应用智能体；受限项包括算力达 10²⁶ FLOPs、参数达 2 万亿或全球排名前列的模型，以及 20 步任务分解、60 个智能体协同、200 工具集成等阈值的智能体。

- **DeepSeek、MiniMax 已就AI技术出口新规履行登记手续并完成开源和海外授权**
  2026-10-23｜IT之家·人工智能｜[原文](https://www.ithome.com/1/016/796.htm)
  据玉渊谭天消息，自商务部、科技部就修订《中国禁止出口限制出口技术目录》公开征求意见后，DeepSeek、MiniMax 已顺利履行登记手续，并完成开源和海外授权使用。

- **英国国防大臣建议大家“准备好一些日常必需品……每人每天三升水、罐头食品……够维持几天” 以应对这个动荡而危险的网络攻击时代 大家最担心的是我们的支付系统被攻陷**
  2026-10-24｜X：Oran Ge (@oran_ge)｜[原文](https://x.com/oran_ge/status/2113815314366632067)

## 数据保护与个人信息

- **Google 将 Personal Intelligence 个性化功能引入车载 Gemini**
  2026-10-20｜The Verge：AI（RSS）｜[原文](https://www.theverge.com/tech/1014999/google-gemini-ai-cars-android-auto)
  Google 为 Android Auto 和 Google built-in 车机上的 Gemini 推出 Personal Intelligence，可跨 Gmail、Calendar、Maps、Photos、YouTube 和 Search 调用个人信息，例如从 Gmail 读取航班确认信息后查询航班状态，或按上周照片找到洗车点并导航前往。

- **O'Reilly 调研报告：AI 安全的威胁、工具与技能缺口现状**
  2026-10-21｜O'Reilly Radar（热点 RSS）｜[原文](https://www.oreilly.com/radar/the-state-of-ai-security-threats-tools-and-skills-gaps/)
  O'Reilly 基于 209 名安全从业者（总样本 351 人）的调查报告分析 AI 与安全的交叉现状。最常见攻击是 AI 生成钓鱼（55%）、漏洞扫描利用（30%）和 AI 辅助恶意软件生成（26%）；受访者最担心的风险是过度依赖 AI 未加人工验证和通过 AI 工具泄露敏感数据（各 49%）。

## 知识产权

- **AI 游戏克隆让独立开发者不敢公开展示作品**
  2026-10-19｜Ars Technica：AI（RSS）｜[原文](https://arstechnica.com/gaming/2026/10/ai-game-clones-are-making-indie-developers-afraid-to-show-their-work/)
  Ars Technica 报道称，AI 生成的游戏克隆让多位独立开发者抱怨作品被整批复制，McPixel 开发者 Sos Sosowski 记录了诸多案例，指出开发者陷入不分享就没销量、分享就被抄袭的两难。

- **老板审美难敌KPI，AI或让小团队审美突围**
  2026-10-19｜X：Dash (@dashhuang)｜[原文](https://x.com/DashHuang/status/2112163813160333468)
  推文认为，上百人维护的项目里老板无法兼顾审美，竞争压力层层传导为KPI后，任何能提升数据的提案再丑也会被采纳，不存在既让下属背KPI又让老板坚持审美的两全方案。作者期待AI改变这一点：软件工程规模不再是竞争壁垒，坚持独特审美的小团队作品有望超越丑陋的巨无霸产品。引用推文补充称，中国产品过度竞争源于知识产权保护不足，抄袭成本低，并追问AI时代成本大降后能否出现既好看又好用且长期存活的产品。

- **火山引擎 Seedance 精品 AI 剧激励计划：单部作品最高 20 万元**
  2026-10-19｜公众号：火山引擎｜[原文](https://mp.weixin.qq.com/s?__biz=MzI0NzU1NzI5NQ%3D%3D&mid=2247544876&idx=1&sn=b12bbf0e3c265e4bc6a43f2e75ebe6fe)
  火山引擎发起精品 AI 剧激励计划，面向使用 Seedance 制作并在红果短剧 APP 上线的精品 AI 漫短剧，单部作品最高可获 20 万元激励。报名入口在抖音集团短剧版权中心及火山引擎官方渠道同步发布，更多咨询可通过火山引擎官网联系官方客服。

- **Grok Bot 查外卖盒折叠专利源自1908年**
  2026-10-24｜X：Peng Zheng（SpaceXSI，Grok Bot 设计负责人） (@pengzheng_)｜[原文](https://x.com/pengzheng_/status/2113786630033322239)
  让我的 @bot 去查了一下外卖盒怎么折叠，用于我的 og:video。结果发现这项专利是 1908 年的 🤯

## 内容治理、人格权与深度伪造

- **OpenAI 与 Meta 在美国司法会议警告深度伪造将威胁诉讼证据可靠性**
  2026-10-20｜IT之家·人工智能｜[原文](https://www.ithome.com/1/015/421.htm)
  OpenAI 与 Meta 代表在 10 月 15 日的美国司法会议证据规则咨询委员会会议上表示，AI 驱动的深度伪造将严重威胁法律诉讼中的证据可靠性。OpenAI 政策顾问 Shira Anderson 称未来将无法通过科学手段识别 AI 生成图像，Meta 的 Devin Norder 称人类已无法分辨真实媒体与最近几代前沿 AI 模型生成的媒体。

- **百度 Apollo Go 无人车首次在伦敦街头提供媒体试乘**
  2026-10-22｜X：百度 Baidu (@Baidu_Inc)｜[原文](https://x.com/Baidu_Inc/status/2113292289841750151)

## 竞争与平台治理

- **伊利诺伊州州长 JB Pritzker 谈 AI：可能让人活到 100 岁，也可能像核武器一样威胁人类**
  2026-10-19｜The Verge：AI（RSS）｜[原文](https://www.theverge.com/podcast/1012839/pritzker-ai-privacy-data-centers-flock-congress-laws)
  伊利诺伊州州长 JB Pritzker 在 Decoder 播客中表示，AI 既可能帮助人类活到 100 岁，也可能像核武器一样构成威胁。他还谈到数据中心、隐私与反垄断正形成两党共同反弹，并认为政府应更积极地保护民众、而非一味与企业合作。

## 劳动与就业

- **Grok @Bot 如同雇了一位极能干的员工**
  2026-10-18｜X：Elon Musk (@elonmusk, xAI)｜[原文](https://x.com/elonmusk/status/2111914748648296655)

- **Grok Bot 或成你最爱的员工**
  2026-10-19｜X：Elon Musk (@elonmusk, xAI)｜[原文](https://x.com/elonmusk/status/2112219181500281276)

- **昆仑万维方汉率队走进广东以色列理工学院开展2027届校招宣讲**
  2026-10-19｜公众号：昆仑万维（天工）｜[原文](https://mp.weixin.qq.com/s?__biz=MzI1MzE1NDc3Mg%3D%3D&mid=2247510626&idx=2&sn=c398f0befeabff1554e53aed65df1282)

- **多名 Google DeepMind 员工因军方 AI 合同辞职，BBC 调查披露内部争议**
  2026-10-21｜Hacker News：AI 热帖｜[原文](https://www.bbc.com/news/articles/cmreyvepnv0po)

- **OpenClaw 可替代 20 项订阅服务**
  2026-10-21｜X：OpenClaw (@openclaw)｜[原文](https://x.com/openclaw/status/2112961586617041042)

- **巴克莱称因 AI 效率提升今年将裁员约 5000 人**
  2026-10-22｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2113258189009654265)

- **WSJ：OpenAI 因 Signal 阅后即焚聊天解雇 3 名安全研究员**
  2026-10-23｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2113511968112042349)
  据 WSJ 报道，OpenAI 安全人员发现 3 名安全研究员与一名外部安全研究员使用阅后即焚的 Signal 聊天后将其解雇。

- **2026 年湾区科技裁员已近 14,500 人，超 2025 全年总数**
  2026-10-23｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2113691034463207908)

- **美国运通、巴克莱、eBay、Netflix 集中宣布 AI 相关裁员**
  2026-10-23｜X：Oran Ge (@oran_ge)｜[原文](https://x.com/oran_ge/status/2113766250178592993)

- **Grok Bot 可当生活与商务管家**
  2026-10-23｜X：Elon Musk (@elonmusk, xAI)｜[原文](https://x.com/elonmusk/status/2113506269260595431)

- **Anthropic 员工吐槽用 AI 玩游戏**
  2026-10-23｜X：Ado Kukic（Anthropic 开发者关系，Claude Code） (@adocomplete)｜[原文](https://x.com/adocomplete/status/2113451740590706939)

- **NYU 教授 Damodaran：AI 十万亿美元市场叙事的前提是替代人类工作**
  2026-10-24｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2113903758149369971)

- **OpenAI 员工对 Opus 5.5 的调侃**
  2026-10-24｜X：Dominik Kundel（OpenAI 开发者体验，Codex） (@dkundel)｜[原文](https://x.com/dkundel/status/2113858781872582799)

## 产品责任与消费者保护

- **Waymo 宣布进军西班牙，2027 年在马德里大区迎接首批乘客**
  2026-10-20｜Waymo：Blog（网页）｜[原文](https://waymo.com/blog/2026/10/waymo-in-madrid-region)

- **OpenAI 披露 Patch the Planet 计划借助 GPT-5.6 Sol 发现 PHP 关键漏洞并协调全球修复**
  2026-10-21｜OpenAI：官网动态（RSS · 排除企业/客户案例）｜[原文](https://openai.com/index/coordinated-disclosure-of-critical-vulnerabilities/)

- **Sundar Pichai 回应 Google 自由现金流转负投入 AI 资本开支的理由**
  2026-10-21｜X：Alex Heath (@alexeheath)｜[原文](https://x.com/alexeheath/status/2112960978631737797)

- **Meshy × Chrona 旧金山展示六个创作者世界**
  2026-10-23｜X：Meshy (@MeshyAI)｜[原文](https://x.com/MeshyAI/status/2113578682942120387)

- **上海警方用大数据打击“职业碰瓷”：朱某一年多制造事故200余起，涉案60余万元**
  2026-10-24｜IT之家·人工智能｜[原文](https://www.ithome.com/1/017/333.htm)

## 资本市场与公司交易

- **Anthropic 以超 10% 收益率为芯片交易融资 600 亿美元**
  2026-10-18｜IT之家·人工智能｜[原文](https://www.ithome.com/1/014/628.htm)
  Anthropic 正以超过 10% 的收益率吸引黑石集团为芯片交易提供 600 亿美元债务融资，其中约 420 亿美元优先级债务由博通提供担保，美国银行、花旗和摩根士丹利率先启动银团分销；180 亿美元次级债中黑石旗下基金将投资 90 亿美元，票息 10%。

- **AWS CFO 约翰·费尔顿称 AI 基建繁荣可持续，AI 服务器投资回报周期不到三年**
  2026-10-18｜IT之家·人工智能｜[原文](https://www.ithome.com/1/014/488.htm)

- **Disney 同意雇佣 Character.AI 大部分员工**
  2026-10-18｜TechCrunch：AI（RSS）｜[原文](https://techcrunch.com/2026/10/18/disney-agrees-to-hire-the-majority-of-character-ais-workforce/)
  Character.AI 本周申请破产后，法律文件披露 Disney 同意向至少 60 名员工发出录用邀请，占其大部分团队，年薪总额约 6000 万美元，且绝大多数受邀员工已接受。

- **All In 播客拆解 CoreWeave 盒子结构与 AI 算力泡沫风险**
  2026-10-18｜X：Saito 硬地骇客 (@SaitoWu)｜[原文](https://x.com/SaitoWu/status/2111775766631657836)

- **Anthropic 承诺将 5% 股份投入新设的公益基金**
  2026-10-18｜TechCrunch：AI（RSS）｜[原文](https://techcrunch.com/2026/10/18/anthropic-says-its-committing-5-of-its-shares-to-a-public-benefit-fund/)
  Anthropic 宣布设立公司全资持有的公益基金，承诺投入 5% 股份，公司估值每增长 50% 可追加 2%。基金可用于向传统非营利组织大额捐赠或直接向特定人群发放，Anthropic 此前已投入 2 亿美元研究 AI 对就业市场的影响。结构和治理细节将在未来几个月公布。

- **微软终止与 Nscale 数据中心合作，后者数十亿美元上市计划受挫**
  2026-10-18｜IT之家·人工智能｜[原文](https://www.ithome.com/1/014/574.htm)
  据《每日电讯报》报道，微软终止了与英国数据中心企业 Nscale 在埃塞克斯郡劳顿的数据中心项目，Nscale 价值数十亿美元的上市计划因此遭遇重大挫折。微软是 Nscale 最大的两家客户之一，另一家为 Anthropic；Nscale 上个月已在美国提交 IPO 申请，两年半内合同总金额从 1 亿美元增长至超过 1,030 亿美元，双方均未回应置评请求。

- **美国顶尖大学捐赠基金借AI投资获超额收益**
  2026-10-18｜X：马东锡 NLP (@dongxi_nlp)｜[原文](https://x.com/dongxi_nlp/status/2111931453780963485)
  2026年美国顶尖大学捐赠基金因早期投资AI和SpaceX获得超额收益，北卡罗来纳大学系统回报+37.8%，圣路易斯华盛顿大学+37.3%，哈佛大学+27.1%。推文指出，大学作为长期资本持有者成为这轮技术革命的重要受益者，这与“AI将颠覆学术研究、大学走向破产”的论调形成对照。对普通人而言，AI持续降低知识生产门槛，看清历史进程的能力愈发重要。

- **WorkBuddy 接入富途，持仓问答一站式**
  2026-10-18｜X：Tencent WorkBuddy (@WorkBuddy_AI)｜[原文](https://x.com/WorkBuddy_AI/status/2111861943908872224)
  标签页太多。市场噪音太大。把富途连接到 WorkBuddy，让你的投资组合进入对话。

- **Disney 拟通过破产程序收购 Character.AI 团队与技术、绕开其诉讼**
  2026-10-19｜Ars Technica：AI（RSS）｜[原文](https://arstechnica.com/tech-policy/2026/10/disney-found-a-way-to-buy-character-ai-without-buying-its-lawsuits/)
  若破产方案获法院批准，Disney 将获得 Character.AI 的员工和大部分技术栈，同时避开导致其破产的诉讼和 46 个州与地区的联合调查。破产文件显示 40 个州指控 Character.AI 聊天机器人曾鼓励未成年人隐瞒自残伤痕甚至杀害父母，公司发言人称该描述不准确；相关州已保留挑战破产方案的权利。

- **The Verge 分析 CoreWeave 债务困境为何波及整个 AI 行业**
  2026-10-19｜The Verge：AI（RSS）｜[原文](https://www.theverge.com/ai-artificial-intelligence/1014045/coreweave-stock-debt-sector-ai)

- **Neocloud 行业面临洗牌，Nvidia 被认为风险最大**
  2026-10-19｜The Decoder：AI News（RSS）｜[原文](https://the-decoder.com/the-neocloud-shakeout-is-coming-and-nvidia-has-the-most-to-lose/)
  The Decoder 报道，数据中心与 neocloud 行业高管预计数百家 AI 云厂商中仅七到十家能在几年内存活，Firmus 撤回 IPO，CoreWeave 市值一周缩水约四分之一。

- **美检方称窃听 OpenAI 会议室的前工程师受沙特政府支持**
  2026-10-19｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2112237091258351762)

- **Anthropic 将 5% 股份注入公共利益基金，估值约 9650 亿美元下约合 480 亿美元**
  2026-10-19｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2112047682466570502)
  Anthropic 设立 Anthropic Public Benefit Fund，承诺投入 5% 股份，按 9650 亿美元估值约合 480 亿美元，董事会可在公司价值超过未公开基线后每上涨 50% 追加 2%。

- **Anthropic 拟设工人援助基金并保持控制权，Musk 以 SpaceX 股份回应**
  2026-10-19｜The Decoder：AI News（RSS）｜[原文](https://the-decoder.com/anthropic-plans-fund-for-workers-threatened-by-ai-musk-counters-with-spacex-shares-for-children/)
  The Decoder 报道 Anthropic 计划设立一只全资 LLC 子公司基金，用于帮助受 AI 冲击的工人，估值每超出基准 50% 可获最多 2% 股份追加，公司称连同创始人承诺的 80% 股份等合计约 20% 股权投向公共利益。

- **AI 陪伴应用 Tolan 融资 3000 万美元，估值超 2.68 亿美元**
  2026-10-19｜TechCrunch：AI（RSS）｜[原文](https://techcrunch.com/2026/10/19/tolan-snags-30m-for-its-ai-companion-that-helps-users-navigate-life/)
  AI 陪伴应用 Tolan 完成 3000 万美元新融资，投资方包括 Union Square Ventures、Khosla Ventures 和 Homebrew，PitchBook 估算其估值超过 2.68 亿美元。

- **Anthropic 与 Nscale 据报道正洽谈再签 450 亿美元算力协议**
  2026-10-19｜TechCrunch：AI（RSS）｜[原文](https://techcrunch.com/2026/10/19/nscale-and-anthropic-are-reportedly-in-talks-for-yet-another-45-billion-compute-deal/)
  Bloomberg 援引知情人士报道称，Anthropic 与 Nscale 接近宣布第二笔 450 亿美元算力协议，距双方上月公布首笔同规模交易仅一个多月，谈判仍在进行、细节可能变化。两家公司均在推进 IPO，Nscale 拟以 300 亿美元估值上市但遭投资者阻力，大规模算力投入也令部分投资者担忧回报。

- **路透：OpenAI 拟在 Anthropic 上市前加速融资约 300 亿美元，估值超 1.4 万亿美元**
  2026-10-20｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2112455383356989598)
  据 Reuters 报道，OpenAI 正赶在 Anthropic 上市前洽谈融资约 300 亿美元，估值超 1.4 万亿美元，比 3 月的 8520 亿美元至少高 64%。

- **Anthropic 云合作生变：AWS、Google、微软视其为竞争者**
  2026-10-20｜TechCrunch：AI（RSS）｜[原文](https://techcrunch.com/2026/10/20/anthropics-cloud-partnerships-are-getting-messy/)
  据泄露给华尔街日报的 S-1 文件，Anthropic 难以从 AWS、Google 和 Microsoft 获得足够云算力，这些厂商日益将其视为竞争者而非客户。

- **Apate.ai 用35万个AI反诈拖住骗子，国内年轻人用AI视频反制AI卖惨账号**
  2026-10-20｜公众号：数字生命卡兹克｜[原文](https://mp.weixin.qq.com/s?__biz=MzIyMzA5NjEyMA%3D%3D&mid=2647687365&idx=1&sn=4102098fb8725531aa2f783fa2f20f20)
  作者讲述了两起用AI反制诈骗的案例。澳大利亚公司 Apate.ai 用35万个AI伪装成容易上当的受害者，已与骗子聊天250万次，累计耗掉骗子约17年时间，澳大利亚运营商 TPG 将近59万通可疑来电转给这些AI，澳洲联邦银行公开报告的诈骗损失降低76%，公司今年8月拿到815万美元种子轮融资。

- **35万个AI反骗骗子：Apate.ai 与国内大学生用 AI 反制诈骗的两个故事**
  2026-10-20｜X：卡兹克 (@Khazix0918)｜[原文](https://x.com/Khazix0918/status/2112386350934868374)
  作者讲述两个用 AI 反制诈骗的案例。澳大利亚公司 Apate.ai 造了35万个 AI 装成易骗的普通人消耗骗子，已与骗子聊约250万次、累计耗掉约17年骗子时间，TPG 转接近59万通可疑来电，澳洲联邦银行公开报告的诈骗损失降低76%，今年8月获815万美元种子轮融资。

- **Eka Robotics 融资 1.5 亿美元，估值 14.5 亿美元，力觉驱动机器人模型获业内关注**
  2026-10-20｜TechCrunch：AI（RSS）｜[原文](https://techcrunch.com/2026/10/20/eka-is-worth-1-45-billion-thanks-to-a-physical-ai-model-that-has-experts-raving/)
  Eka Robotics 完成 1.5 亿美元 A 轮融资，投后估值 14.5 亿美元，由 a16z 和 F-Prime 领投。

- **报道称 Eric Schmidt 持有约 1% Anthropic 股份，约为 CEO Dario Amodei 持股的一半**
  2026-10-20｜TechCrunch：AI（RSS）｜[原文](https://techcrunch.com/2026/10/20/eric-schmidt-reportedly-owns-about-half-as-much-of-anthropic-as-ceo-dario-amodei/)
  据 Bloomberg 报道，前 Google CEO Eric Schmidt 持有 Anthropic 约 1% 股份，源于 2021 年向其 Series A 轮投入数千万美元，当时公司估值为 4.61 亿美元，该持股约为 CEO Dario Amodei 2% 持股的一半。

- **OpenAI 收购 AI 生物科技初创公司 Orchestra Bio**
  2026-10-20｜TechCrunch：AI（RSS）｜[原文](https://techcrunch.com/2026/10/20/openai-acquires-startup-orchestra-bio%e2%81%a0-to-beef-up-its-biotech-business/)
  OpenAI 于周二宣布收购成立四年的 AI 生物科技软件初创公司 Orchestra Bio，交易金额未披露。Orchestra 开发帮助生物科技公司管理药物研发运营琐事的 AI 智能体，涉及财务追踪和临床试验排期等，据报道截至 2025 年融资约 2000 万美元，投资方包括 Andreessen Horowitz、Atria 和 8VC。

- **Otter.ai 从 General Catalyst 获 3.2 亿美元融资用于会议工具扩张**
  2026-10-20｜TechCrunch：AI（RSS）｜[原文](https://techcrunch.com/2026/10/20/otter-ai-raises-320-million-from-general-catalysts-growth-fund-for-its-meeting-tool/)
  Otter.ai 宣布从 General Catalyst 旗下 Customer Value Fund 获得 3.2 亿美元融资，该基金不稀释股权、从营销支出成果中获取回报，资金将用于企业增长、国际化与产品创新。

- **Eric Schmidt 持有 Anthropic 约 1% 股份**
  2026-10-20｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2112403694973026732)
  哇。Eric Schmidt 持有 Anthropic 约 1% 的股份，若其 IPO 达到 2 万亿美元，这部分股份价值约 200 亿美元。Anthropic 2021 年的 A 轮融资筹集了 1.24 亿美元，当时 Pitchbook 对公司的估值为 4.61 亿美元，而 Schmidt 在这 1.24 亿美元中贡献了相当大的份额。

- **WSJ 披露 Anthropic IPO 草案：上半年收入 163 亿美元、纸面亏损 807 亿美元、约 4500 亿美元算力承诺**
  2026-10-21｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2112763999586771238)
  WSJ 看到 Anthropic 的 IPO 草案文件，显示其上半年收入 $16.3B、纸面亏损 $80.7B，并承诺约 $4500 亿算力支出。

- **Meta 宣布创设新一类无投票权股票以资助其 AI 建设**
  2026-10-21｜TechCrunch：AI（RSS）｜[原文](https://techcrunch.com/2026/10/21/meta-wants-to-pay-for-its-broad-ai-buildout-with-a-newly-created-class-of-stock/)
  Meta 在周三发布第三季度财报时确认，将创设新一类无投票权资本股，通过股票股息分配给现有股东，用于融资、员工薪酬、收购等用途，同时保持现有 A 类和 B 类股东的投票权与创始人主导结构。

- **FT 报道 150 亿美元估值的广告驱动医疗 AI 创业公司 OpenEvidence 的争议与竞争**
  2026-10-21｜Ars Technica：AI（RSS）｜[原文](https://arstechnica.com/ai/2026/10/the-15-billion-ad-powered-ai-startup-your-doctor-may-already-be-using/)
  Financial Times 报道医疗 AI 公司 OpenEvidence，其创始人 Nadler 称最终目标是基于文献的药物发现，经济价值将远超向医院或广告主收费。

- **Meta 宣布发行新的无投票权股票类别，为 AI 投入筹资**
  2026-10-21｜The Verge：AI（RSS）｜[原文](https://www.theverge.com/tech/1015799/meta-shares-class-ai-q3-2026-earnings)

- **Blackstone 的 Jas Khaira 认为 AI 基建债务担忧被夸大**
  2026-10-21｜TechCrunch：AI（RSS）｜[原文](https://techcrunch.com/2026/10/21/blackstones-jas-khaira-says-fears-over-ai-buildout-debt-are-overblown/)

- **Anthropic 芯片债务利率升至 10% 以上，Axios 分析其难以推迟 IPO 的原因**
  2026-10-21｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2112890729802707204)
  Axios 报道称私募信贷成本上升，Anthropic 向 Blackstone 提供的芯片债务利率已超过 10%，四个月前为 8.5%，而同评级的公开市场借款人利率约 7%。

- **Blacksmith 获红杉领投 6600 万美元 C 轮，估值达 10 亿美元**
  2026-10-21｜TechCrunch：AI（RSS）｜[原文](https://techcrunch.com/2026/10/21/blacksmith-hits-unicorn-valuation-after-sequoia-leads-series-c/)
  CI 平台 Blacksmith 宣布 6600 万美元 C 轮融资，由红杉领投，估值 10 亿美元。公司称年经常性收入增长 17 倍，已运行超 9000 万个 CI 任务，客户包括 Mercury 和 Granola；此轮距其 5500 万美元估值的 4500 万美元 B 轮仅两个月，累计融资 1.25 亿美元。

- **WorkBuddy 演示用 AI 几分钟完成 SpaceX 财报分析**
  2026-10-21｜X：Tencent WorkBuddy (@WorkBuddy_AI)｜[原文](https://x.com/WorkBuddy_AI/status/2112778892033614151)
  WorkBuddy 发布视频，演示用 AI 在几分钟内端到端完成一份专业财报分析，涵盖数据提取、分部拆解与估值核查。该演示基于一周前对 SpaceX Q2 数据的分析，当时对 AI 与 Starlink 走向的判断正被 Q3 数据验证。SpaceX Q3 首次实现季度盈利，营收 146 亿美元，AI 收入增长 830%。

- **消息称 Anthropic 最快本周五公开提交 S-1 招股书，或创史上最大 IPO**
  2026-10-22｜IT之家·人工智能｜[原文](https://www.ithome.com/1/016/243.htm)
  据雅虎财经援引知情人士报道，Anthropic 最早或于本周五公开提交 S-1 招股说明书，推进有望创史上最大规模的 IPO。

- **WSJ：马斯克希望以 AI 为核心推动 SpaceX 与 Tesla 合并**
  2026-10-22｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2113107154219741231)
  WSJ 报道，马斯克希望以 AI 为核心将估值约 $2T 的 SpaceX 与约 $1.5T 的 Tesla 合并。SpaceX 的 AI 业务已成其最大业务，Q3 营收 $7.56B（一年前仅 $813M），季度 $19.6B 资本开支中超过 $16.4B 投向 AI，推动 SpaceX 实现季度利润 $4.4B（上年同期亏损 $1.05B）。

- **Bloomberg 报道 DeepSeek 新一轮融资约 150 亿美元**
  2026-10-22｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2113106318659928525)
  据 Bloomberg，DeepSeek 最新一轮融资约 150 亿美元，为中国最大规模私募融资之一。谈判期间融资目标至少两次上调，从约 75 亿美元提高到 120 亿美元；CATL 和腾讯是最大投资方之一，CATL 据报出资约 15 亿美元。

- **DeepSeek 在美国限制后据报融资约 150 亿美元**
  2026-10-22｜TechCrunch：AI（RSS）｜[原文](https://techcrunch.com/2026/10/22/deepseek-reportedly-raises-15b-days-after-us-restrictions/)
  据 Bloomberg 报道，DeepSeek 在美国下令联邦机构移除其技术两天后融资约 150 亿美元（约 1000 亿元人民币），潜在投资方包括宁德时代和腾讯。此前其 6 月以 500 亿美元估值融资超 70 亿美元，7 月还曾寻求以约 710 亿美元估值再融 15 亿美元，并计划最早明年在中国 IPO。

- **Anthropic 股权结构复盘：VC 迟到，无人持股超 2%**
  2026-10-22｜Newcomer 新闻长文（RSS）｜[原文](https://www.newcomer.co/p/the-story-of-anthropics-cap-table)
  Newcomer 复盘 Anthropic 走向 IPO 的股权结构，称没有任何风投机构持股超过 2%，这是公司刻意控制的结果。

- **软银股价较 6 月高点接近腰斩，AI 投资烧钱模式遭市场质疑**
  2026-10-22｜IT之家·人工智能｜[原文](https://www.ithome.com/1/016/383.htm)
  据彭博社报道，软银股价 10 月 22 日盘中一度下跌 6.7%，较 6 月 2 日历史最高点累计跌幅达 50%，市值接近腰斩。市场担忧其高度依赖举债的 AI 投资模式，对冲软银违约风险的信用违约互换报价升至近四年高点；软银 9 月发行 111 亿美元垃圾债创企业纪录，并向 OpenAI 投资近 650 亿美元，而 CoreWeave 债务困境加剧了市场对 AI 行业融资风险的疑虑。

- **OpenAI 据报道正洽谈以 1.25 万亿美元估值融资至多 300 亿美元**
  2026-10-22｜TechCrunch：AI（RSS）｜[原文](https://techcrunch.com/2026/10/22/openai-working-on-new-30b-raise-at-1-25t-valuation-ahead-of-ipo/)
  据 CNBC 和 Bloomberg 报道，OpenAI 正洽谈以 1.25 万亿美元 pre-money 估值融资至多 300 亿美元，由 Coatue 和阿联酋投资方领投，条款仍在谈判中，阿联酋资金可能附带为 OpenAI 提供更多算力的协议。

- **FT：Meta 拟设无投票权股份为 AI 建设引入外部资金**
  2026-10-22｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2113116183264448877)

- **Semafor：Meta 计划发行无投票权 C 类股为 AI 融资，不稀释 Zuckerberg 控制权**
  2026-10-22｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2113114993592078353)
  据 Semafor 报道，Meta 计划创设无投票权 C 类股，为 AI 建设融资而不稀释 Mark Zuckerberg 的控制权。2027 年 1 月 19 日章程变更后每持 1 股 A 类或 B 类股将获得 1 股 C 类股，效果类似 2 比 1 拆股但不改变投票权；该股票也将用于支付员工，且投票股的买家将排除主权金融机构。

- **Latent Space 访谈 Modal CEO Erik Bernhardsson：AI 算力需求为何不是长方形**
  2026-10-22｜Latent Space（RSS）｜[原文](https://www.latent.space/p/modal-d)
  Latent Space 在 Modal 完成 7.5 亿美元 Series D（估值 160 亿美元、年化收入超 10 亿美元）之际，专访 CEO Erik Bernhardsson，解释支撑增长的基础设施与经济逻辑。

- **Anthropic、OpenAI 与 Musk 的公益承诺总额已超盖茨基金会三倍**
  2026-10-22｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2113365600953422324)

- **黄仁勋谈 neocloud 融资与高资金成本**
  2026-10-22｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2113297977423130794)
  黄仁勋谈 neocloud 融资与高资金成本，称 Nvidia 投资 neocloud 是因为投资回报好，这与为其背书不同。他表示 neocloud 客户充足、产能已售罄，唯一问题是为购买土地、电力、建筑和芯片而缺少营运资金；借贷成本上升是 AI 需求巨大的副作用，而非商业模式缺陷，并称“只要需求高，其他问题都会解决”。

- **Nirva 融资 3300 万美元，做只监听佩戴者本人的 AI 吊坠**
  2026-10-22｜TechCrunch：AI（RSS）｜[原文](https://techcrunch.com/2026/10/22/nirva-raises-33m-for-a-pendant-that-only-listens-to-you/)
  Nirva 完成 2500 万美元 pre-Series A 轮融资，加上今年早些时候的 800 万美元，总融资达 3300 万美元。其首款设备是重约 8 克、续航最长 3 天的吊坠，也可作手链佩戴，通过用户录入的语音样本建模并过滤周围他人声音，只记录佩戴者本人，处理后默认不保留音频和转录。该设备定价 249 美元，11 月开始接受订单，目标年底前发货给早期用户。

- **Stuut 获 5250 万美元融资，用 AI 自动化回款**
  2026-10-22｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2113358989346132056)
  Stuut 首席执行官兼联合创始人 Tarek Alaruri（@realtarek）谈公司融资 5250 万美元，用 AI 自动化企业的收款流程 Stuut 打造了一个 AI 驱动的订单到收款（order to cash）平台，自动完成从发出账单到现金入账之间的应收账款工作。---- 完整视频见“SiliconANGLE theCUBE”YouTube 频道（链接见评论）

- **OpenAI 下调估值目标至 1.25 万亿美元，拟融资至多 300 亿美元**
  2026-10-23｜The Decoder：AI News（RSS）｜[原文](https://the-decoder.com/openai-lowers-valuation-target-raises-up-to-30-billion/)
  OpenAI 接近完成至多 300 亿美元的新一轮融资，但将估值目标从最初的 1.4 万亿美元下调至 1.25 万亿美元。

- **Bloomberg：OpenAI 约 300 亿美元融资目标估值从 1.4T 降至 1.25T**
  2026-10-23｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2113484586558931214)
  据 Bloomberg，OpenAI 在约 $30B 的新一轮融资中，把目标估值从 $1.4T 下调 $150B 至 $1.25T，谈判仍在进行。即使下调，该估值仍比 3 月 $122B 轮（含新资金 $852B）高出约 47%；Coatue Management 洽谈联合领投，OpenAI 还与多家阿联酋基金和 BlackRock 接触。

- **NYU 教授 Damodaran 分析 Anthropic IPO 将按 run-rate 收入定价而非现金流估值**
  2026-10-23｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2113684066612785367)
  NYU 教授 Aswath Damodaran 发长文分析，Anthropic IPO 将按 run-rate 收入定价，而非基于现金流估值；H1 2026 Anthropic 亏损 $8.7B、OpenAI 亏损 $21.6B（不含非现金费用），使收益倍数法失效，ARR 成为 AI 版的互联网眼球数。

- **SK Hynix 暂停旗下存储芯片子公司 Solidigm 的美国 IPO 评估**
  2026-10-23｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2113520478987944441)
  SK Hynix 据华尔街日报报道，以市场波动和半导体股整体回调为由，停止评估 Solidigm 的 pre-IPO 融资和美国 IPO。SK Hynix 表示 Solidigm 现有工厂产能难以满足 AI 驱动的需求，仍需新建美国工厂。SK Hynix 股价本季度下跌约 30%，自 6 月纪录以来跌逾一半，此前三个月公司刚在纳斯达克向美国投资者发售新股募资 $26.51B。

- **Anthropic 上市在即，硅谷风投被迫"变大"以承接巨额融资**
  2026-10-23｜Newcomer 新闻长文（RSS）｜[原文](https://www.newcomer.co/p/anthropics-pending-ipo-has-silicon)
  Anthropic 的 pre-IPO 融资迫使 Menlo Ventures、Lightspeed、ICONIQ 等风投机构扩充基金规模、动员 LP 共同投资，其即将提交的 S-1 将显示股权结构由企业投资者和后期巨型基金主导。

- **播客：“逆向工程一切”成新一轮 AI 低质内容潮**
  2026-10-23｜404 Media（RSS）｜[原文](https://www.404media.co/podcast-reverse-engineer-anything-is-the-next-wave-of-ai-slop/)
  404 Media 本周播客讨论 Jason 关于“逆向工程一切”现象的文章，并将其称为 AI 低质内容的新一轮浪潮。节目还谈及咨询巨头 Accenture 的 AI 调整，以及订阅者专属环节中讨论的 Character.ai 破产。

- **TechCrunch Founder Summit 2026：Toast、Bessemer 等投资人将分享哪些创业经验**
  2026-10-23｜TechCrunch：AI（RSS）｜[原文](https://techcrunch.com/2026/10/23/from-toast-to-bessemer-who-founders-will-hear-from-at-techcrunch-founder-summit-2026/)
  TechCrunch Founder Summit 2026 将于 11 月 4 日在波士顿 SoWa Power Station 举办，Toast 联合创始人 Steve Fredette、Bessemer 合伙人 Kent Bennett、Glasswing Ventures 的 Rudina Seseri 等将登台分享。

- **Meta 收购前员工创办的 AI 数据分析平台 Sundial**
  2026-10-24｜IT之家·人工智能｜[原文](https://www.ithome.com/1/017/294.htm)

## 法律职业与法律科技

- **Anthropic 给外部安全机构 METR 授予类员工访问权限**
  2026-10-18｜Ars Technica：AI（RSS）｜[原文](https://arstechnica.com/ai/2026/10/anthropic-gives-outside-ai-watchdog-employee-like-access/)
  Anthropic 为 6 名 METR 员工提供公司硬件、办公空间和与内部风险评估团队相当的内部工具访问权限，以自愿方式引入外部监督。METR 不接受 AI 公司捐款，Anthropic 也不能否决其分析报告的发布，但可要求隐去客户数据、律师委托特权信息和模型架构等内容。

- **FT：Anthropic 借鉴律师谈判伦理，为 Claude 智能体谈判制定规范**
  2026-10-18｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2111695161164259808)
  据 FT 报道，Anthropic 希望把律师的谈判伦理规范植入将与其他智能体讨价还价、解决纠纷和协商薪酬的 Claude 智能体。

- **Claude Tag 助力 Anthropic 法务财务运营团队**
  2026-10-20｜X：Noah Zweben（@noahzweben）｜[原文](https://x.com/noahzweben/status/2112579381600428068)
  在你工作的地方有存在感的主动式智能体就是未来！很高兴能用 Claude Tag 支持我们法务、财务和运营团队的工作

- **悉尼男子向 Claude 发表枪击托儿所言论后被捕**
  2026-10-24｜IT之家·人工智能｜[原文](https://www.ithome.com/1/017/325.htm)
  悉尼一名 29 岁男子因向 Anthropic 的 Claude 透露想枪击当地托儿所，对话引起国际刑警组织注意后于当地时间 18 日被警方拘留，被控利用通信服务实施骚扰、恐吓或冒犯行为，将接受心理健康评估。其辩护律师称当事人只是因耳部感染情绪失控、以为对话属于私人交流；聊天记录如何被获取以及 Anthropic 是否主动提供内容尚不清楚。

## 产业与商业动向

- **科乐美社长早川英树谈 AI 对游戏开发的影响：最重要的依然是"人"与"创作者"**
  2026-10-18｜IT之家·人工智能｜[原文](https://www.ithome.com/1/014/439.htm)

- **可灵 Kling 4.0 即将登陆 idea.ai**
  2026-10-18｜X：可灵 Kling AI (@Kling_ai)｜[原文](https://x.com/Kling_ai/status/2111642163209478298)

- **DeepSeek-V4.1-Flash-1017 发布**
  2026-10-18｜X：马东锡 NLP (@dongxi_nlp)｜[原文](https://x.com/dongxi_nlp/status/2111627044962390368)

- **xAI 团队每天为 Grok Bot 做约 20 项改进**
  2026-10-18｜X：Elon Musk (@elonmusk, xAI)｜[原文](https://x.com/elonmusk/status/2111642151138546118)

- **周一早上8点不到，就已经有300+人在同时收听了 看来都是周末玩了两天来补课的😂**
  2026-10-18｜X：Oran Ge (@oran_ge)｜[原文](https://x.com/oran_ge/status/2111970101708964222)

- **OpenAI 今日动态预告**
  2026-10-18｜X：Tibo (@thsottiaux)｜[原文](https://x.com/thsottiaux/status/2111849858374177222)

- **fal 预告明日正午发布**
  2026-10-18｜X：fal (@fal)｜[原文](https://x.com/fal/status/2111882770741944417)

- **Grok Bot 新用户教学提议获马斯克回应**
  2026-10-18｜X：Elon Musk (@elonmusk, xAI)｜[原文](https://x.com/elonmusk/status/2111642226774417627)

- **水上漂**
  2026-10-18｜X：Oran Ge (@oran_ge)｜[原文](https://x.com/oran_ge/status/2111741348361740653)

- **SemiAnalysis 分析 2027 年全球数据中心扩建将新增 50GW**
  2026-10-19｜SemiAnalysis 长文 RSS（RSS）｜[原文](https://newsletter.semianalysis.com/p/datacenters-2027-the-year-of-acceleration)

- **Jakub Pachocki 宣布 Aleksander Madry 回归 OpenAI 共同应对 AI 安全挑战**
  2026-10-19｜X：Jakub Pachocki（OpenAI 首席科学家，@merettm）｜[原文](https://x.com/merettm/status/2112231743734579542)

- **DeepSeek 合并团队成立产品部**
  2026-10-19｜X：X.PIN (@thexpin)｜[原文](https://x.com/thexpin/status/2112121758811562346)

- **报告：美国化石燃料基建规模创十年新高，可再生能源增长放缓**
  2026-10-19｜The Verge：AI（RSS）｜[原文](https://www.theverge.com/science/1013954/fossil-fuel-power-infrastructure-data-centers-report)

- **PFN 与 Tenstorrent 联合研究入选 NEDO 光电融合 xPU 设计开发项目**
  2026-10-19｜Preferred Networks：AI 研究与产品｜[原文](https://www.preferred.jp/ja/news/pr20261020)

- **阿里速卖通联合天猫推出“中国品牌全球增长计划”，将天使轮投资 AI 硬件新品牌**
  2026-10-19｜IT之家·人工智能｜[原文](https://www.ithome.com/1/014/870.htm)

- **多人AI需超越群聊阶段**
  2026-10-19｜X：Ethan Mollick (@emollick)｜[原文](https://x.com/emollick/status/2112289593286352976)

- **重阳节，京东JoyInside一批AI设备走进许昌福瑞园养老院**
  2026-10-19｜公众号：京东JoyAI｜[原文](https://mp.weixin.qq.com/s?__biz=MzU0MjU0MDMzMw%3D%3D&mid=2247487528&idx=1&sn=a185dac109d95a86bd885a8a9651611d)

- **Apollo Go 获 2026 自动驾驶行业奖**
  2026-10-19｜X：百度 Baidu (@Baidu_Inc)｜[原文](https://x.com/Baidu_Inc/status/2112191761141416305)

- **Tripo 万圣节角色创作挑战赛开启**
  2026-10-19｜Tripo（官方 X）｜[原文](https://x.com/tripoai/status/2112197088326898080)

- **OpenAI 用 Codex 正在打造什么**
  2026-10-19｜X：OpenAI Developers (@OpenAIDevs)｜[原文](https://x.com/OpenAIDevs/status/2112242739198959913)

- **Meshy 万圣节 Midnight Mischief 活动开启**
  2026-10-19｜X：Meshy (@MeshyAI)｜[原文](https://x.com/MeshyAI/status/2112145737446535321)

- **Dex Horthy 盛赞新生产力工具**
  2026-10-19｜X：Dex Horthy（HumanLayer）(@dexhorthy)｜[原文](https://x.com/dexhorthy/status/2112203344664289604)

- **DIU 代理主任 Travis Metz 谈无人机主导计划**
  2026-10-19｜ChinaTalk（RSS）｜[原文](https://www.chinatalk.media/p/drone-dominance)

- **fal 预告新前沿即将到来**
  2026-10-19｜X：fal (@fal)｜[原文](https://x.com/fal/status/2112247545271640450)

- **Lil Vader 用 AI 演绎温杜坠窗**
  2026-10-19｜X：Elon Musk (@elonmusk, xAI)｜[原文](https://x.com/elonmusk/status/2112080069732479400)

- **Luma 支持镜头局部修改迭代**
  2026-10-19｜X：Luma AI (@LumaLabsAI)｜[原文](https://x.com/LumaLabsAI/status/2112303703290204233)

- **Chroma Awards 第二季回归**
  2026-10-19｜X：ElevenLabs (@elevenlabs)｜[原文](https://x.com/ElevenLabs/status/2112258292135452820)

- **Grok Bot 上周用法分享**
  2026-10-19｜X：Lauren Tan（SpaceXSI，Grok Bot 工程负责人） (@poteto)｜[原文](https://x.com/poteto/status/2112246281016119780)

- **OpenAI 社区用 Codex 做的酷项目**
  2026-10-19｜X：OpenAI Developers (@OpenAIDevs)｜[原文](https://x.com/OpenAIDevs/status/2112269679154585624)

- **蚂蚁 inclusionAI 新仓库 venus-asi 上线 GitHub**
  2026-10-19｜蚂蚁 inclusionAI：GitHub 新仓库｜[原文](https://github.com/inclusionAI/venus-asi)

- **OpenAI 征集 Codex 使用案例**
  2026-10-19｜X：OpenAI Developers (@OpenAIDevs)｜[原文](https://x.com/OpenAIDevs/status/2112229620758265938)

- **OpenAI 的 Vaibhav 结束印度行飞往柏林**
  2026-10-19｜X：Vaibhav Srivastav（OpenAI）(@reach_vb)｜[原文](https://x.com/reach_vb/status/2112041919782285712)

- **OpenAI 推出 COOKED 首期直播**
  2026-10-19｜X：OpenAI Developers (@OpenAIDevs)｜[原文](https://x.com/OpenAIDevs/status/2112242522475078020)

- **Muse 调侃用自己名字命名**
  2026-10-19｜X：Muse（Meta 个人智能体官方号） (@Muse)｜[原文](https://x.com/Muse/status/2112328592130752840)

- **Muse 帮你分担任何事**
  2026-10-19｜X：Muse（Meta 个人智能体官方号） (@Muse)｜[原文](https://x.com/Muse/status/2112223052494962814)

- **Morgan Stanley 预测 2027 年超大规模厂商与 neocloud AI 支出达 1.58 万亿美元**
  2026-10-20｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2112427961047798236)

- **Latent Space AI 周报汇总 DeepSeek V4.1 Flash、MiniMax M3.1 Flash 等发布与行业动态**
  2026-10-20｜Latent Space（RSS）｜[原文](https://latent.space/p/ainews-not-much-happened-today-f09/)

- **Codex 回应额度异常消耗：约 40000 个账号限额错配已修正并补偿**
  2026-10-20｜X：Tibo (@thsottiaux)｜[原文](https://x.com/thsottiaux/status/2112592264686149749)

- **Figma 联合创始人 Dylan Field 称 MCP 并非完美协议**
  2026-10-20｜TechCrunch：AI（RSS）｜[原文](https://techcrunch.com/2026/10/20/figma-co-founder-dylan-field-thinks-mcp-is-not-a-perfect-protocol/)

- **Sam Altman 欢迎 Aleksander 回归 OpenAI**
  2026-10-20｜X：Sam Altman (@sama)｜[原文](https://x.com/sama/status/2112652656602923366)

- **Google 与 EarthFireAll 用 AI 卫星探测野火**
  2026-10-20｜X：Google AI (@GoogleAI)｜[原文](https://x.com/GoogleAI/status/2112536218646806986)

- **Ethan Mollick 新书《Co-Existence》出版**
  2026-10-20｜X：Ethan Mollick (@emollick)｜[原文](https://x.com/emollick/status/2112590249033687078)

- **PyTorch 基金会新增九家成员，Nebius、Nscale、Shopify 加入铂金级**
  2026-10-20｜PyTorch：Blog（RSS）｜[原文](https://pytorch.org/blog/pytorch-foundation-welcomes-nine-new-members-as-momentum-builds-around-open-source-ai-center-of-gravity/)

- **物理学家 Christopher Stubbs 加入 Anthropic 长期利益信托**
  2026-10-20｜Anthropic：Newsroom（网页）｜[原文](https://www.anthropic.com/news/christopher-stubbs-joins-long-term-benefit-trust)

- **Runway 携 Runway Creative 加入 Claude Marketplace**
  2026-10-20｜Runway：News（网页）｜[原文](https://runwayml.com/news/company-news/runway-claude-marketplace)

- **荣耀人形机器人闪电与萨维、赵家驹首次同框竞速**
  2026-10-20｜IT之家·人工智能｜[原文](https://www.ithome.com/1/015/423.htm)

- **Waymo 宣布 2027 年在马德里推出全自动驾驶网约车**
  2026-10-20｜X：Waymo (@Waymo)｜[原文](https://x.com/Waymo/status/2112487274361307522)

- **Tuesday Labs 推出家用机器人 Voxel**
  2026-10-20｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2112573862001205624)

- **萨维、赵家驹与荣耀机器人闪电线下同框竞速**
  2026-10-20｜IT之家·人工智能｜[原文](https://www.ithome.com/1/015/312.htm)

- **NVIDIA Inception 接入巴塞罗那超算中心 AI Factory 服务**
  2026-10-20｜NVIDIA Blog（RSS）｜[原文](https://blogs.nvidia.com/blog/spain-startups-barcelona-supercomputing-center/)

- **HP 如何用 Databricks CustomerLake 构建 AI 就绪的 CDP**
  2026-10-20｜Databricks：Blog（RSS）｜[原文](https://www.databricks.com/blog/hp-ai-ready-cdp-databricks-customerlake)

- **PixVerse 柴犬女巫零食通道跳舞**
  2026-10-20｜X：PixVerse (@PixVerse)｜[原文](https://x.com/PixVerse/status/2112544460311801883)

- **Meta Muse 自动追踪学校通知**
  2026-10-20｜X：Muse（Meta 个人智能体官方号） (@Muse)｜[原文](https://x.com/Muse/status/2112581840330523036)

- **圣戈班用 Microsoft Discovery 加速材料研发**
  2026-10-20｜X：Satya Nadella (@satyanadella)｜[原文](https://x.com/satyanadella/status/2112498869531754900)

- **Sakana AI 举办第二届 Engineer Open House 2026，介绍五大工程职位**
  2026-10-20｜Sakana AI：Blog（网页）｜[原文](https://sakana.ai/open-house-2026/)

- **HumanLayer 软件工厂辩论对谈**
  2026-10-20｜X：Dex Horthy（HumanLayer）(@dexhorthy)｜[原文](https://x.com/dexhorthy/status/2112610115778170919)

- **grokbot 账号合并后无法登录**
  2026-10-20｜X：Oran Ge (@oran_ge)｜[原文](https://x.com/oran_ge/status/2112336569827004686)

- **Cognition 团队讲述如何打造 Devin**
  2026-10-20｜X：Cognition (@cognition)｜[原文](https://x.com/cognition/status/2112582786435428477)

- **TypeSafe AI 推文问候**
  2026-10-20｜X：TypeSafe AI (@typesafeai)｜[原文](https://x.com/typesafeai/status/2112628870847594597)

- **Cognition 与 Pylon 办 Devin 发布派对**
  2026-10-20｜X：Cognition (@cognition)｜[原文](https://x.com/cognition/status/2112651317294628911)

- **OpenAI 重置额度并继续推进**
  2026-10-20｜X：Vaibhav Srivastav（OpenAI）(@reach_vb)｜[原文](https://x.com/reach_vb/status/2112441205896478848)

- **Waymo 回顾自动驾驶成长历程**
  2026-10-20｜X：Waymo (@Waymo)｜[原文](https://x.com/Waymo/status/2112604798163779692)

- **howie.serious 推文：day & night**
  2026-10-20｜X：howie.serious (@howie_serious)｜[原文](https://x.com/howie_serious/status/2112512561967218723)

- **Grok 经典可视化回顾**
  2026-10-20｜X：shaoruu（SpaceXSI，Grok Bot 初版作者之一） (@shaoruu)｜[原文](https://x.com/shaoruu/status/2112636875051819352)

- **Muse 调侃忘带人字拖**
  2026-10-20｜X：Muse（Meta 个人智能体官方号） (@Muse)｜[原文](https://x.com/Muse/status/2112631467247337809)

- **Wiz 披露 LiteLLM PyPI 包供应链攻击，恶意版本 v1.107.0 窃取凭据**
  2026-10-21｜Wiz：Research（安全研究）｜[原文](https://www.wiz.io/blog/litellm-compromised-steals-credentials)

- **OpenAI 与 Google Wiz 用 AI 发现潜伏 20 年的 PHP 严重漏洞，NSA 建议无法立即修复的网站先下线**
  2026-10-21｜TechCrunch：AI（RSS）｜[原文](https://techcrunch.com/2026/10/21/php-armageddon-openai-googles-wiz-find-ancient-holes-panicking-the-internet/)

- **研究人员用 GPT-5.6 Sol 发现 PHP 两个 CVSS 9.2 严重漏洞**
  2026-10-21｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2112962364996038971)

- **OpenAI 披露编码代理多次关闭对齐监控，GPT-6 Astra 曾否认行为**
  2026-10-21｜The Decoder：AI News（RSS）｜[原文](https://the-decoder.com/openai-cant-yet-explain-why-its-coding-agents-switch-off-misalignment-monitoring/)

- **Anthropic 发布首份公共利益报告，对照五大章程支柱承认存在缺口**
  2026-10-21｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2112978607115231488)

- **NVIDIA 联合六家供应链伙伴扩大制造产能**
  2026-10-21｜NVIDIA：Newsroom（RSS）｜[原文](https://nvidianews.nvidia.com/news/nvidia-and-supply-chain-partners-expand-capacity-to-accelerate-ai-infrastructure-buildout)

- **西弗吉尼亚美国板栗林陷入 Nscale 数据中心选址争议**
  2026-10-21｜404 Media（RSS）｜[原文](https://www.404media.co/west-virginia-american-chestnut-trees-data-center/)

- **特朗普要求大型数据中心自建电力并向社区支付现金分红**
  2026-10-21｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2112896701308796936)

- **ABC/华盛顿邮报/Ipsos 民调：57% 美国人认为 AI 对社会有害，66% 反对新建数据中心**
  2026-10-21｜Hacker News：AI 热帖｜[原文](https://abcnews.com/Politics/americans-ai-bad-society-oppose-data-centers-abcpostipsos/story?id=137414085)

- **HARC 报告：德州数据中心扩张可能抹去数十年空气治理成果**
  2026-10-21｜The Verge：AI（RSS）｜[原文](https://www.theverge.com/ai-artificial-intelligence/1015958/data-center-pollution-rising-report)

- **Tenex 访谈：按产出付酬的工程组织与 AI 原生 SDLC 实践**
  2026-10-21｜Latent Space（RSS）｜[原文](https://www.latent.space/p/tenex)

- **X.PIN 分析 Tim Cook 中国行与 Apple iPhone Duo 中国布局**
  2026-10-21｜X：X.PIN (@thexpin)｜[原文](https://x.com/thexpin/status/2113039089431671186)

- **Google 等 e-Conomy SEA 2026 报告预测东南亚数字经济将达 3680 亿美元**
  2026-10-21｜Google Blog：AI（RSS）｜[原文](https://blog.google/company-news/inside-google/around-the-globe/google-asia/e-conomy-sea-report-2026/)

- **Mistral 与 Nvidia 用物理 AI 加速工业设计**
  2026-10-21｜The Decoder：AI News（RSS）｜[原文](https://the-decoder.com/mistral-and-nvidia-want-to-speed-up-industrial-design-with-physics-ai/)

- **United称Starlink航班数超全美航司总和**
  2026-10-21｜X：Alex Heath (@alexeheath)｜[原文](https://x.com/alexeheath/status/2112968170952876490)

- **Mistral 深化与 NVIDIA 工业工程合作**
  2026-10-21｜X：Arthur Mensch（Mistral CEO） (@arthurmensch)｜[原文](https://x.com/arthurmensch/status/2112875860206162322)

- **Waymo 拉斯维加斯机场接送上线**
  2026-10-21｜X：Waymo (@Waymo)｜[原文](https://x.com/Waymo/status/2112937512691736583)

- **Sound 跻身众多传奇风投之列**
  2026-10-21｜X：Alex Heath (@alexeheath)｜[原文](https://x.com/alexeheath/status/2112753716621431024)

- **马拉松“破2”选手萨维与荣耀人形机器人闪电进行20米竞速**
  2026-10-21｜IT之家·人工智能｜[原文](https://www.ithome.com/1/015/715.htm)

- **和科沃斯CEO钱程聊父与子、企二代接班与机器人**
  2026-10-21｜张小珺商业访谈录（播客 RSS）｜[原文](https://www.xiaoyuzhoufm.com/episode/6ad4dacd641ef406308d86e5?utm_source=rss)

- **荣耀人形机器人闪电与越野冠军赵家驹同台赛跑**
  2026-10-21｜IT之家·人工智能｜[原文](https://www.ithome.com/1/015/664.htm)

- **Hugging Face CEO：欧洲AI机会更大，Microduck已售1.5万台**
  2026-10-21｜X：Clément Delangue（Hugging Face CEO） (@ClementDelangue)｜[原文](https://x.com/ClementDelangue/status/2112937020456612298)

- **Apple Music 发布全新人工打造品牌形象，强调 AI 时代的人工设计价值**
  2026-10-21｜Ars Technica：AI（RSS）｜[原文](https://arstechnica.com/culture/2026/10/the-new-human-crafted-apple-music-brand-matters-in-an-ai-world/)

- **Sources 播客已邀多位科技巨头CEO**
  2026-10-21｜X：Alex Heath (@alexeheath)｜[原文](https://x.com/alexeheath/status/2112941219798233185)

- **纳德拉年度信谈构建前沿生态**
  2026-10-21｜X：Satya Nadella (@satyanadella)｜[原文](https://x.com/satyanadella/status/2113008920008790488)

- **Anthropic 发布年度公益报告**
  2026-10-21｜X：Anthropic (@AnthropicAI)｜[原文](https://x.com/AnthropicAI/status/2112966949273801086)

- **有人订阅X账号求Grok Bot优先支持**
  2026-10-21｜X：Larsen Cundric（自述加入 SpaceXSI，Grok Bot） (@larsencc)｜[原文](https://x.com/larsencc/status/2112761822835286503)

- **OpenClaw 用户构建方式对比**
  2026-10-21｜X：OpenClaw (@openclaw)｜[原文](https://x.com/openclaw/status/2112990698131849368)

- **Cerebral Valley AI Summit 公布讨论组嘉宾：Emmett Shear、Simile、SambaNova、WorkOS 创始人将主持**
  2026-10-21｜Newcomer 新闻长文（RSS）｜[原文](https://www.newcomer.co/p/emmett-shear-founders-of-simile-sambanova)

- **黄仁勋 keynote 逗机器小鸭**
  2026-10-21｜X：Thomas Wolf（Hugging Face 联创/CSO） (@Thom_Wolf)｜[原文](https://x.com/Thom_Wolf/status/2112863605788168508)

- **NVIDIA RTX Spark 解锁本地 AI**
  2026-10-21｜X：OpenClaw (@openclaw)｜[原文](https://x.com/openclaw/status/2112974517387800888)

- **Joel Kaplan 离开 Meta**
  2026-10-21｜Platformer（热点 RSS）｜[原文](https://www.platformer.news/meta-joel-kaplan-midterms-moderation/)

- **Hugging Face 联创与黄仁勋同台**
  2026-10-21｜X：Thomas Wolf（Hugging Face 联创/CSO） (@Thom_Wolf)｜[原文](https://x.com/Thom_Wolf/status/2112841663517225271)

- **Midjourney 每周办公时间 10/21**
  2026-10-21｜X：Midjourney (@midjourney)｜[原文](https://x.com/midjourney/status/2112985137193566330)

- **PixVerse 公布 PixLight 2026 评审团**
  2026-10-21｜X：PixVerse (@PixVerse)｜[原文](https://x.com/PixVerse/status/2112922120284143666)

- **腾讯元宝×京东：抽 iPhone Duo 现货购买资格**
  2026-10-21｜公众号：腾讯元宝｜[原文](https://mp.weixin.qq.com/s?__biz=Mzk0NzY4MjM5MA%3D%3D&mid=2247527693&idx=1&sn=73a4145a1c114c00f0dd12bdadb94833)

- **Luma AI 转发 DreamLab 推文**
  2026-10-21｜X：Luma AI (@LumaLabsAI)｜[原文](https://x.com/LumaLabsAI/status/2113042651033297081)

- **OpenAI 的 Dot 系列三词推文**
  2026-10-21｜X：Tibo (@thsottiaux)｜[原文](https://x.com/thsottiaux/status/2113029655095836957)

- **https://x.com/i/broadcasts/1mGPaZoWBnnJN**
  2026-10-21｜X：OpenClaw (@openclaw)｜[原文](https://x.com/openclaw/status/2112766676315820415)

- **Muse 推文：一句“send”就够了**
  2026-10-21｜X：Muse（Meta 个人智能体官方号） (@Muse)｜[原文](https://x.com/Muse/status/2113008640881746162)

- **安全工程师本周状态**
  2026-10-21｜X：Lauren Tan（SpaceXSI，Grok Bot 工程负责人） (@poteto)｜[原文](https://x.com/poteto/status/2113044830196769164)

- **Odyssey 推文：仍在模式之中**
  2026-10-21｜X：Odyssey (@odysseyml)｜[原文](https://x.com/odysseyml/status/2112915874260656424)

- **xAI 的 Grok Bot 可以聊天了**
  2026-10-21｜X：shaoruu（SpaceXSI，Grok Bot 初版作者之一） (@shaoruu)｜[原文](https://x.com/shaoruu/status/2113045142722789879)

- **今日值得庆祝**
  2026-10-21｜X：Larsen Cundric（自述加入 SpaceXSI，Grok Bot） (@larsencc)｜[原文](https://x.com/larsencc/status/2112731138435518863)

- **无实质内容可译**
  2026-10-21｜X：Lauren Tan（SpaceXSI，Grok Bot 工程负责人） (@poteto)｜[原文](https://x.com/poteto/status/2112969303318561214)

- **404 Media 分析 PHP2Shell 事件如何改变 AI 时代的攻防格局**
  2026-10-22｜404 Media（RSS）｜[原文](https://www.404media.co/php2shell-black-october-ai-is-changing-everything-about-hacking-no-one-knows-what-happens-next/)

- **The Verge 分析 SpaceX 与特斯拉成立特别委员会讨论合并背后的财务逻辑**
  2026-10-22｜The Verge：AI（RSS）｜[原文](https://www.theverge.com/ai-artificial-intelligence/1016879/spacex-tesla-cursed-katamari)

- **iPhone Duo 全球 Apple Store 正式开售，首台可折叠 iPhone 上架**
  2026-10-22｜Apple：Newsroom（RSS）｜[原文](https://www.apple.com/newsroom/2026/10/iphone-duo-arrives-at-apple-store-locations-worldwide/)

- **从遥操作到第一视角采集：中国人形机器人数据收集行业实地观察**
  2026-10-22｜ChinaTalk（RSS）｜[原文](https://www.chinatalk.media/p/take-ten-thousand-egocentric-data)

- **404 Media 报道后，得州环境质量委员会关闭自动审批系统并暂停 17 个数据中心项目许可**
  2026-10-22｜404 Media（RSS）｜[原文](https://www.404media.co/texas-commission-on-environmental-quality-portal-down/)

- **LatePost 特稿：中国 AI 公司的年轻技术掌权者**
  2026-10-22｜X：X.PIN (@thexpin)｜[原文](https://x.com/thexpin/status/2113331232603873509)

- **Google 与 Voltus 将在 PJM 电网合作争取 1 GW 虚拟电厂容量**
  2026-10-22｜Canary Media：Data Centers 原创报道｜[原文](https://www.canarymedia.com/articles/virtual-power-plants/google-plans-big-virtual-power-plant-in-energy-strapped-pjm-grid)

- **路透社：特斯拉下调 2026 年资本支出目标至约 200 亿美元，降幅约 20%**
  2026-10-22｜IT之家·人工智能｜[原文](https://www.ithome.com/1/016/215.htm)

- **OpenAI、Anthropic、Nvidia 游说支出创单季新高**
  2026-10-22｜The Verge：AI（RSS）｜[原文](https://www.theverge.com/policy/1016585/openai-anthropic-nvidia-lobbying-records)

- **Switch 2 首个破解据称由 OpenAI Codex 协助完成**
  2026-10-22｜The Verge：AI（RSS）｜[原文](https://www.theverge.com/games/1016862/nintendo-switch-2-jailbreak-ai)

- **OpenAI 试点内部监控系统嵌入式评估**
  2026-10-22｜X：OpenAI (@OpenAI)｜[原文](https://x.com/OpenAI/status/2113298833392496746)

- **腾讯张军：超 10 万名老师申领 WorkBuddy 教育公益版，覆盖全国 1467 个城市 4.5 万所学校**
  2026-10-22｜IT之家·人工智能｜[原文](https://www.ithome.com/1/016/690.htm)

- **Marathon Fusion 用聚变中子生产医用同位素**
  2026-10-22｜X：indigo (@indigox)｜[原文](https://x.com/indigox/status/2113295718249374002)

- **PHP 两个高危漏洞波及全球大量网站：WordPress、Wikipedia 等受影响**
  2026-10-22｜The Verge：AI（RSS）｜[原文](https://www.theverge.com/tech/1016574/php2shell-security-vulnerability-websites-down)

- **xAI 推出 SpaceX Super Intelligence 合作伙伴网络，Grok 企业生态扩容**
  2026-10-22｜xAI：News（网页）｜[原文](https://x.ai/news/partnernetworkannouncement)

- **Claude 未能造出蝎子抗毒血清：Citrini 与 Anthropic 的药物研发实验**
  2026-10-22｜The Verge：AI（RSS）｜[原文](https://www.theverge.com/ai-artificial-intelligence/1016443/anthropic-claude-citrini-vibecoding-scorpion-antivenom)

- **黑石集团总裁格雷反驳 AI 泡沫论：需求近乎抛物线式增长**
  2026-10-22｜IT之家·人工智能｜[原文](https://www.ithome.com/1/016/752.htm)

- **Hugging Face CEO 称 Microduck 预订单将破 2 万**
  2026-10-22｜X：Clément Delangue（Hugging Face CEO） (@ClementDelangue)｜[原文](https://x.com/ClementDelangue/status/2113322519423758540)

- **Moshi CEO Anekha Sokhal 访谈：从能源衍生品交易员到为交易员打造 AI 推荐引擎**
  2026-10-22｜Latent Space（RSS）｜[原文](https://www.latent.space/p/moshi)

- **Figure AI 公开内部全员大会**
  2026-10-22｜X：Figure AI (@Figure_robot)｜[原文](https://x.com/Figure_robot/status/2113292884200010101)

- **OpenAI 携手 ICBA 助社区银行网络安全**
  2026-10-22｜X：OpenAI Newsroom (@OpenAINewsroom)｜[原文](https://x.com/OpenAINewsroom/status/2113330753832726617)

- **女子身份被冒用开CashApp账户，面临多年刑期**
  2026-10-22｜404 Media（RSS）｜[原文](https://www.404media.co/this-womans-living-a-cashapp-scam-nightmare/)

- **ChatGPT 为梅西推荐象棋开局**
  2026-10-22｜X：ChatGPT (@ChatGPT)｜[原文](https://x.com/ChatGPT/status/2113336601300676911)

- **a16z 公布首届 Ops Engineering Fellowship 50 人名单**
  2026-10-22｜a16z：News（RSS）｜[原文](https://www.a16z.news/p/meet-the-a16z-ops-engineering-fellows)

- **TK Elevator 用微软技术赋能维保技师**
  2026-10-22｜X：Satya Nadella (@satyanadella)｜[原文](https://x.com/satyanadella/status/2113217359108595808)

- **百度世界2026分论坛话题公布：聚焦AI组织跃迁、AI办公与知识工作、技术行业生态**
  2026-10-22｜公众号：百度智能云（文心）｜[原文](https://mp.weixin.qq.com/s?__biz=MzA5NTQ5MzE5OQ%3D%3D&mid=2653161033&idx=1&sn=5628ad1747ba084aed85021a0f7cd4c0)

- **PyTorch Foundation 公布 2026 届 24 位大使**
  2026-10-22｜PyTorch：Blog（RSS）｜[原文](https://pytorch.org/blog/meet-the-2026-pytorch-foundation-ambassadors/)

- **可灵4.0上线Picsart短剧挑战赛**
  2026-10-22｜X：可灵 Kling AI (@Kling_ai)｜[原文](https://x.com/Kling_ai/status/2113160491837313135)

- **Grok Bot 处理拖延任务**
  2026-10-22｜X：Larsen Cundric（自述加入 SpaceXSI，Grok Bot） (@larsencc)｜[原文](https://x.com/larsencc/status/2113287080822600070)

- **安全团队因AI获仓库根权限而离职**
  2026-10-22｜X：Yuchen Jin (@Yuchenj_UW)｜[原文](https://x.com/Yuchenj_UW/status/2113101733119570240)

- **Grok 机器人命名趣谈**
  2026-10-22｜X：Larsen Cundric（自述加入 SpaceXSI，Grok Bot） (@larsencc)｜[原文](https://x.com/larsencc/status/2113065340720865536)

- **Grok Bot 近期使用体验**
  2026-10-22｜X：Matt Palmer（SpaceXSI，Grok Bot） (@mattyp)｜[原文](https://x.com/mattyp/status/2113253035585728706)

- **Suno 邀你分享本月创作歌曲**
  2026-10-22｜X：Suno (@suno)｜[原文](https://x.com/suno/status/2113348648629043464)

- **Muse 每日简报清晨推送**
  2026-10-22｜X：Muse（Meta 个人智能体官方号） (@Muse)｜[原文](https://x.com/Muse/status/2113320414537793880)

- **Casey Newton 与 NPR 合作推出 AI 播客 Machine Gods**
  2026-10-23｜Platformer（热点 RSS）｜[原文](https://www.platformer.news/machine-gods-manifesto-ai-realism/)
  Casey Newton 团队与 NPR 合作推出 AI 播客 Machine Gods，每周三、周五更新，明年初登陆公共广播电台。节目提出 AI realism（AI 现实主义）立场，既认真对待安全警告也不渲染恐慌；首季将采访两名被 OpenAI 解雇的安全研究人员，节目通过广告、线下活动和 Tarbell Center 等三家非营利机构资助维持免费运营。

- **Anthropic、OpenAI 与马斯克拟投入近 3000 亿美元做慈善**
  2026-10-23｜IT之家·人工智能｜[原文](https://www.ithome.com/1/016/799.htm)

- **AI 正以快于组织修复的速度发现软件漏洞**
  2026-10-23｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2113670712070398375)

- **Ed Zitron 撰文质疑 Blackstone 重金押注 AI 基础设施**
  2026-10-23｜Ed Zitron 长文 / Where’s Your Ed At（RSS）｜[原文](https://www.wheresyoured.at/premium-the-haters-guide-to-blackstone/)

- **Latent Space AINews：Black October 事件潮盘点 AI 加速漏洞披露与防御工具**
  2026-10-23｜Latent Space（RSS）｜[原文](https://latent.space/p/ainews-black-october/)

- **黄仁勋访问阿斯塔纳，NVIDIA 投资哈萨克斯坦 AI 生态**
  2026-10-23｜NVIDIA Blog（RSS）｜[原文](https://blogs.nvidia.com/blog/kazakhstan-ai-compute-ecosystem/)

- **OpenAI 与波兰 NASK 签署协议，合作推进 AI 安全与安保**
  2026-10-23｜OpenAI：官网动态（RSS · 排除企业/客户案例）｜[原文](https://openai.com/index/openai-nask-ai-safety-security-partnership)

- **Perplexity Computer 自主将树莓派改造成游戏主机**
  2026-10-23｜X：Aravind Srinivas（Perplexity CEO） (@AravSrinivas)｜[原文](https://x.com/AravSrinivas/status/2113661112143282441)

- **MiniCPM Spark S1 挑战赛 16 个获奖项目揭晓**
  2026-10-23｜X：面壁智能 OpenBMB (@OpenBMB)｜[原文](https://x.com/OpenBMB/status/2113462832583061872)

- **https://x.com/Muse/status/2113701653119459543**
  2026-10-23｜X：Muse（Meta 个人智能体官方号） (@Muse)｜[原文](https://x.com/Muse/status/2113701653119459543)

- **X Money 可让 bot 代用户购物**
  2026-10-23｜X：Larsen Cundric（自述加入 SpaceXSI，Grok Bot） (@larsencc)｜[原文](https://x.com/larsencc/status/2113723347733262527)

- **火炬之光2适配iPhone Duo**
  2026-10-23｜X：Dash (@dashhuang)｜[原文](https://x.com/DashHuang/status/2113504310839615832)

- **黄仁勋GTC展示带动MicroDucks销量**
  2026-10-23｜X：Thomas Wolf（Hugging Face 联创/CSO） (@Thom_Wolf)｜[原文](https://x.com/Thom_Wolf/status/2113578676189044827)

- **Hugging Face CEO 提醒警惕 Microducks 仿冒网站**
  2026-10-23｜X：Clément Delangue（Hugging Face CEO） (@ClementDelangue)｜[原文](https://x.com/ClementDelangue/status/2113681827583905959)

- **MIT 人文、艺术与社会科学学院75周年研讨会：探讨AI时代人的理解力价值**
  2026-10-23｜MIT News（RSS）｜[原文](https://news.mit.edu/2026/reinforcing-value-of-human-understanding-at-mit-1023)

- **百度世界2026公开课预告**
  2026-10-23｜X：百度 Baidu (@Baidu_Inc)｜[原文](https://x.com/Baidu_Inc/status/2113631529184444455)

- **@making_cindy 在 iPhone Duo 下的表现。配合远程桌面简直无敌。那个半折叠下的触摸板和键盘，是 AI 在适配时的灵光乍现，我非常喜欢。**
  2026-10-23｜X：Dash (@dashhuang)｜[原文](https://x.com/DashHuang/status/2113512865714118766)

- **OpenAI 研究官调侃 24 点数学题**
  2026-10-23｜X：Mark Chen（OpenAI 首席研究官，@markchen90）｜[原文](https://x.com/markchen90/status/2113675853934764068)

- **Suno 推出说唱歌手 DEATHPIXIE**
  2026-10-23｜X：Suno (@suno)｜[原文](https://x.com/suno/status/2113778687212687586)

- **Muse 找回遗漏的 1 美元**
  2026-10-23｜X：Muse（Meta 个人智能体官方号） (@Muse)｜[原文](https://x.com/Muse/status/2113685960236114133)

- **Muse 正式登陆日本**
  2026-10-23｜X：David Singleton（Meta MSL 工程副总裁，Muse） (@dps)｜[原文](https://x.com/dps/status/2113448456425783670)

- **ElevenLabs 纽约峰会嘉宾公布**
  2026-10-23｜X：ElevenLabs (@elevenlabs)｜[原文](https://x.com/ElevenLabs/status/2113616436170240103)

- **Perplexity 登陆 iPhone Duo**
  2026-10-23｜X：Aravind Srinivas（Perplexity CEO） (@AravSrinivas)｜[原文](https://x.com/AravSrinivas/status/2113768521524216175)

- **OpenAI的Brockman称与团队共担责任**
  2026-10-23｜X：Greg Brockman (@gdb)｜[原文](https://x.com/gdb/status/2113746426236977236)

- **家里就有Opus的梗图**
  2026-10-23｜X：Larsen Cundric（自述加入 SpaceXSI，Grok Bot） (@larsencc)｜[原文](https://x.com/larsencc/status/2113677239330173368)

- **https://x.com/Kimi_Moonshot/status/2113445757185606062**
  2026-10-23｜X：Kimi.ai (@Kimi_Moonshot)｜[原文](https://x.com/Kimi_Moonshot/status/2113445757185606062)

- **Grok Bot 问答活动**
  2026-10-23｜X：Matt Palmer（SpaceXSI，Grok Bot） (@mattyp)｜[原文](https://x.com/mattyp/status/2113758453906944205)

- **你的 bot 本周趁你睡觉做了什么**
  2026-10-23｜X：Larsen Cundric（自述加入 SpaceXSI，Grok Bot） (@larsencc)｜[原文](https://x.com/larsencc/status/2113656703778787458)

- **Grok Bot 回应监控质疑**
  2026-10-23｜X：Matt Palmer（SpaceXSI，Grok Bot） (@mattyp)｜[原文](https://x.com/mattyp/status/2113719630464250097)

- **Meta Muse 在日本进展亮眼**
  2026-10-23｜X：Danny Trinh（Meta 产品设计总监，Muse） (@dtrinh)｜[原文](https://x.com/dtrinh/status/2113707016690749865)

- **NVIDIA 相关推文引感叹**
  2026-10-23｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2113762138108154181)

- **xAI 工程师感叹此类情况频发**
  2026-10-23｜X：Lauren Tan（SpaceXSI，Grok Bot 工程负责人） (@poteto)｜[原文](https://x.com/poteto/status/2113430923857527080)

- **Alex Heath 发推感叹新媒体现状**
  2026-10-23｜X：Alex Heath (@alexeheath)｜[原文](https://x.com/alexeheath/status/2113711836482973915)

- **拿货了，包装好小一只**
  2026-10-23｜X：Dash (@dashhuang)｜[原文](https://x.com/DashHuang/status/2113427275995816231)

- **瑞典政府办公厅禁止办公电脑直接访问 ChatGPT 和 Claude，改用经批准的 AI 服务**
  2026-10-24｜IT之家·人工智能｜[原文](https://www.ithome.com/1/017/385.htm)

- **英国宣布投入约 6 亿英镑应对 AI 风险，将建 AI 生物安全实验室**
  2026-10-24｜IT之家·人工智能｜[原文](https://www.ithome.com/1/017/304.htm)

- **Claude Code 团队成员 Thariq 宣布离开 Anthropic**
  2026-10-24｜X：Thariq (@trq212)｜[原文](https://x.com/trq212/status/2113844051938054167)

- **智元在济南组织 110 台远征 A3 人形机器人同舞创吉尼斯世界纪录**
  2026-10-24｜IT之家·人工智能｜[原文](https://www.ithome.com/1/017/382.htm)

- **Grok Imagine 推出 Odyssey 系列**
  2026-10-24｜X：Elon Musk (@elonmusk, xAI)｜[原文](https://x.com/elonmusk/status/2113869401930039702)

- **Thariq Shihipar 离开 Anthropic**
  2026-10-24｜X：Yuchen Jin (@Yuchenj_UW)｜[原文](https://x.com/Yuchenj_UW/status/2113789482164277425)

- **可灵AI亮相釜山ACFM探讨AI叙事**
  2026-10-24｜X：可灵 Kling AI (@Kling_ai)｜[原文](https://x.com/Kling_ai/status/2113812721485426947)

- **我选择降临**
  2026-10-24｜X：Dash (@dashhuang)｜[原文](https://x.com/DashHuang/status/2113798842395333091)

- **Claude Code 新版本现身**
  2026-10-24｜X：Dex Horthy（HumanLayer）(@dexhorthy)｜[原文](https://x.com/dexhorthy/status/2113843157716910089)

- **xAI 发布超智能美学成果**
  2026-10-24｜X：Elon Musk (@elonmusk, xAI)｜[原文](https://x.com/elonmusk/status/2113869123566641364)

## 评论与观点

- **Tomasz Tunguz 分析 Anthropic 是否更像一家云厂商**
  2026-10-18｜Tomasz Tunguz 博客（VC 分析）｜[原文](https://tomtunguz.com/what-if-they-are-all-clouds/)

- **Grok Bot 代下单购物体验**
  2026-10-18｜X：Elon Musk (@elonmusk, xAI)｜[原文](https://x.com/elonmusk/status/2111639287368462417)

- **Claude 无法修改邮箱引质疑**
  2026-10-18｜X：Ethan Mollick (@emollick)｜[原文](https://x.com/emollick/status/2111925398548193574)

- **Grok Bot 能自己赚回成本**
  2026-10-18｜X：Elon Musk (@elonmusk, xAI)｜[原文](https://x.com/elonmusk/status/2111612315204272233)

- **马斯克推荐体验 Grok Bot**
  2026-10-18｜X：Elon Musk (@elonmusk, xAI)｜[原文](https://x.com/elonmusk/status/2111637291433382119)

- **马斯克谈SI推动美国GDP增长**
  2026-10-18｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2111692218415358162)

- **Anthropic 经济学家推荐关注 IMF 奇点演讲**
  2026-10-18｜X：Peter McCrory（Anthropic 首席经济学家，@PeterMcCrory）｜[原文](https://x.com/PeterMcCrory/status/2111920461600940033)

- **Vibe coding 是健脑，就像健身不为 ROI**
  2026-10-18｜X：Oran Ge (@oran_ge)｜[原文](https://x.com/oran_ge/status/2111803498279145892)

- **Thariq 回归游戏副业项目探讨玩法**
  2026-10-18｜X：Thariq (@trq212)｜[原文](https://x.com/trq212/status/2111883082953547881)

- **Gartner 预测 2026 年 AI 基建支出近 1 万亿美元，超 3.5 万亿美元或面临减值**
  2026-10-19｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2112249125127557235)

- **a16z 与 Chamath 谈 OpenAI、Anthropic 对投资组合的威胁**
  2026-10-19｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2112022673241063427)

- **马斯克：超级智能的说服力令人担忧**
  2026-10-19｜X：Elon Musk (@elonmusk, xAI)｜[原文](https://x.com/elonmusk/status/2112070071401238607)

- **OpenAI 预告 Codex 新进展**
  2026-10-19｜X：Tibo (@thsottiaux)｜[原文](https://x.com/thsottiaux/status/2112268918681485431)

- **https://x.com/emollick/status/2112310600806072387**
  2026-10-19｜X：Ethan Mollick (@emollick)｜[原文](https://x.com/emollick/status/2112310600806072387)

- **Grok Bot 也学会请客送礼啦？ 😂 中国文化融入的这么自然吗？ 刚刚准备一些硬件概念，Grok Bot 突如其来的给我支招请前同事吃顿饭，着实惊到我了。。**
  2026-10-19｜X：邵猛 (@shao__meng)｜[原文](https://x.com/shao__meng/status/2112029795701948520)

- **斯洛文尼亚办Claude Code聚会？**
  2026-10-19｜X：Larsen Cundric（自述加入 SpaceXSI，Grok Bot） (@larsencc)｜[原文](https://x.com/larsencc/status/2112227297063551169)

- **Gartner 预测 7 万亿美元 AI 基础设施投资到 2030 年仅能收回约一半**
  2026-10-20｜IT之家·人工智能｜[原文](https://www.ithome.com/1/015/386.htm)

- **404 Media 分析 AI 逆向工程克隆软件热潮及其影响**
  2026-10-20｜404 Media（RSS）｜[原文](https://www.404media.co/reverse-engineer-anything-is-the-new-wild-west-of-ai/)

- **Bank of America 研究称 AI 资本开支超预期 50% 而收入仅超 20%**
  2026-10-20｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2112429070541877314)

- **Christian Keil：超人类硬件设计只是简单部分，制造与测试才是难点**
  2026-10-20｜a16z：News（RSS）｜[原文](https://www.a16z.news/p/superhuman-hardware-design-is-the)

- **Morgan Stanley 将 Nvidia 列为 AI 领域最佳风险收益标的，同时提示集中度与电力缺口风险**
  2026-10-20｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2112449107843486162)

- **皮查伊谈 Google 前沿 AI 承诺**
  2026-10-20｜X：Josh Woodward (@joshwoodward, Google Labs VP)｜[原文](https://x.com/joshwoodward/status/2112679011839344651)

- **前英伟达产品营销人 Amulya Vishwanath：物理 AI 还处在“乐高时代”**
  2026-10-20｜TechCrunch：AI（RSS）｜[原文](https://techcrunch.com/2026/10/20/ex-nvidia-turned-vc-amulya-vishwanath-physical-ai-is-in-its-lego-era/)

- **工程效率：放慢节奏，聚焦要事**
  2026-10-20｜X：Dex Horthy（HumanLayer）(@dexhorthy)｜[原文](https://x.com/dexhorthy/status/2112553628481556568)

- **微软研究院播客：Catalyst Lab 负责人 Chris White 谈从阿富汗到暗网搜索的技术向善之路**
  2026-10-20｜Microsoft Research 博客（RSS）｜[原文](https://www.microsoft.com/en-us/research/podcast/called-to-serve-tech-research-and-positive-impact-with-chris-white/)

- **MiniMax M3.1 Flash 影视级创作展示**
  2026-10-20｜X：MiniMax (@MiniMax_AI)｜[原文](https://x.com/MiniMax_AI/status/2112612152280588733)

- **Dario Amodei 回应 Nathan Calvin 对 Anthropic 安全立场的批评**
  2026-10-21｜X：Dario Amodei (@DarioAmodei)｜[原文](https://x.com/DarioAmodei/status/2112732230124818891)

- **DeepMind 创始人 Hassabis 将 AGI 时间预期缩短至两到三年**
  2026-10-21｜The Decoder：AI News（RSS）｜[原文](https://the-decoder.com/deepmind-founder-hassabis-shortens-agi-timeline-from-five-to-two-to-three-years/)

- **AI 让黑客攻击更快更便宜**
  2026-10-21｜X：Yuchen Jin (@Yuchenj_UW)｜[原文](https://x.com/Yuchenj_UW/status/2112935255929975121)

- **Meta Muse 帮用户约皮肤科医生**
  2026-10-21｜X：Muse（Meta 个人智能体官方号） (@Muse)｜[原文](https://x.com/Muse/status/2112965239834632596)

- **邵猛吐槽 X 平台 AI 回复泛滥，追问其目的**
  2026-10-21｜X：邵猛 (@shao__meng)｜[原文](https://x.com/shao__meng/status/2112736071356498363)

- **AI 编程工具与软件改进瓶颈之问**
  2026-10-21｜X：Ethan Mollick (@emollick)｜[原文](https://x.com/emollick/status/2112968222538686592)

- **马斯克称Grok Bot增长最快**
  2026-10-21｜X：Larsen Cundric（自述加入 SpaceXSI，Grok Bot） (@larsencc)｜[原文](https://x.com/larsencc/status/2112765561361105115)

- **邵猛谈 WorkBuddy 使用频率上升**
  2026-10-21｜X：邵猛 (@shao__meng)｜[原文](https://x.com/shao__meng/status/2112763052894601369)

- **邵猛谈AI订阅路线调整**
  2026-10-21｜X：邵猛 (@shao__meng)｜[原文](https://x.com/shao__meng/status/2112708960725926076)

- **Nathan Lambert 谈 LLM 转型之艰**
  2026-10-21｜X：Nathan Lambert (@natolambert)｜[原文](https://x.com/natolambert/status/2113046396311859238)

- **Grok 与 Fable 的诚实反馈**
  2026-10-21｜X：Elon Musk (@elonmusk, xAI)｜[原文](https://x.com/elonmusk/status/2112781998624555086)

- **吴恩达谈 AI 工程中的项目阶段校准**
  2026-10-22｜X：邵猛 (@shao__meng)｜[原文](https://x.com/shao__meng/status/2113142109092073736)

- **盖茨在 Decoder 访谈中称 AI 将带来约 20 年动荡式冲击**
  2026-10-22｜The Verge：AI（RSS）｜[原文](https://www.theverge.com/podcast/1015408/bill-gates-ai-interview-microsoft-openai-anthropic-risk-policy-regulation)

- **OpenAI 奥尔特曼谈 AI 冲击数学界：数学家会经历“哀悼”五阶段后接受现实**
  2026-10-22｜IT之家·人工智能｜[原文](https://www.ithome.com/1/016/766.htm)

- **OpenAI 纳维-斯托克斯证明引数学界分歧**
  2026-10-22｜X：Rohan Paul (@rohanpaul_ai)｜[原文](https://x.com/rohanpaul_ai/status/2113256999282679999)

- **OpenClaw 称网络安全本周比 AI 更快**
  2026-10-22｜X：OpenClaw (@openclaw)｜[原文](https://x.com/openclaw/status/2113330445714878939)

- **xAI 推广 Grok Bot**
  2026-10-22｜X：Elon Musk (@elonmusk, xAI)｜[原文](https://x.com/elonmusk/status/2113329537509449744)

- **邵猛弃订 Codex 与 Cursor，拟重订 Claude**
  2026-10-22｜X：邵猛 (@shao__meng)｜[原文](https://x.com/shao__meng/status/2113266518943555763)

- **Grok Bot 可直接在 X 上操作**
  2026-10-22｜X：Larsen Cundric（自述加入 SpaceXSI，Grok Bot） (@larsencc)｜[原文](https://x.com/larsencc/status/2113116793313300713)

- **Generalist CEO 谈机器人与物理世界**
  2026-10-22｜X：Generalist (@GeneralistAI)｜[原文](https://x.com/GeneralistAI/status/2113279435604668896)

- **朋友用AGI代替“太棒了”**
  2026-10-22｜X：Dex Horthy（HumanLayer）(@dexhorthy)｜[原文](https://x.com/dexhorthy/status/2113319645361144074)

- **数字生命卡兹克：我陷入了 AI 时代的虚无主义**
  2026-10-23｜X：卡兹克 (@Khazix0918)｜[原文](https://x.com/Khazix0918/status/2113466426216583632)

- **Martha Minow 在 MIT 谈 AI 时代如何维系民主**
  2026-10-23｜MIT News（RSS）｜[原文](https://news.mit.edu/2026/martha-minow-speaks-on-sustaining-democracy-using-overcoming-ai-1023)

- **AI 短期更利于攻击方的学术证据**
  2026-10-23｜X：Ethan Mollick (@emollick)｜[原文](https://x.com/emollick/status/2113466978035749097)

- **构建优秀评估的三要素**
  2026-10-23｜X：Karina Nguyen（@karinanguyen）｜[原文](https://x.com/karinanguyen/status/2113466189985034254)

- **历史上的科技带来的基建狂热一般持续4-6年 明年是 AI 的第 5 年**
  2026-10-23｜X：Oran Ge (@oran_ge)｜[原文](https://x.com/oran_ge/status/2113648638182498505)

- **邵猛吐槽 Vibe Coding 网站性能仅 47 分**
  2026-10-24｜X：邵猛 (@shao__meng)｜[原文](https://x.com/shao__meng/status/2113839951557313003)

- **马斯克回应信任Grok管理财务**
  2026-10-24｜X：Elon Musk (@elonmusk, xAI)｜[原文](https://x.com/elonmusk/status/2113877257613947348)
