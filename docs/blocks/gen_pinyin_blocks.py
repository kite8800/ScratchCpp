# -*- coding: utf-8 -*-
"""
生成 pinyin_blocks.json —— 拼音输入法积木（纯配置层，不改 schema）

规则来源：pinyin 方案规划
  · 标点 / 符号：两个置顶分类，直接插光标处，方便在 printf("...") 里补中文标点
  · 单字：分类 = 声母（22 个，含零声母），子分类 = 韵母（不带调），label 带调数字 "八(ba1)"
          子分类内按常用度降序排列，高频字靠前
  · 词组：分类 = 词长，子分类 = 常用/其他，label 连写带调 "你好(ni3hao3)"
  · 整句：单独分类，子分类 = 输出/注释，mode = line，code 自带引号分号

数据源：
  · 单字底表：GB2312 一级汉字（3755）
  · 拼音：pypinyin（Style.TONE3，轻声记 5）
  · 词组：jieba 内置词典 dict.txt 按词频取高频词

用法：python gen_pinyin_blocks.py
输出：同目录 pinyin_blocks.json（紧凑 JSON，无缩进）
"""
import json
import os
import re
import sys

from pypinyin import pinyin, Style

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "pinyin_blocks.json")

# ---------------------------------------------------------------- 声母/韵母表

INITIALS = ["zh", "ch", "sh", "b", "p", "m", "f", "d", "t", "n", "l",
            "g", "k", "h", "j", "q", "x", "r", "z", "c", "s"]

# 传统声母表顺序：零声母 → b p m f d t n l g k h j q x zh ch sh r z c s
INITIAL_ORDER = ["", "b", "p", "m", "f", "d", "t", "n", "l", "g", "k", "h",
                 "j", "q", "x", "zh", "ch", "sh", "r", "z", "c", "s"]

# 韵母显示顺序（按韵母表：a o e i u ü 单韵母 → 复韵母 → 鼻韵母 → i/u/ü 介音组）
FINAL_ORDER = [
    "a", "o", "e", "i", "u", "ü", "er",
    "ai", "ei", "ao", "ou", "an", "en", "ang", "eng", "ong",
    "ia", "ie", "iao", "iu", "ian", "in", "iang", "ing", "iong", "io",
    "ua", "uo", "uai", "ui", "uan", "un", "uang", "ueng",
    "ue", "üe", "üan", "ün",
]
FINAL_SEQ = {f: i for i, f in enumerate(FINAL_ORDER)}

# 内部按 v 归组（ASCII 好处理），渲染出来的子分类名用 ü，与 label 拼写一致
FINAL_DISPLAY = {"v": "ü", "ve": "üe", "van": "üan", "vn": "ün"}

# y/w 拼写还原成真正的韵母（声调另存）
YW = {
    "yi": "i", "yin": "in", "ying": "ing", "ya": "ia", "yao": "iao",
    "ye": "ie", "you": "iu", "yan": "ian", "yang": "iang", "yong": "iong",
    "yo": "io", "yu": "v", "yue": "ve", "yuan": "van", "yun": "vn",
    "wu": "u", "wa": "ua", "wo": "uo", "wai": "uai", "wei": "ui",
    "wan": "uan", "wen": "un", "wang": "uang", "weng": "ueng",
}

TONE3 = re.compile(r"^[a-z]+[1-5]$")


def split_syl(syl):
    """'zhong' -> ('zh','ong')；'yue' -> ('','ve')；'ju' -> ('j','u')"""
    for ini in INITIALS:
        if syl.startswith(ini):
            return ini, syl[len(ini):]
    return "", YW.get(syl, syl)


