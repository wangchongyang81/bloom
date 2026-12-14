# Names, forms, romanization

Locked. `tools/names.py` fails any string not in this file. Nothing
here is advisory.

## Romanization
Hanyu Pinyin. No tone marks in prose. Narrative order is
surname-then-given. Given-then-surname only in formal address, and
only from Xiao He, who is the only one who does it.

## People
canonical | CJK | permitted short forms | first use

Cheng Yu      | 程宇     | Yu (Yi Ran, only when dark); Big Brain (Ah Rou, ch19-22) | ch1
Yi Ran        | 肖依然   | Ran (Cheng Yu, only when calm)                           | ch1
Jia Bao       | 文嘉宝   | Yu-ge (of Cheng Yu); sweet (Lian Hua, 2/ch max)          | ch2
Lian Hua      | 莲华     | —                                                        | ch5
Mo Li         | 茉莉     | —                                                        | ch5
Alice         | 林爱丽丝 | — (host ID, ch15 once)                                   | ch15
Xiao He       | 肖和     | —                                                        | ch30
Xiao Yi Xing  | 肖亦星   | Xing (Yi Ran, ch36 only, once)                           | ch14 (name) / ch15 (speaker)
Ah Feng       | 阿峰     | ge (Ah Rou only)                                         | ch17
Ah Rou        | 阿柔     | —                                                        | ch17
Caesar        | 凯撒     | —                                                        | ch21
Baelor        | 贝勒     | — (once, ch21)                                           | ch21
Cerebus       | 刻耳柏   | —                                                        | ch16 (first) / ch20 (body)
STYX          | 斯堤克斯 | — (a filename until ch15)                                | ch14
OM            | 奥姆     | "the organisation" in dialogue only                      | ch15 (as org) / ch40 (named)
Xu Fu         | 徐福     | —                                                        | ch29
Cheng Zhu     | 程祖     | —                                                        | ch38
Cheng Han     | 程翰     | —                                                        | ch38
Bai He        | 白荷     | —                                                        | ch24
Lian Wu       | 莲梧     | —                                                        | ch24

## Minor cast (all dead by ch22)
canonical | CJK | first use
Su Min    | 苏敏 | ch2   (the Arc 1 saboteur)
Wei Dong  | 魏东 | ch3   (Arc 2 mutineer)
Du Lan    | 杜兰 | ch2   (water count)
Kang Rui  | 康睿 | ch2   (the one who can drive)
Shen Bo   | 沈博 | ch6   (stage 4 liver cancer)
Tan Wei   | 谭伟 | ch7   (SL scout runner)
Zhong Pei | 钟培 | ch8   (SL vice-president, Arc 6 mastermind)
Guo Ting  | 郭霆 | ch8   (SL president, Mo Li's lover)
Beatrice  | 比阿特丽斯 | ch16
Calico    | 卡利可 | ch16

## Places and factions
Hangzhou | 杭州 | Ningbo | 宁波 | Shanghai | 上海 | Yunnan | 云南 | Kun Lun | 昆仑

University city is NINGBO (`_facts.md` R3). Hangzhou stays legal
but is not the campus.
The Bund | 外滩号 | Solaris | 索拉里斯 | OM | 奥姆组织

## Forbidden strings
Yiran, Yi-Ran, ChengYu, Cheng-Yu, JiaBao, LianHua, Moli, Mo-Li,
AhFeng, AhRou, Ba-elor, Cerebrus, Cerberus, Styx (lowercase),
Original (as a name), Omega, SecretOrg, 依兰, 亦燃, Ning.

`Alice Lin` stands as written. `Alice` alone never does.

## Form rules
1. No titles in narrative. "the doctor" is dialogue only.
2. Places never shortened. "the city" is fine.
3. "Ran" only when Cheng Yu is calm. If he is frightened he says
   "Yi Ran" in full.
4. "Big Brain" starts at ch19 and dies at ch22. Never returns.
5. "ge" is Ah Rou to Ah Feng, whole book, no exceptions.
6. Lian Hua's "sweet" is capped at two per chapter and never in
   front of her mother.
7. No character is named before their first-use column.
8. OM is "the organisation" in dialogue from ch9 and is not named
   until ch40.
9. STYX is a filename string until ch15. In ch14 it is bare
   `STYX` with no article and no title case change.

## Registered exceptions
- ch1: Yi Ran is a photograph. Her name is spoken and not
  addressed. Permitted.
- ch6: Mo Li says "Shen Bo" once, plainly. Permitted.
- ch21: Caesar says all five Survivor names and Baelor once.
- ch36: Yi Ran says "Xing" once. Permitted and not repeated.

## Notes
- Rule 9 and the STYX first-use column are the two most likely to
  be broken by a draft. `names.py` treats ch14's `STYX` as legal
  and any earlier instance as a fail.
- `Cerebrus` and `Cerberus` both fail. `Cerebus` is the only form.
- Minor bios live in `bible/cast-index.md`. Names live here and
  nowhere else.