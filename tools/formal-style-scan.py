#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""书面语体检: 口语/单音词检测 + 节奏(抑扬顿挫)检测。

用途: pre-class-overview-writing 阶段 2(写作时预防) 与阶段 5b(润色时核查)。
判据: 现代汉语书面语——同样含义优先双字; 口语词、单音虚词、文言残留一律登记。

只做定位与计数, 不做无断言的批量改写。
  --apply  才执行替换, 且仅供人工逐条确认过词表的规则(规则需带 new 字段)。

用法:
  python3 formal_style_scan.py <file.md>
  python3 formal_style_scan.py <file.md> --group verb --top 20
  python3 formal_style_scan.py <file.md> --rhythm
  python3 formal_style_scan.py <file.md> --apply --rules xu,ruoyi
"""

import argparse
import re
import sys

# ---------------------------------------------------------------- 屏蔽区
# 引文(中英文引号内)、链接、行内代码: 这些区域的措辞不得改动(清单第 0 节边界 2)。
# 2026-10-04 PVI.2.c 实测补第 9 项: 原文块及其后紧跟的全角括号中译。
# 课程页面以 <!-- original:start -->…<!-- original:end --> 包裹英文引文原文,
# 其后紧跟 （…） 为该原文的中译; 二者同属引文, 单音虚词不得改动(清单 §4.3 边界 1、
# §2.2 「英文引文译文中…引文内不动」)。此前掩码不覆盖, 会把中译里的「须/但/若/较」
# 一并改掉, 等于改原文措辞。
MASK_PATTERNS = [
    # 第 1 项：英文原文块 + 紧跟全角括号中译
    # 允许一层嵌套括号（如「与富勒（Lon L. Fuller）和哈特一样」）；原写法 [^\n）]*）
    # 会在第一个「）」处提前收尾，中译后半段漏出屏蔽区，2026-10-08 PVI.2.c 实测。
    # 2026-10-15 PVI.2.c 再实测：惰性中段 [^\n]*? 在同一长行内可跨越多个引文块
    # （起点块的 end 后无「（」，正则继续向后吃到下一个「end+（…）」），把块间正文
    # 误吞进掩码区（「人尽皆知」「按年代编次」等被静默漏扫）——长行页（整节一段）
    # 的扫描因此系统性偏松。改用不占位的否定前瞻，中段不得越过任何 <!-- original 标记。
    r"<!-- original:start -->(?:(?!<!-- original)[^\n])*?<!-- original:end -->（(?:[^（）\n]*（[^（）\n]*）)*[^（）\n]*）",
    # 第 2 项：原文块本身即为中译（课程页把中文引文也裹进 original:start/end），
    # 其尾部不一定带全角括号。判据：块内含汉字。中段同样不得跨界（同第 1 项）。
    r"<!-- original:start -->(?=[^\n]*[一-鿿])(?:(?!<!-- original)[^\n])*?<!-- original:end -->",
    r"\u300c[^\u300c\u300d]*\u300d",      # 「…」
    r"\u300e[^\u300e\u300f]*\u300f",      # 『…』
    r"\u300a[^\u300a\u300b]*\u300b",      # 《…》(篇名书名号内的措辞一律不动)
    r"\u3008[^\u3008\u3009]*\u3009",      # 〈…〉
    r"'[^'\n]*'",                          # '…'
    r'"[^"\n]*"',                          # "…"
    r"\[[^\]]*\]\([^)]*\)",                # markdown 链接
    r"`[^`\n]*`",                          # 行内代码
    # 第 10 项：页脚版权声明固定句（2026-10-08 PVI.2.c 实测）。全站 11 页逐字统一，
    # 先例页（PIV.5/PVI.1.a 等）一律保留「须先行取得书面同意」；改动即与全站脱节。
    # 单字 npost 拦不住（「须|先|行」中间隔着「先」），故整句进屏蔽区。
    r"公开出版、网络公开发布、商业培训或二次改编须先行取得书面同意",
]

# ---------------------------------------------------------------- 词表
# 字段: old 待查串 / new 建议双字(空=仅登记, 不自动改) /
#       npre 前禁 / npost 后禁 / req_pre 前必 / req_post 后必
# 说明写进 note, 供人工研判。
R = []


def rule(name, old, new, note, npre=None, npost=None, req_pre=None, req_post=None,
         bol=False, nbol=False, nline=None):
    R.append(dict(name=name, old=old, new=new, note=note,
                  npre=npre, npost=npost, req_pre=req_pre, req_post=req_post,
                  bol=bol, nbol=nbol, nline=nline))


# --- A 组: 单音虚词(核心, 同义双字优先) ---
rule("xu",       "须", "必须", "单音情态动词 → 必须(须臾/须知/必须/无须 除外); 2026-10-05 PVI.2.c 补前禁 尤|终(「尤须/终须」→「尤必须/终必须」不通顺)", npre="必|无|尤|终", npost="臾|知|要")
rule("ruoyi",    "若", "倘若", "单音假设连词 → 倘若/如果(若干/若望/若翰/倘若/假若 除外)", npre="若|倘|如|假|设", npost="干|望|翰")
rule("yi",       "已", "已经", "单音副词 → 已经(已经/已然/已有的/本已/既已/已见/已于 除外); 2026-10-05 PVI.2.c 补前禁 亦|皆|实(「亦已/皆已/实已」加「已经」属赘余), 后禁 属|读(「已属/已读」为固定搭配); 2026-10-08 PVI.2.c 再补后禁 记——「已记录的判决」作定语, 改「已经记录的」不成立(首轮误禁「录」, 隔了「记」字未生效, 已误改一次并回改)", npre="已|本|既|照|同|亦|皆|实", npost="经|然|有|于|见|是|不|能|会|可|属|读|记")
rule("ying",     "应", "应当", "单音情态动词 → 应当(应当/应该/应用/应然/回应/对应/应对/一应俱全 除外)", npre="应|回|对|反|适|供|相|效|报|感|呼|响", npost="当|该|用|届|然|变|试|考|邀|征|付|得|答|战|不|有|对|俱")
rule("xu2",      "需", "需要", "单音动词 → 需要(需要/需知/急需/只需/所需/需求 除外); 2026-10-07 PVI.2.c: 「必需」为固定词, 「需」的前字为「必」, 故补**前**禁 必(此前误加在后禁, 致「时代所感之必需」被误改为「必需要」——错误方向已修正, §2.5 判定通则)", npre="需|急|只|所|必", npost="要|求")
rule("yin",      "因", "因为", "单音因果连词 → 因为(因为/因而/因此/原因/因素/主因/因其 除外); 2026-10-05 PVI.2.c 补前禁 成(「成因」→「成因为」不通, 本页 2 处: 其成因之一/规则成因)", npre="因|原|主|其|结|动|成", npost="为|而|此|素|子|果|其|者|所|如")
rule("gu",       "故", "因此", "句首文言连词 → 因此(故意/故乡/故事 除外)", npre="故", npost="意|乡|事|障|宫|居", bol=True)
rule("qie",      "且", "并且", "单音连词 → 并且/而且(而且/并且/况且/当且仅当 除外)", npre="而|并|况|尚|苟|当|后", npost="且")
rule("ji",       "及", "以及", "单音连词 → 以及(及其/以及/涉及/提及/触及/不溯及既往 除外)", npre="及|以|涉|提|触|溯|论|遍|顾|危|普|不|无|又|并|力|企|波|所|而|亦|推|可", npost="其|格|时|早|第|的|要|是|很|最|也|都|就|而|及")
rule("huo",      "或", "或者", "单音连词 → 或者(或者/或许/或多/或少 除外); 前禁 抑(「抑或」); 2026-10-08 PVI.2.c 补后禁 未|重|望|为——「明说或未明说」「启发或重要」为固定搭配, 「或望文生训，或跨语境挪用，或后期学派倒灌」「或为…」属三项排比, 改「或者」即破坏节奏(三项须同留同改, 只禁首项会造成「或A，或者B」的畸形)(先例 PIII.3 留单音「或」32 处)", npre="或|抑", npost="者|许|多|少|未|重|望|跨|后|为")
rule("dan2",     "但", "然而", "句首/句间转折 → 然而(双字, 书面; 可以但不必 除外)", npre="但", npost="是|必|不|可|能|会|要|只", bol=True)
rule("dan",      "但", "但是", "句中转折 → 但是(可以但不必 除外)", npre="但", npost="是|必|不|可|能|会|要|只", nbol=True)
rule("hai2",     "还", "此外", "句首「还」表补充 → 此外(双字, 书面)", npre="还", npost="是|有|原|债|礼|价|能|会|可|要|想|剩", bol=True)
rule("hai",      "还", "仍然", "句中「还」表依旧 → 仍然(还是/还有/还能/还要 除外); 2026-10-08 PVI.2.c 补后禁 算——「还算不算」为固定口语式, 改「仍然算不算」不成立", npre="还", npost="是|有|原|债|礼|价|能|会|可|要|想|算", nbol=True)
rule("zai",      "再", "", "单音副词 → 再次; 「不再(不复)」「先…再(次序)」「再进一层」不改", npre="再|不|也|并|毫|决|未", npost="次|者|说|生|现|版|审|造|加|度|分|起|进|来|三|能|读|写", nline="先")
rule("zhi",      "只", "",   "单音限定 → 仅; 「只 + 动词」(只以/只在/只会/只需/只谈) 一律不改, 已降为仅登记", npre="只|仅", npost="是|有|要|能|好|得|剩|顾|言|字|数|见|管|不|以|在|会|于|取|谈|具|给|把|被|最|更")
rule("geng",     "更", "更加", "单音程度 → 更加; 后接单字形容语素(更易/更小/更强/更早/更懂/更像)不改", npre="更", npost="为|加|多|好|改|换|迭|替|不|进|何|况|无|易|具|小|强|难|早|少|大|便|接|确|明|普|常|直|紧|远|近|深|广|重|要|严|简|提|靠|可|能|会|有|如|说|到|高|前|晚|浅|佳|良|名|正|新|动|速|懂|像|堂|皇|把|反|用")
rule("wei",      "未", "尚未", "单音否定副词 → 尚未(未来/未必/未知/未成/并未/未见 除外)", npre="尚|未|并|也|仍|毫|从|均|皆|而|由", npost="来|必|知|成|婚|能|而|答|及|看|说|见|获|至|自|完|决|读|明|有")
rule("jiao",     "较", "较为", "单音程度 → 较为(较为/较之/比较/计较/较少/较多 除外)", npre="较|比|计|相", npost="为|之|少|多|好|大|小|早|晚|近|远|强|弱|高|低|长|短|易|难|深|浅|重|轻")
rule("ji2",      "极", "极为", "单音程度 → 极为; 后接单字形容语素(极易/极早/极准)与固定词(极致)不改; 名词「(一)极」不改", npre="极|终|积|消|两|南|北|阳|电|磁|正|负|的|一", npost="其|为|端|度|权|限|简|易|具|小|强|难|早|少|大|深|广|重|准|致")
rule("shen",     "甚", "十分", "单音程度 → 十分/非常(甚至/甚远/甚深/甚广 除外)", npre="甚", npost="至|远|深|广")

# --- B 组: 口语动词(核心) ---
rule("ba",       "把", "将",  "口语处置式 → 将(把握/把持/把关 除外)", npre="把", npost="握|持|关|风|戏|式")
rule("rang",     "让", "使", "口语使役 → 使(让与/让步/让出/让渡 除外)", npre="让", npost="步|与|位|座|出|渡|步")
rule("zuo",      "做", "", "口语动词 → 作出/进行/从事(做出/做工 除外)", npre="做", npost="出|工|法|主|派|伴")
rule("yong",     "用", "", "单音动词 → 使用/采用(用法/用途/用意 除外)", npre="使|采|应|使", npost="法|途|户|意|品|具|力")
rule("gei",      "给", "",   "口语动词 → 给予/提供; 「给 + 人 + 物」(给了他一个理由) 不改, 已降为仅登记", npre="给|交|递|留|让|送|付|提", npost="予|出|以|了|到|于|我|你|他|她|们")
rule("kao",      "靠", "",   "单音动词 → 依靠/凭借; 「靠左/靠前/单靠」为构词, 已降为仅登记", npre="可|依|投|牢", npost="近|山|背|左|右|前|一|这|那|谁|今|道")
rule("an",       "按", "按照", "单音介词 → 按照/依据(按照/按语 除外)", npre="按", npost="照|语|照|例|主|题|时|地|序|部|照|件|需|口|代")
rule("ju",       "据", "",   "单音介词 → 依据/根据; 著录取代公式「据原书第x版译出」不改, 已降为仅登记", npre="根|依|数|证|票|单|占", npost="说|此|称|以|为|己|原|版|译|出|同|本|书|稿|调|调|访")
rule("shuo",     "说", "", "归属动词 → 指出/认为/主张; 学者主张不写「说」", npre="所|话|如|者|假|学|解|界", npost="法|明|服|着|教")
rule("kan",      "看", "", "口语动词 → 理解/看待(看法/看来/看到 除外)", npre="所|好|难|查|观|查", npost="法|来|到|见|待|护|管|齐")
rule("bian",     "变", "", "单音动词 → 改变/变得(变成/变化/变动 除外)", npre="改|转|演|突|巨|量", npost="成|化|动|革|迁|数|量|幻")
rule("cheng",    "成", "", "单音动词 → 成为(成为/成功/成果/成分 除外)", npre="生|形|构|组|造|完|赞|译", npost="为|功|果|本|员|年|文|见|立|熟|型|分|规|语|名|比|正|色|千|百|十")

# --- C 组: 口语副词/方位/指代 ---
rule("hen",      "很", "十分", "口语程度 → 十分/非常/颇为(很能/很难 等后接单字能愿者不改)", npre="很", npost="能|难|少|多|快|慢|早|晚|大|程|可")
rule("tai",      "太", "过于", "口语程度 → 过于(太阳/太平/太空/太极/麦金太尔 除外)", npre="太", npost="阳|平|空|极|古|后|子|郎|尔|和|原")
rule("mei",      "没", "没有", "口语否定 → 没有(没有/没收/没落 除外)", npre="没", npost="有|收|落|入")
rule("henduo",   "很多", "许多", "口语数量 → 许多/大量")
rule("youxie",   "有些", "某些", "口语数量 → 某些/一些")
rule("youdi",    "有的", "", "口语数量 → 某些/部分; 持有的/特有的/已有的/本有的 为构词, 不改")
rule("li",       "里", "中",   "口语方位 → 中/之中(这里/那里/哪里/嘴里; 音译人名如格里塞/马里旦/亚里士多德 除外)", npre="这|那|哪|心|家|乡|公|英|华|城|村|屋|夜|假|平|暗|梦|雾|嘴|佩", npost="程|面|外|塞|旦|士|斯|尔|曼|姆|纳|特|德|丁|利|多|亚|逊|兹|基|茨|夫|娃|娜|奇")
rule("ci",       "此", "", "单音指代词; 此书→这部书/该书, 需按宾语选量词, 不自动改; §4.2a(2026-10-09) 一律改当代学术汉语, 保留列: 因此/如此/彼此/就此/此外/此后/此时/此刻/由此/据此/于此/自此/至此(2026-10-11 补后五项)", npre="因|为|据|自|至|由|就|在|与|对|从|如|彼|于", npost="外|后|前|时|间|处|举|番|刻|地|岸|生")

# --- D 组: 文言残留(可选, 默认仅登记) ---
rule("qi",       "其", "", "文言代词; §4.2a(2026-10-09) 一律改当代学术汉语: 该/这/它(的)。保留列: 其实/其他/其中/及其/其余/其次/尤其, 及列举标记 其一/其二…(§4.2a「其一／其二作列举标记可保留」; 后禁用内层断言排除「其一贯/其一致」)。高度依赖语境, 不自动改, 逐条判", npre="尤|极|更|最|及", npost="中|他|实|次|余|间|[一二三四五六七八九十](?![贯致的系列])")
rule("zhi2",     "之", "", "文言结构助词; §4.2a(2026-10-09) 推翻「一般保留(有节奏)」旧口径, 一律改当代学术汉语: 之→的。保留列(构词/固定词, 不改): 之间/之前/之后/之上/之下/之中/之外/之内/之一/之所以/之际/之分/之别/之类/之争/之道(2026-10-11 收尾盘查补后三者), 词汇化的 随之/与之, 及书名《法律之道》。高度依赖语境, 不自动改, 逐条判", npre="随|与", npost="间|前|后|上|下|中|外|内|一|所|际|分|别|类|争|道")
rule("yu",       "于", "",   "文言介词 + 年份 → 在; 「他于 2022 年去世」一类已通行的书面格式不改, 降为仅登记", npre="是|基|属|关|对|至|由|处|善|忠|乐|易|难|急|忙", npost="是|世|年|月", req_post=r"\s*\d{4}")

# --- D 组续: 半文不白(之乎者也)安全替换, 2026-10-09 裁定一律改当代学术汉语(§4.2a) ---
# 之/其/此/而/则/者 高度依赖语境, 不进本表自动替换, 由 §4.2a 人工逐条判; 此处只收
# 无歧义的安全替换。复合词防护见各规则 npre/npost; 亦然→也一样 需整词处理, 故 npost 禁「然」。
rule("yi3",      "亦", "也", "文言副词 → 也(亦然→也一样需整词处理, 故此处禁 然; 亦凡等人名除外)", npre="亦|不|人|心", npost="然|菲|辰|凡|舒")
rule("jie",      "皆", "都", "文言范围副词 → 都(皆大欢喜等成语除外; 2026-10-15 补后禁 知——「人尽皆知/天下皆知/众所周知」等「皆知」结构全是成语熟语)", npre="皆", npost="知")
rule("fan",      "凡", "凡是", "文言范围副词 → 凡是(凡事/凡人/凡夫/凡俗等构词除外)", npre="凡|但|是|所|事", npost="是|人|事|例|尔|俗|庸|常|夫|尘|心|此")
rule("you",      "犹", "还", "文言副词 → 还/仍(犹豫/犹如/犹太除外)", npre="犹|如", npost="豫|如|疑|太|存")
rule("bufu",     "不复", "不再", "文言 → 不再")
rule("cunbu",    "存而不论", "暂且搁置不谈", "成语半文不白 → 暂且搁置不谈")
rule("shiyi",    "是以", "因此", "文言连词 → 因此(禁 是故, 免与是故叠用; 前禁 还|而|凡——还是以/而是以/凡是以 里的 是 属前词词素)", npre="还|而|凡", npost="故")

# --- D 组续 2: 2026-10-11 补 而/则/者/何/乃 五类(§4.2a 要求全面覆盖, 原扫描器缺这六类中的五类) ---
# 全部仅登记(new=""), 不自动改——这五类同样高度依赖语境, 由人工逐条判。
# 各规则的 npre/npost 已按 §4.2a 保留列设防; 句读后作承接/转折的「而」用 npre 直接排除。
rule("er",       "而", "", "文言连词; §4.2a: 改 而且/并且/但是/却。保留列(不改): 而且/然而/因而/从而/而已/继而/进而, 对举句式 而是/而不/而非/而在/反而(2026-10-11 补), **句读(，；。：？！、)或破折号之后**作承接/转折的「而」, 及现代固定搭配 因为/凭/随/针对/经由/依据/按照……而(2026-10-11 补 nline 防护)", npre="，|；|。|：|？|！|、|—|且|然|而|已|继|进|反", nline="因为|(?<![以认作视成行])为|凭|随|针对|经由|依据|按照", npost="且|然|此|已|今|后|前|外|来|是|不|非|在|反|言|论")
rule("ze",       "则", "", "文言连词; §4.2a: 改 就/那么/却; 用户 2026-10-10 A 稿——对比句保留、生硬者改「就/却」。保留列: 原则/规则/法则/准则/否则", npre="原|规|法|准|否", npost="是|然|不|要|需|须|会|能|可|有|且|而|为|以|于|在")
rule("zhe",      "者", "", "文言名词化标记; §4.2a: 改 的/的人。保留列: 读者/作者/前者/后者/或者/学者/二者, 及**施事后缀**观察者/参与者/研究者/立法者/讲演者/辩护士等(2026-10-11 补)。注意 npre 列的是「者」的**前一字**(观察者→察, 研究者→究), 施事后缀难枚举, 残余命中由人工剔; 「所X者」为待改模式, 故前字「所」不在排除列", npre="读|作|前|后|或|学|二|三|两|再|察|与|究|法|演|随|持|害|费|产|争|理|治|策|观|参|研|立|讲|辩|说|听|评|论|定|赖|担|判|现|义|拜", npost="的|们")
rule("he",       "何", "", "文言疑问词; §4.2a: 改 什么/哪。保留列: 任何/如何/为何/何况/几何; 「何以/何在/何故/何为」为待改文言式(本页实测「何以成为分水岭」「差别何在」), 故 npost 不收 以|在|故|为", npre="任|如|为|几|奈|无", npost="况|必|妨|曾|尝|去")
rule("nai",      "乃", "", "文言副词/系词; §4.2a: 改 是/就/才。保留列: 乃至", npre="乃|至|况", npost="至|是|尔|可|能|会|须|得|属|为|在|有|无|不|即|便|仍|还|均|皆|都")

GROUPS = {"particle": "A 单音虚词", "verb": "B 口语动词",
          "adv": "C 口语副词/方位/指代", "classical": "D 文言残留"}
# 规则 → 组: 按定义顺序(A 21 / B 12 / C 8 / D 15), 未列名的落在 particle
# 2026-10-11 修正: A 组实为 21 条(原误写 19, 致 --group 分组整体错位);
# D 组补 而/则/者/何/乃 五条后 10→15。
_ORDER = ["particle"] * 21 + ["verb"] * 12 + ["adv"] * 8 + ["classical"] * 15


def group_of(name):
    for r, g in zip(R, _ORDER + ["particle"] * len(R)):
        if r["name"] == name:
            return g
    return "particle"


# ---------------------------------------------------------------- 工具
def build_regex(r):
    pat = ""
    if r.get("req_pre"):
        pat += "(?<=%s)" % r["req_pre"]
    if r.get("npre"):
        pat += "(?<!%s)" % r["npre"]
    pat += re.escape(r["old"])
    if r.get("req_post"):
        pat += "(?=%s)" % r["req_post"]
    if r.get("npost"):
        pat += "(?!%s)" % r["npost"]
    return re.compile(pat)


def sent_before(ln, pos):
    """所在句内、匹配位置之前的文本(用于「先…再」一类句内排除)。"""
    seg = ln[:pos]
    k = max(seg.rfind(c) for c in "。；！？：")
    return seg[k + 1:]


def nline_ok(ln, pos, pat):
    return re.search(pat, sent_before(ln, pos)) is None


def bol_ok(ln, pos):
    """句首/行首判定: 前一非空字符须为句末标点, 或位于行首。"""
    head = ln[:pos].rstrip()
    return head == "" or head[-1] in "。；！？：”」』"


def mask_spans(text):
    spans = []
    for p in MASK_PATTERNS:
        for m in re.finditer(p, text):
            spans.append((m.start(), m.end()))
    return spans


def in_span(pos, spans):
    return any(s <= pos < e for s, e in spans)


# 正文区边界: 首个 `\n---\n` 或首个「## 版权协议」小节标题, 二者取先。
# 2026-10-11 裁定「版权协议段不纳入语言修饰」: 该段是版权法律样板(全站逐字统一,
# 见 MASK_PATTERNS 第 10 项), 其措辞不属表达润色对象。此前只认 `\n---\n`,
# 对缺该分隔符的页面(实测 PVI.2.c 全文 0 个 `---`)整段漏出并被扫描, 报出
# 「教学目的之讲授」等无意义命中; 改用标题级边界后不依赖页面是否带 `---`。
BODY_BOUNDARY = re.compile(r"\n---\n|^##\s*版权协议", re.M)


def body_of(text):
    m = BODY_BOUNDARY.search(text)
    return text[:m.start()] if m else text


# ---------------------------------------------------------------- 扫描
def scan(path, groups=None, top=5, show=True):
    raw = open(path, encoding="utf-8").read()
    body = body_of(raw)
    offset = 0
    lines = body.split("\n")
    spans = mask_spans(body)
    # 行首在全文中的偏移
    offs, acc = [], 0
    for ln in lines:
        offs.append(acc)
        acc += len(ln) + 1

    hits = {}
    for r in R:
        if groups and group_of(r["name"]) not in groups and r["name"] not in groups:
            continue
        rx = build_regex(r)
        items = []
        for li, ln in enumerate(lines, 1):
            if ln.startswith("#"):
                continue
            base = offs[li - 1]
            for m in rx.finditer(ln):
                if in_span(base + m.start(), spans):
                    continue
                if r.get("bol") and not bol_ok(ln, m.start()):
                    continue
                if r.get("nline") and not nline_ok(ln, m.start(), r["nline"]):
                    continue
                if r.get("nbol") and bol_ok(ln, m.start()):
                    continue
                s = max(0, m.start() - 26)
                e = min(len(ln), m.end() + 26)
                items.append((li, ln[s:e], r))
        if items:
            hits[r["name"]] = items

    if show:
        order = sorted(hits.items(), key=lambda kv: -len(kv[1]))
        print("文件: %s | 正文汉字 %d" % (
            path.split("/")[-1], len(re.findall(r"[\u4e00-\u9fff]", body))))
        print("=" * 78)
        for name, items in order:
            r = items[0][2]
            flag = "" if r["new"] else "  [仅登记]"
            print("\n【%s】%s → %s  %s  命中 %d" % (
                group_of(name), r["old"], r["new"] or "—", flag, len(items)))
            print("   判据: %s" % r["note"])
            for li, ctx, _ in items[:top]:
                print("   L%-4d …%s…" % (li, ctx))
        if not hits:
            print("\n未命中任何登记项。")
    return hits


def rhythm(path, top=8, min_sent=4):
    raw = open(path, encoding="utf-8").read()
    body = body_of(raw)
    print("\n" + "=" * 78)
    print("节奏检查(抑扬顿挫): 句长缺少起伏的段落")
    print("=" * 78)
    bad = []
    for li, ln in enumerate(body.split("\n"), 1):
        if ln.startswith("#") or len(ln) < 40:
            continue
        sents = [s for s in re.split(r"[。！？]", ln) if len(s.strip()) >= 8]
        if len(sents) < min_sent:
            continue
        L = [len(s.strip()) for s in sents]
        amp = max(L) - min(L)
        # 连续三句字数差 ≤ 2 视为节拍单调
        mono = sum(1 for k in range(len(L) - 2)
                   if max(L[k:k + 3]) - min(L[k:k + 3]) <= 2)
        if amp <= 8 or mono >= 2:
            bad.append((li, len(sents), amp, mono, L))
    for li, n, amp, mono, L in bad[:top]:
        print("  L%-4d 句数 %d | 最长-最短 %2d | 连续齐整 %d | 句长 %s"
              % (li, n, amp, mono, L))
    if not bad:
        print("  无单调段落。")
    return bad


# ---------------------------------------------------------------- 应用
def apply_rules(path, names, dry=True, list_all=False):
    """dry=True 时只打印计划; 且逐条给出上下文, 供人工判语义符合。

    语义符合是硬要求(用户 2026-09-25 指示): 只有人工逐条看过上下文之后,
    才谈得上「可以应用」。所以 dry 模式默认把每一条都列出来。
    """
    raw = open(path, encoding="utf-8").read()
    body = body_of(raw)
    lines = body.split("\n")
    sel = [r for r in R if (not names or r["name"] in names) and r["new"]]
    total = 0
    for r in sel:
        body_now = "\n".join(lines)
        spans = mask_spans(body_now)
        offs, acc = [], 0
        for ln in lines:
            offs.append(acc)
            acc += len(ln) + 1
        rx = build_regex(r)
        n = 0
        details = []

        def sub(m, li=0):
            nonlocal n
            if in_span(offs[li] + m.start(), spans):
                return m.group(0)
            if r.get("bol") and not bol_ok(lines[li], m.start()):
                return m.group(0)
            if r.get("nline") and not nline_ok(lines[li], m.start(), r["nline"]):
                return m.group(0)
            if r.get("nbol") and bol_ok(lines[li], m.start()):
                return m.group(0)
            nonlocal details
            if dry:
                ln_now = lines[li]
                s = max(0, m.start() - 26)
                e = min(len(ln_now), m.end() + 26)
                details.append((li + 1, ln_now[s:e]))
            n += 1
            return r["new"]

        for li, ln in enumerate(lines):
            if ln.startswith("#"):
                continue
            lines[li] = rx.sub(lambda m, li=li: sub(m, li), ln)
        if n:
            total += n
            print("  %-8s %s \u2192 %s  \u00d7%d" % (r["name"], r["old"], r["new"], n))
            if dry:
                lim = len(details) if list_all else 40
                print("      【语义符合】以下 %d 条须逐条判读, 读完再决定应用——"
                      % len(details))
                for k, (li, ctx) in enumerate(details[:lim], 1):
                    print("       %2d. L%-4d …%s…" % (k, li, ctx))
                if len(details) > lim:
                    print("       … 其余 %d 条同上, 用 --list-all 全列" % (len(details) - lim))
    out = "\n".join(lines) + raw[len(body_of(raw)):]
    if not dry:
        open(path, "w", encoding="utf-8").write(out)
        print("已写入: %s（共 %d 处）" % (path, total))
    else:
        print("dry-run: 共 %d 处（未写入）" % total)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--group", default="")
    ap.add_argument("--top", type=int, default=5)
    ap.add_argument("--rhythm", action="store_true")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--rules", default="")
    ap.add_argument("--list-all", action="store_true", help="dry-run 时列出全部条目")
    a = ap.parse_args()
    if a.apply:
        names = [x for x in a.rules.split(",") if x]
        apply_rules(a.file, names, dry=a.dry, list_all=a.list_all)
        return
    if not a.rhythm:
        scan(a.file, groups=[g for g in a.group.split(",") if g], top=a.top)
    if a.rhythm or a.group == "rhythm":
        rhythm(a.file)


if __name__ == "__main__":
    main()