# ---------------------------------------------------------------- 常用多音字
# 只收真正常见的多音字（每读音一条积木），避免 pypinyin 生僻读音噪声。
# 生成时会逐条校验：列出的音节必须出现在 pypinyin 的 heteronym 结果里。
POLY = {
    "行": ["xing2", "hang2"], "长": ["chang2", "zhang3"], "重": ["zhong4", "chong2"],
    "的": ["de5", "di2"], "了": ["le5", "liao3"], "乐": ["le4", "yue4"],
    "好": ["hao3", "hao4"], "发": ["fa1", "fa4"], "干": ["gan4", "gan1"],
    "还": ["hai2", "huan2"], "会": ["hui4", "kuai4"], "几": ["ji3", "ji1"],
    "假": ["jia3", "jia4"], "间": ["jian1", "jian4"], "教": ["jiao4", "jiao1"],
    "结": ["jie2", "jie1"], "觉": ["jue2", "jiao4"], "空": ["kong1", "kong4"],
    "落": ["luo4", "la4"], "没": ["mei2", "mo4"], "难": ["nan2", "nan4"],
    "便": ["bian4", "pian2"], "差": ["cha1", "chai1"], "朝": ["chao2", "zhao1"],
    "车": ["che1", "ju1"], "称": ["cheng1", "chen4"], "处": ["chu4", "chu3"],
    "传": ["chuan2", "zhuan4"], "大": ["da4", "dai4"], "当": ["dang1", "dang4"],
    "倒": ["dao3", "dao4"], "得": ["de2", "de5"], "地": ["di4", "de5"],
    "调": ["diao4", "tiao2"], "都": ["dou1", "du1"], "度": ["du4", "duo2"],
    "分": ["fen1", "fen4"], "更": ["geng4", "geng1"], "给": ["gei3", "ji3"],
    "和": ["he2", "huo4"], "划": ["hua2", "hua4"], "奇": ["qi2", "ji1"],
    "系": ["xi4", "ji4"], "相": ["xiang1", "xiang4"], "省": ["sheng3", "xing3"],
    "数": ["shu4", "shu3"], "说": ["shuo1", "shui4"], "似": ["si4", "shi4"],
    "提": ["ti2", "di1"], "挑": ["tiao1", "tiao3"], "为": ["wei4", "wei2"],
    "兴": ["xing4", "xing1"], "血": ["xue4", "xie3"], "要": ["yao4", "yao1"],
    "应": ["ying1", "ying4"], "与": ["yu3", "yu4"], "载": ["zai4", "zai3"],
    "曾": ["ceng2", "zeng1"], "占": ["zhan4", "zhan1"], "正": ["zheng4", "zheng1"],
    "只": ["zhi3", "zhi1"], "中": ["zhong1", "zhong4"], "种": ["zhong3", "zhong4"],
    "转": ["zhuan3", "zhuan4"], "着": ["zhe5", "zhao2"], "少": ["shao3", "shao4"],
    "量": ["liang4", "liang2"], "强": ["qiang2", "jiang4"], "背": ["bei4", "bei1"],
    "奔": ["ben1", "ben4"], "藏": ["cang2", "zang4"], "场": ["chang3", "chang2"],
    "盛": ["sheng4", "cheng2"], "冲": ["chong1", "chong4"], "臭": ["chou4", "xiu4"],
    "创": ["chuang4", "chuang1"], "答": ["da2", "da1"], "待": ["dai4", "dai1"],
    "弹": ["dan4", "tan2"], "斗": ["dou4", "dou3"], "读": ["du2", "dou4"],
    "恶": ["e4", "wu4"], "缝": ["feng2", "feng4"], "供": ["gong1", "gong4"],
    "骨": ["gu3", "gu1"], "冠": ["guan1", "guan4"], "号": ["hao4", "hao2"],
    "喝": ["he1", "he4"], "横": ["heng2", "heng4"], "华": ["hua2", "hua4"],
    "混": ["hun4", "hun2"], "将": ["jiang1", "jiang4"], "降": ["jiang4", "xiang2"],
    "校": ["xiao4", "jiao4"], "禁": ["jin4", "jin1"], "尽": ["jin3", "jin4"],
    "卷": ["juan3", "juan4"], "看": ["kan4", "kan1"], "壳": ["ke2", "qiao4"],
    "露": ["lu4", "lou4"], "率": ["lv4", "shuai4"], "埋": ["mai2", "man2"],
    "闷": ["men4", "men1"], "蒙": ["meng2", "meng1"], "秘": ["mi4", "bi4"],
    "模": ["mo2", "mu2"], "磨": ["mo2", "mo4"], "哪": ["na3", "na5"],
    "宁": ["ning2", "ning4"], "弄": ["nong4", "long4"], "铺": ["pu1", "pu4"],
    "漂": ["piao4", "piao1"], "片": ["pian4", "pian1"], "曲": ["qu1", "qu3"],
    "散": ["san4", "san3"], "扫": ["sao3", "sao4"], "色": ["se4", "shai3"],
    "塞": ["sai1", "se4"], "上": ["shang4", "shang3"], "舍": ["she4", "she3"],
    "石": ["shi2", "dan4"], "属": ["shu3", "zhu3"], "缩": ["suo1", "su4"],
    "吐": ["tu3", "tu4"], "瓦": ["wa3", "wa4"], "尾": ["wei3", "yi3"],
    "吓": ["xia4", "he4"], "鲜": ["xian1", "xian3"], "削": ["xue1", "xiao1"],
    "旋": ["xuan2", "xuan4"], "压": ["ya1", "ya4"], "燕": ["yan4", "yan1"],
    "叶": ["ye4", "xie2"], "晕": ["yun1", "yun4"], "扎": ["zha1", "za1"],
    "炸": ["zha4", "zha2"], "择": ["ze2", "zhai2"], "涨": ["zhang3", "zhang4"],
    "钻": ["zuan1", "zuan4"], "轴": ["zhou2", "zhou4"],
}

# ---------------------------------------------------------------- 数据源

def gb_level1():
    """GB2312 一级汉字 3755 个（0xB0A1–0xD7F9）"""
    out = []
    for hi in range(0xB0, 0xD8):
        last = 0xF9 if hi == 0xD7 else 0xFE
        for lo in range(0xA1, last + 1):
            try:
                ch = bytes([hi, lo]).decode("gb2312")
            except UnicodeDecodeError:
                continue
            if "\u4e00" <= ch <= "\u9fff":
                out.append(ch)
    return out


def pinyin_readings(ch):
    """返回该字的候选带调音节（数字标调），优先使用人工多音字表"""
    res = pinyin(ch, style=Style.TONE3, heteronym=True,
                 neutral_tone_with_five=True)
    pool = res[0] if res else []
    if ch in POLY:
        picked = []
        for syl in POLY[ch]:
            if syl in pool:
                picked.append(syl)
            else:
                warn.append("多音字音节未通过 pypinyin 校验: %s %s" % (ch, syl))
        return picked or pool[:1]
    return pool[:1]


def word_pinyin(word):
    """词组拼音：连写、带调数字、ü 写作 ü（如 你好 → ni3hao3）"""
    syls = pinyin(word, style=Style.TONE3, neutral_tone_with_five=True,
                  errors=lambda s: ["?"])
    parts = []
    for s in syls:
        s = s[0]
        if not TONE3.match(s):
            return None
        parts.append(s[:-1].replace("v", "ü") + s[-1])
    # 「一」「不」按词典调标注（pypinyin 默认按变调给出 一→yi2/yi4、不→bu2）
    if word[:1] == "一" and parts and parts[0].startswith("yi"):
        parts[0] = "yi1"
    elif word[:1] == "不" and parts and parts[0].startswith("bu"):
        parts[0] = "bu4"
    return "".join(parts)


def jieba_words():
    """从 jieba dict.txt 取词频表（含单字）与词性表"""
    try:
        import jieba
    except ImportError:
        return {}, {}
    path = os.path.join(os.path.dirname(jieba.__file__), "dict.txt")
    if not os.path.exists(path):
        return {}, {}
    freq, pos = {}, {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if len(parts) < 2:
                continue
            w, fr = parts[0], int(parts[1])
            if not all("\u4e00" <= c <= "\u9fff" for c in w):
                continue
            freq[w] = fr
            if len(parts) >= 3:
                pos[w] = parts[2]
    return freq, pos


_DICT = None


def word_dict():
    global _DICT
    if _DICT is None:
        _DICT = jieba_words()
    return _DICT


def freq_table():
    return word_dict()[0]


warn = []

# ---------------------------------------------------------------- 积木构造

def mk(char_or_word, syl=None, kind="char"):
    """构造单字/词组积木（label 内不加空格）"""
    if kind == "char":
        label_py = syl.rstrip("12345").replace("v", "ü") + syl[-1]
        return {
            "id": "zh-%s-%s" % (syl, char_or_word),
            "icon": "quote-left",
            "label": "%s(%s)" % (char_or_word, label_py),
            "code": char_or_word,
            "mode": "exp",
        }
    py = syl
    return {
        "id": "zh-word-%s" % char_or_word,
        "icon": "quote-left",
        "label": "%s(%s)" % (char_or_word, py),
        "code": char_or_word,
        "mode": "exp",
    }


# ---------------------------------------------------------------- 标点 / 符号
# 置顶分组，直接插到光标处（exp），方便在 printf("...") 里补中文标点与符号

PUNCT = [
    ("none", [
        ("，", "逗号"), ("。", "句号"), ("、", "顿号"), ("？", "问号"),
        ("！", "叹号"), ("：", "冒号"), ("；", "分号"), ("“”", "双引号"),
        ("‘’", "单引号"), ("（）", "圆括号"), ("《》", "书名号"),
    ]),
    ("其他", [
        ("……", "省略号"), ("——", "破折号"), ("·", "间隔号"), ("～", "波浪号"),
        ("【】", "方括号"), ("「」", "直角引号"), ("『』", "双直角引号"),
        ("〈〉", "尖括号"), ("〔〕", "六角括号"), ("（", "左括号"), ("）", "右括号"),
        ("／", "斜杠"), ("＼", "反斜杠"), ("＂", "全角双引号"),
    ]),
]

SYMBOL = [
    ("none", [
        ("＋", "加号"), ("－", "减号"), ("×", "乘号"), ("÷", "除号"),
        ("＝", "等号"), ("≠", "不等号"), ("≈", "约等号"), ("≤", "小于等于"),
        ("≥", "大于等于"), ("±", "正负号"), ("％", "百分号"), ("‰", "千分号"),
        ("∞", "无穷"), ("π", "圆周率"),
    ]),
    ("常用", [
        ("℃", "摄氏度"), ("°", "度"), ("㎡", "平方米"), ("㎞", "千米"),
        ("￥", "人民币"), ("＄", "美元"), ("№", "编号"), ("§", "章节号"),
        ("①", "圈1"), ("②", "圈2"), ("③", "圈3"), ("④", "圈4"), ("⑤", "圈5"),
    ]),
    ("特殊", [
        ("☆", "空心星"), ("★", "实心星"), ("♥", "心形"), ("♡", "空心心形"),
        ("✓", "对勾"), ("✗", "叉号"), ("←", "左箭头"), ("→", "右箭头"),
        ("↑", "上箭头"), ("↓", "下箭头"), ("※", "注意号"), ("√", "根号"),
        ("©", "版权"), ("®", "注册商标"), ("™", "商标"),
    ]),
]


def build_punct_symbol():
    """标点 / 符号两个置顶分类"""
    plan = [
        ("cat-zh-punct", "标点", "font", "zh-punct", PUNCT),
        ("cat-zh-sym", "符号", "calculator", "zh-sym", SYMBOL),
    ]
    cats = []
    for cid, name, icon, prefix, groups in plan:
        subs = {"none": [], "c": [], "cpp": []}
        seen, idx = set(), 1
        for sub, items in groups:
            subs.setdefault(sub, [])
            for code, cname in items:
                if code in seen:
                    continue
                seen.add(code)
                subs[sub].append({
                    "id": "%s-%03d" % (prefix, idx),
                    "icon": "quote-left",
                    "label": "%s(%s)" % (code, cname),
                    "code": code,
                    "mode": "exp",
                })
                idx += 1
        cats.append({"id": cid, "category": name, "icon": icon,
                     "collapsed": False, "subgroups": subs})
    return cats


def build_single_chars():
    """单字：声母分类 × 韵母子分类；子分类内按常用度降序（高频字靠前）"""
    fr = freq_table()
    groups = {}      # initial -> {final: [ (sortkey, block) ] }
    total = 0
    for ch in gb_level1():
        for syl in pinyin_readings(ch):
            if not TONE3.match(syl):
                continue
            base, tone = syl[:-1], syl[-1]
            ini, fin = split_syl(base)
            if not fin or not re.match(r"^[a-z]+$", fin):
                continue
            # 排序键：常用度（高频在前）→ 声调 → 汉字
            key = (-fr.get(ch, 0), int(tone), ch)
            groups.setdefault(ini, {}).setdefault(fin, []).append(
                (key, mk(ch, syl)))
            total += 1

    cats = []
    for ini in INITIAL_ORDER:
        if ini not in groups:
            continue
        subs = {"none": [], "c": [], "cpp": []}
        finals = sorted(groups[ini].keys(),
                        key=lambda f: (FINAL_SEQ.get(FINAL_DISPLAY.get(f, f), 999), f))
        for fin in finals:
            items = sorted(groups[ini][fin], key=lambda x: x[0])
            subs[FINAL_DISPLAY.get(fin, fin)] = [b for _, b in items]
        cats.append({
            "id": "cat-zh-%s" % (ini if ini else "ling"),
            "category": "零声母" if ini == "" else "声母 %s" % ini.upper(),
            "icon": "font",
            "collapsed": True,
            "subgroups": subs,
        })
    return cats, total


# ---------------------------------------------------------------- 词组

WORD_PLAN = [
    # 分类 id, 分类名, 词长, 词频下限, [(子分类名, 条数, 筛选)]
    ("cat-zh-word2", "双字词", 2, 150,
     [("常用", 1500, None), ("其他", 1100, None)]),
    ("cat-zh-word3", "三字词", 3, 120,
     [("常用", 220, None), ("其他", 400, None)]),
    # 四字词：常用位放成语（更适合中文输出/作文），其他位放非成语四字词
    ("cat-zh-word4", "四字词", 4, 60,
     [("成语", 600, "idiom"), ("其他", 300, "plain")]),
]

# 三字及以上过滤专有名词（地名/人名/机构名）与纯数字词，保证「常用词汇」成色
NAME_POS = {"ns", "nr", "nrfg", "nrt", "nz", "nt"}
NUM_CHARS = set("零一二三四五六七八九十百千万亿两第年月日号点半几多")


def numeric_only(w):
    return all(c in NUM_CHARS for c in w)


def build_words(base_set):
    freq, pos = word_dict()
    if not freq:
        warn.append("未找到 jieba 词表，词组分类为空")
        return []
    cats = []
    for cid, name, length, floor, buckets in WORD_PLAN:
        cands = []
        for w, fr in freq.items():
            if len(w) != length or fr < floor:
                continue
            if not all(c in base_set for c in w):
                continue
            if length >= 3 and (pos.get(w) in NAME_POS or numeric_only(w)):
                continue
            cands.append((fr, w))
        cands.sort(reverse=True)

        subs = {"none": [], "c": [], "cpp": []}
        used = set()
        for bucket, limit, mode in buckets:
            subs.setdefault(bucket, [])
            for _, w in cands:
                if len(subs[bucket]) >= limit:
                    break
                if w in used:
                    continue
                if mode == "idiom" and pos.get(w) != "i":
                    continue
                if mode == "plain" and pos.get(w) == "i":
                    continue
                py = word_pinyin(w)
                if not py:
                    continue
                used.add(w)
                subs[bucket].append(mk(w, py, "word"))
        if not any(subs[b] for b, _, _ in buckets):
            continue
        cats.append({"id": cid, "category": name, "icon": "font",
                     "collapsed": True, "subgroups": subs})
    return cats


# ---------------------------------------------------------------- 整句

SENT_OUT = [
    "你好，世界！", "你好！", "欢迎学习编程！", "欢迎来到编程世界！", "让我们一起学习吧！",
    "我喜欢编程。", "我爱中国。", "祝你好运！", "早上好！", "晚上好！",
    "谢谢！", "再见！", "太棒了！", "继续加油！", "恭喜你答对了！",
    "答错了，再试一次。", "你赢了！", "游戏结束！", "开始游戏！", "运行成功！",
    "程序开始运行", "程序结束", "正在计算……", "计算完成。", "请稍等……",
    "数据已保存。", "文件读取失败。", "请检查输入是否正确。", "请认真检查代码。",
    "答案是正确的。", "答案不正确，请再想想。", "这是一段中文输出。",
    "五星红旗迎风飘扬。", "五星红旗，我为你自豪。", "红军不怕远征难。",
    "星星之火，可以燎原。", "为中华之崛起而读书。", "长征精神永放光芒。",
    "少年强则国强。", "好好学习，天天向上。", "革命精神代代相传。",
    "不忘初心，牢记使命。", "雄关漫道真如铁。", "而今迈步从头越。",
    "数风流人物，还看今朝。", "天行健，君子以自强不息。", "读书破万卷，下笔如有神。",
    "团结就是力量。", "一分耕耘，一分收获。", "失败是成功之母。", "有志者事竟成。",
    "春天的花开得真美。", "今天的天气真好。", "我们一起去跑步吧！",
    "这本书很有意思。", "今天的任务是画出五角星。", "我完成了今天的练习。",
    "请继续努力！", "放学了，明天见！",
]

SENT_PROMPT = [
    "请输入一个整数：", "请输入两个整数：", "请输入第一个数：", "请输入第二个数：",
    "请输入你的名字：", "请输入一个分数：", "请输入一个字符：", "请输入圆的半径：",
    "请输入三角形的底和高：", "请输入成绩：", "请输入数组的长度：", "请输入运算符：",
    "请输入年份：", "请输入身高（厘米）：", "请输入体重（千克）：", "请输入密码：",
    "请输入要查找的数：", "请输入一句中文：", "请按任意键继续……",
]

# 含 % 转换符的自动补 ", x"；不含的按纯文本输出，避免参数不匹配
SENT_FORMAT = [
    "结果是：%d", "两数之和是：%d", "两数之差是：%d", "两数之积是：%d", "两数之商是：%d",
    "平均分是：%.1f", "最大值是：%d", "最小值是：%d", "较大数是：%d", "较小数是：%d",
    "圆的面积是：%.2f", "圆的周长是：%.2f", "三角形面积是：%.2f", "面积是：%.2f",
    "体积是：%.2f", "速度是：%.2f 米每秒", "温度是：%.1f 摄氏度", "平均身高是：%.1f 厘米",
    "总分是：%d 分", "得分：%d", "生命值：%d", "第 %d 关", "当前值为：%d",
    "倒计时：%d", "姓名：%s", "年龄：%d 岁", "学号：%d", "你输入的数是：%d",
    "%d 是偶数。", "%d 是奇数。", "%d 是素数。", "%d 不是素数。", "%d 的阶乘是：%d",
    "阶乘结果是：%d", "第 %d 次循环", "第 %d 项是：%d", "一共 %d 个字符",
    "共有 %d 名学生", "用时 %d 秒", "剩余 %d 次机会", "%d 年 %d 月 %d 日",
    "排序后的数组是：", "斐波那契数列：", "能被 3 整除。", "不能整除。", "合数是：%d",
]

SENT_COMMENT = [
    "// 你好", "// 程序开始", "// 程序结束", "// 主函数", "// 头文件",
    "// 定义变量", "// 初始化", "// 输入部分", "// 输出部分", "// 计算部分",
    "// 计算两个数的和", "// 计算两个数的差", "// 计算平均值", "// 求最大值", "// 求最小值",
    "// 判断是否为偶数", "// 判断是否为素数", "// 循环遍历数组", "// 冒泡排序", "// 交换两个数",
    "// 计数器加一", "// 返回结果", "// 如果条件成立", "// 否则", "// 结束循环",
    "// 读入数据", "// 输出结果", "// 注意：这里需要检查输入", "// 待补充", "// 测试用例",
    "// 一分钟等于六十秒", "// 中文注释示例", "// 星星之火，可以燎原", "// 长征第一题",
    "// 统计字符个数", "// 保留两位小数", "// 数组下标从 0 开始", "// 递归求阶乘",
    "// 声明数组", "// 初始化数组", "// 遍历每一个元素", "// 累加求和", "// 统计个数",
    "// 判断闰年", "// 求最大公约数", "// 求最小公倍数", "// 转换进制", "// 字符串比较",
    "// 递归出口", "// 结构体定义", "// 指针示例", "// 文件操作", "// 宏定义",
    "// 全局变量", "// 局部变量", "// 函数声明", "// 函数定义", "// 打印分隔线",
    "// 清空屏幕", "// 暂停程序", "// 输入检查：防止非法字符", "// 边界条件", "// 优化：减少循环次数",
]


def sent_block(code, icon, idx):
    return {"id": "zh-sent-%03d" % idx, "icon": icon, "label": code,
            "code": code, "mode": "line"}


def build_sentences():
    outs, seen = [], set()
    lines = []
    for s in SENT_OUT:
        lines.append(('printf("%s\\n");' % s, "print"))
    for s in SENT_PROMPT:
        lines.append(('printf("%s");' % s, "print"))
    for s in SENT_FORMAT:
        if "%" in s:
            lines.append(('printf("%s\\n", x);' % s, "print"))
        else:
            lines.append(('printf("%s\\n");' % s, "print"))

    idx = 1
    for code, icon in lines:
        label = code.split("\n")[0]
        if label in seen:
            continue
        seen.add(label)
        outs.append(sent_block(code, icon, idx))
        idx += 1

    cmts = []
    for c in SENT_COMMENT:
        if c in seen:
            continue
        seen.add(c)
        cmts.append(sent_block(c, "quote-left", idx))
        idx += 1

    return [{
        "id": "cat-zh-sent", "category": "中文整句", "icon": "terminal",
        "collapsed": True,
        "subgroups": {"none": [], "c": [], "cpp": [],
                      "输出": outs, "注释": cmts},
    }]


# ---------------------------------------------------------------- 自检

CAT_ICONS = {"cube", "folder", "database", "code", "code-branch", "terminal",
             "calculator", "font", "file-import", "star", "bolt", "tools"}
BLK_ICONS = {
    "hashtag", "list", "equals", "plus", "minus", "times", "divide", "percent",
    "play", "file-signature", "bolt", "sign-out-alt", "stop", "forward",
    "arrow-up", "arrow-down", "arrow-right", "location-arrow", "cubes", "link",
    "square-root-alt", "circle", "wave-square", "chart-line", "absolute",
    "superscript", "globe", "exclamation-triangle", "quote-left",
    "ruler-horizontal", "balance-scale", "search", "cut", "exchange-alt",
    "print", "keyboard", "code", "code-branch", "database", "terminal",
    "calculator", "font", "file-import", "folder", "star", "tools", "cube",
}


def check(data):
    errs = []
    assert isinstance(data, list) and data, "顶层必须是非空数组"
    ids, labels = set(), {}
    for c in data:
        for k in ("id", "category", "icon", "collapsed", "subgroups"):
            if k not in c:
                errs.append("分类缺字段 %s: %s" % (k, c.get("id")))
        if c["id"] in ids:
            errs.append("分类 id 重复: %s" % c["id"])
        ids.add(c["id"])
        if c["icon"] not in CAT_ICONS:
            errs.append("分类 icon 非法: %s" % c["icon"])
        if not isinstance(c["collapsed"], bool):
            errs.append("collapsed 非布尔: %s" % c["id"])
        sg = c["subgroups"]
        for k in ("none", "c", "cpp"):
            if k not in sg or not isinstance(sg[k], list):
                errs.append("subgroups 缺 %s: %s" % (k, c["id"]))
        for sub, blocks in sg.items():
            if not isinstance(blocks, list):
                errs.append("子分类非数组: %s/%s" % (c["id"], sub))
                continue
            for b in blocks:
                for k in ("id", "icon", "label", "code", "mode"):
                    if k not in b:
                        errs.append("积木缺字段 %s: %s" % (k, b))
                if b["id"] in ids:
                    errs.append("积木 id 重复: %s" % b["id"])
                ids.add(b["id"])
                if b["mode"] not in ("line", "exp"):
                    errs.append("mode 非法: %s" % b["id"])
                if b["icon"] not in BLK_ICONS:
                    errs.append("积木 icon 非法: %s -> %s" % (b["id"], b["icon"]))
                key = (c["id"], sub, b["label"])
                if key in labels:
                    errs.append("同子分类 label 重复: %s" % (b["label"],))
                labels[key] = b["id"]
    return errs


# ---------------------------------------------------------------- main

def main():
    base = gb_level1()
    base_set = set(base)
    lead_cats = build_punct_symbol()
    char_cats, n_char = build_single_chars()
    word_cats = build_words(base_set)
    sent_cats = build_sentences()
    data = lead_cats + char_cats + word_cats + sent_cats

    errs = check(data)
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    json.loads(blob)  # JSON.parse 等价校验

    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(blob)

    def cnt(cats):
        return sum(len(bs) for c in cats for bs in c["subgroups"].values())

    n_block = cnt(data)
    print("分类数        : %d（标点符号 %d / 单字 %d / 词组 %d / 整句 %d）"
          % (len(data), len(lead_cats), len(char_cats), len(word_cats), len(sent_cats)))
    print("积木总数      : %d（标点符号 %d / 单字 %d / 词组 %d / 整句 %d）"
          % (n_block, cnt(lead_cats), n_char, cnt(word_cats), cnt(sent_cats)))
    print("唯一 id 数    : %d" % len({b["id"] for c in data
                                     for bs in c["subgroups"].values() for b in bs}))
    print("文件大小      : %.1f KB" % (len(blob.encode("utf-8")) / 1024))
    print("localStorage  : 约 %.1f MB（UTF-16 估算）"
          % (len(blob) * 2 / 1024 / 1024))
    print("自检          : %s" % ("通过" if not errs else "发现 %d 个问题" % len(errs)))
    for e in errs[:20]:
        print("  ✗", e)
    for w in warn[:20]:
        print("  ! ", w)
    return 0 if not errs else 1


if __name__ == "__main__":
    sys.exit(main())
