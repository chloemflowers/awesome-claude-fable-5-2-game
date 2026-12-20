# AI 视频生成提示词

> Sora、Seedance、可灵、Veo 等视频提示词与案例

原始仓库合集 · 共 6 个

---

### awesome_sora2_prompt

> 原始仓库：[xianyu110/awesome_sora2_prompt](https://github.com/xianyu110/awesome_sora2_prompt) · 本总库已去除装饰性徽章并统一排版，提示词内容保留原样。

> 精选的 OpenAI Sora 和 Sora 2 视频生成模型高质量提示词集合，包含深度分析和提示词工程实战指南。

> 视觉预研参考：[GPT Image 2](https://gptimage2.asia/) 可用于生成/编辑 Sora 分镜关键帧、角色设定图、封面和营销视觉素材。

## 📖 目录

- [Sora 是什么?](#sora-是什么)
- [核心原则](#核心原则)
- [提示词集合](#提示词集合)
- [提示词工程指南](#提示词工程指南)
- [贡献指南](#贡献指南)
- [相关资源](#相关资源)

## 🎬 Sora 是什么?

Sora 是 OpenAI 的文本生成视频模型,它就像一个"世界模拟器",能够根据文本提示创建逼真和富有想象力的视频。**Sora 2** 于 2025 年 9 月 30 日发布,新增功能包括:

- **同步音频**: 自然的音效和对话生成
- **增强物理效果**: 改进的运动和物体交互真实感
- **自定义头像**: 插入自定义虚拟形象的能力
- **高级可控性**: 更精确的镜头运动和电影化控制

## 🎯 核心原则

### 有效 Sora 提示词的五大支柱

基于对官方和爆款提示词的分析,每个有效的 Sora 提示词都应包含:

1. **主体与角色**: 定义「谁」或「什么」(外观、服装、情绪)
2. **动作与运动**: 描述「发生什么」(动词、移动、互动)
3. **环境与场景**: 确定「何地」和「何时」(位置、时间、氛围)
4. **电影化构图**: 定义「如何呈现」(镜头角度、运动、取景)
5. **美学与风格**: 确定「外观和感觉」(写实风格、动画风格、胶片质感)

### "世界模拟器"范式

Sora 不仅仅是生成视频——它在模拟微型的、自洽的世界。有效的提示词应该:

- 提供初始条件和物理定律
- 指定物体之间如何相互作用
- 定义环境属性(重力、光照、反射)
- 隐式或显式地引导物理规则

### 提示词长度策略

- **创意探索**(< 120 词): 最适合富有想象力的故事场景
- **精确执行**(> 200 词): 最适合电影控制和技术精度

## 📚 提示词集合

### OpenAI 官方示例提示词

这些代表了"黄金标准" - Sora 能力的官方演示:

<table>
<thead>
<tr>
<th>名称</th>
<th>提示词预览</th>
<th align="center">视频</th>
<th align="center">分析</th>
</tr>
</thead>
<tbody>

<tr>
<td><strong>🌃 东京街头漫步</strong></td>
<td>一位时髦的女士走在东京街头,街道上充满温暖闪烁的霓虹灯和动感的城市标识。她穿着黑色皮夹克、红色长裙和黑色靴子,拎着黑色钱包,戴着太阳镜,涂着红色口红。街道潮湿且有反光,营造出五彩缤纷的灯光效果。许多行人在街上行走。<br/><em>A stylish woman walks down a Tokyo street filled with warm glowing neon and animated city signage...</em></td>
<td align="center">
  <a href="https://cdn.openai.com/sora/videos/tokyo-walk.mp4">
    <img src="https://img.shields.io/badge/▶️_播放-视频-red?style=for-the-badge" alt="播放视频"/>
  </a>
</td>
<td align="center">
  <a href="./prompts/official-prompts.md#tokyo-walk">📖 详情</a>
</td>
</tr>

<tr>
<td><strong>🦣 长毛猛犸象</strong></td>
<td>几只巨大的长毛猛犸象穿过雪地草原走来,它们长长的毛发在风中轻轻飘动。远处是白雪覆盖的树木和壮观的雪山,午后的云朵在空中飘荡,阳光高照,远处的景色朦胧。<br/><em>Several giant wooly mammoths approach treading through a snowy meadow...</em></td>
<td align="center">
  <a href="https://cdn.openai.com/sora/videos/wooly-mammoth.mp4">
    <img src="https://img.shields.io/badge/▶️_播放-视频-red?style=for-the-badge" alt="播放视频"/>
  </a>
</td>
<td align="center">
  <a href="./prompts/official-prompts.md#wooly-mammoths">📖 详情</a>
</td>
</tr>

<tr>
<td><strong>🚀 连指手套宇航员</strong></td>
<td>一部电影预告片,讲述 30 岁太空人的冒险故事,他穿着红色羊毛针织摩托车头盔,天空蓝色,盐漠风格。电影风格,35mm 胶片拍摄,色彩鲜艳。<br/><em>A movie trailer featuring the adventures of the 30 year old space man wearing a red wool knitted motorcycle helmet...</em></td>
<td align="center">
  <a href="https://cdn.openai.com/sora/videos/mitten-astronaut.mp4">
    <img src="https://img.shields.io/badge/▶️_播放-视频-red?style=for-the-badge" alt="播放视频"/>
  </a>
</td>
<td align="center">
  <a href="./prompts/official-prompts.md#mitten-astronaut">📖 详情</a>
</td>
</tr>

<tr>
<td><strong>🐠 纸艺珊瑚礁</strong></td>
<td>一个精美渲染的纸艺珊瑚礁世界,到处是色彩斑斓的鱼和海洋生物。<br/><em>A gorgeously rendered papercraft world of a coral reef, rife with colorful fish and sea creatures...</em></td>
<td align="center">
  <a href="https://cdn.openai.com/sora/videos/origami-undersea.mp4">
    <img src="https://img.shields.io/badge/▶️_播放-视频-red?style=for-the-badge" alt="播放视频"/>
  </a>
</td>
<td align="center">
  <a href="./prompts/official-prompts.md#papercraft-reef">📖 详情</a>
</td>
</tr>

<tr>
<td><strong>🐉 冰川上的巨龙</strong><br/><sub>Sora 2</sub></td>
<td>主要目标和视觉效果:一条巨龙飞掠过锯齿状的冰柱,在冰冻的北极荒原上空翱翔。龙鳞在微弱的极光下闪闪发光。环境:浮冰破裂,雪花飘落。<br/><em>Primary Target & Visuals: a dragon slicing past serrated ice spires, soaring over frozen arctic wastes...</em></td>
<td align="center">
  <a href="https://openai.com/index/sora-2/">
    <img src="https://img.shields.io/badge/▶️_播放-视频-red?style=for-the-badge" alt="播放视频"/>
  </a>
</td>
<td align="center">
  <a href="./prompts/official-prompts.md#dragon-glacier">📖 详情</a>
</td>
</tr>

</tbody>
</table>

[→ 查看所有官方提示词](./prompts/official-prompts.md)

### 社区爆款提示词

从高互动 X 平台帖子中精选,展示 Sora 2 从动漫到广告、元幽默到励志内容的多样化能力。

<table>
<thead>
<tr>
<th>提示词</th>
<th>描述</th>
<th align="center">视频</th>
</tr>
</thead>
<tbody>

<tr>
<td><strong>监控录像:Sam 在 Target 偷 GPU 用于 Sora 推理</strong><br/><em>"cctv footage of sam stealing gpus at target for sora inference"</em></td>
<td>监控风格视频,Sam Altman 偷窃 GPU;关于 AI 算力需求的元幽默,带有颗粒感的安防摄像头美学</td>
<td align="center">
  <a href="https://x.com/GabrielPeterss4/status/1973120058907041902">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>用 Sora 2 测试经典动漫,结果令人难以置信</strong><br/><em>"I tested the AI model Sora 2 on classic anime, the result is hardly believable..."</em></td>
<td>经典动漫重现;长片段模仿龙珠或火影忍者等风格,保真度极高</td>
<td align="center">
  <a href="https://x.com/naegiko/status/1973171308868542578">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>Sora 2 生成的瑞克和莫蒂,天哪</strong><br/><em>"Rick and Morty generated by Sora 2 my god"</em></td>
<td>瑞克和莫蒂剧集片段;忠实于该剧混乱风格,包含对话和角色配音</td>
<td align="center">
  <a href="https://x.com/atbeme/status/1973127491033375044">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>用 Sora 2 生成视频,音频很棒但动作还不够真实</strong><br/><em>"used Sora 2 to generate this video. the audio is great but the movement is still not very realistic."</em></td>
<td>通用动作场景;突出音频优势但动作局限性,通常用于评测分享</td>
<td align="center">
  <a href="https://x.com/Andr3jH/status/1973171921899626966">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>最 80 年代的东西</strong><br/><em>"the most 80's thing ever"</em></td>
<td>夸张的 80 年代蒙太奇,霓虹灯、合成音乐和复古时尚;怀旧包装下的诡异谷效应</td>
<td align="center">
  <a href="https://x.com/anatelorenzen/status/1973138258705183068">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>Sora 2 也能做疯狂的日本广告,只要你让它做</strong><br/><em>"Sora 2 can also do chaotic Japanese ads if you ask it to"</em></td>
<td>狂热的日本商业广告风格;快速剪辑、夸张表情和文化元素</td>
<td align="center">
  <a href="https://x.com/cloud11665/status/1973115723309515092">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>生成史上最燃的宣传片</strong><br/><em>"generate the greatest hype video of all time"</em></td>
<td>史诗般的励志蒙太奇,配有戏剧性音乐和视觉效果;AI 生成的对话增添激情</td>
<td align="center">
  <a href="https://x.com/SantsPliego/status/1973206657682514069">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>生成现代日本动漫:英雄雨夜与恶棍战斗</strong><br/><em>"Generate a modern Japanese anime video of a hero fighting a villain on a rainy night..."</em></td>
<td>动漫英雄反派战斗;图生视频,动态天气、闪光、剑刃和血液效果</td>
<td align="center">
  <a href="https://x.com/KomikoAI/status/1973167598134333479">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>一群人打排球<br/><em>"a group of people playing volleyball"</em></strong></td>
<td>展示群体活动中增强的物理效果</td>
<td align="center">
  <a href="https://x.com/mattshumer_/status/1973083840689156207">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>为黑色奔驰 G 级制作豪华广告<br/><em>"create a luxury ad for a black Mercedes Class G"</em></strong></td>
<td>高制作水准的汽车广告,流畅的镜头运动</td>
<td align="center">
  <a href="https://x.com/LudovicCreator/status/1973236674659492236">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>打开 Sora,输入提示词,生成视频!<br/><em>"open Sora, type a prompt in, and generate video!"</em></strong></td>
<td>递归式"Sora 套娃",展示应用界面</td>
<td align="center">
  <a href="https://x.com/elder_plinius/status/1973116259693949357">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>照片级真实的狼人变身...<br/><em>"Photorealistic werewolf transformation..."</em></strong></td>
<td>变身场景配有音频和电影效果</td>
<td align="center">
  <a href="https://x.com/JeffSynthesized/status/1973198469943927089">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>一只穿山甲在夏威夷冲浪\(还有 Sam\)<br/><em>"un pangolín surfeando en Hawai \(bueno y Sam\)"</em></strong></td>
<td>穿山甲和 Sam Altman 客串在夏威夷冲浪;异想天开的动物动画配逼真海浪</td>
<td align="center">
  <a href="https://x.com/DotCSV/status/1973133251121160212">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>卡特曼现场报道 Z 世代抗议<br/><em>"Cartman reporting live the Genz Protests"</em></strong></td>
<td>南方公园的卡特曼新闻报道恶搞;对抗议的讽刺演绎,带有标志性幽默</td>
<td align="center">
  <a href="https://x.com/marouane53/status/1973295289923739936">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>柯基摇屁股的搞笑音乐视频<br/><em>"a funny music video with corgis shaking their behinds"</em></strong></td>
<td>柯基舞蹈音乐视频;可爱且有节奏感,动物主题爆款系列之一</td>
<td align="center">
  <a href="https://x.com/theteriyu/status/1973086774546125155">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>粉色毛茸茸的独角兽在彩虹上跳舞<br/><em>"Pink fluffy unicorns dancing on rainbows"</em></strong></td>
<td>异想天开的独角兽舞蹈;怀旧且色彩缤纷,完成重复提示词挑战</td>
<td align="center">
  <a href="https://x.com/drewdil/status/1973238424627978451">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>哈哈 Sora 2 太搞笑了<br/><em>"lmao sora 2 is funny af"</em></strong></td>
<td>未指定的搞笑片段;可能是荒诞场景,展示 Sora 2 的娱乐价值</td>
<td align="center">
  <a href="https://x.com/AGJimmi/status/1973141639347708003">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>@sama 在 D&D 游戏中发火。他对游戏的某个特定规则非常较真<br/><em>"@sama getting angry over a D&D game. he's being very nerdy about some specific rule of the game"</em></strong></td>
<td>Sam Altman 在激烈的龙与地下城游戏中;捕捉书呆子的挫败感,细致的表情和桌游元素</td>
<td align="center">
  <a href="https://x.com/WesRothMoney/status/1973125953871397332">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>请使用图片中的角色生成攻壳机动队风格\(Production I.G 工作室\)的日本动漫预告片<br/><em>"Please use the characters in the image to generate a Japanese anime trailer in the style of Ghost in the Shell \(Production I.G Studio\)"</em></strong></td>
<td>攻壳机动队风格预告片;动漫美学配赛博朋克元素和上传图片的角色参考</td>
<td align="center">
  <a href="https://x.com/chenshaoju/status/1973285480071569711">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>疯狂的 Sora 2。这是真的还是 AI\?\?<br/><em>"Crazy sora 2. Is this real or AI??"</em></strong></td>
<td>模糊、模棱两可的场景质疑真实性;利用深度伪造恐惧和 AI 真实性,带有 Sam Altman 元素</td>
<td align="center">
  <a href="https://x.com/iamskorer/status/1973254528133898578">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>一位开朗迷人的年轻日本偶像直播游戏,穿着时尚舒适的吊带衫...<br/><em>"A cheerful and charming young Japanese idol live-streams a gaming session, dressed in a stylish and comfortable camisole..."</em></strong></td>
<td>日本偶像游戏直播,超真实细节;具有唇同步、互动元素、电影级光照和 RGB 游戏装备</td>
<td align="center">
  <a href="https://x.com/iX00AI/status/1973360047301468493">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>一个海盗女孩躺在红色床上具象化并说:'嘭!大家好,我看起来怎么样\?我是在 Sora 2 中生成的...'<br/><em>"a pirate girl materializing laying on the red bed and saying: 'Poof! Hello guys, how do I look? I was generated in Sora 2...'"</em></strong></td>
<td>海盗女孩出现配同步对话;结合具象化效果、角色语音和海盗风格的肌肉展示</td>
<td align="center">
  <a href="https://x.com/Jakub_AI_Art/status/1973127879006494968">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>美食奶酪轮广告,慢动作滚下阿尔卑斯山坡,戴着厨师帽的急切山羊追逐...<br/><em>"Advertisement for a gourmet cheese wheel, slow-motion rolls down alpine hills pursued by eager goats in chef hats..."</em></strong></td>
<td>幽默的奶酪广告配慢动作追逐场景;有趣而荒诞的概念,以胜利的野餐结局收尾</td>
<td align="center">
  <a href="https://x.com/Gdgtify/status/1973314782989263039">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>滑板手做 kickflip<br/><em>"skateboarder does a kickflip"</em></strong></td>
<td>简单的滑板技巧;测试物理精度,运动捕捉般的运动精度</td>
<td align="center">
  <a href="https://x.com/name__0_i_0/status/1973213801924403315">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>模拟我尝试访问 Sora2 但失败<br/><em>"simulate me trying to gain access to Sora2 but failing"</em></strong></td>
<td>访问被拒的元模拟;对仅限邀请推出和用户挫败感的讽刺评论</td>
<td align="center">
  <a href="https://x.com/LordSecretive/status/1973209293601251476">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>两名学生在考试中作弊时紧张地窃窃私语<br/><em>"Two students whisper nervously while cheating during an exam"</em></strong></td>
<td>教室作弊场景;捕捉微妙的紧张感和真实的学生互动,紧张的肢体语言</td>
<td align="center">
  <a href="https://x.com/airina_xyz/status/1973351766780682440">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>一个时间旅行者试图阻止广岛原子弹的投下<br/><em>"Un viajero del tiempo intentando evitar la caída de la bomba de Hiroshima"</em></strong></td>
<td>时间旅行者试图阻止广岛轰炸;戏剧性的历史重构,充满紧张感和道德分量</td>
<td align="center">
  <a href="https://x.com/Leroysmer/status/1973341723733721550">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>一位短发可爱的网红试图向镜头推销一个光滑的圆柱形物体...<br/><em>"A short hair cute influencer is trying to sell to the camera a smooth cylindrical object..."</em></strong></td>
<td>网红产品推销配微妙幽默;iPhone 风格录制,精致的极简设计美学</td>
<td align="center">
  <a href="https://x.com/name__0_i_0/status/1973368893080215888">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>我让 SORA 2 制作了爱泼斯坦岛的 90 年代玩具广告<br/><em>"I asked SORA 2 to create a 90s Toy Ad of Epstein's Island"</em></strong></td>
<td>复古 90 年代风格玩具广告恶搞;超现实且有争议的概念,欢快的旁白和玩具般的视觉效果</td>
<td align="center">
  <a href="https://x.com/Solopopsss/status/1973363399234052232">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>用美国独立战争风格出演音乐剧。说唱主题是'创新者的窘境'<br/><em>"star in a musical using American Revolution style. Topic of rap is 'The Innovator's Dilemma'"</em></strong></td>
<td>历史说唱音乐剧配头像客串;将美国独立战争美学与关于商业创新的现代说唱融合</td>
<td align="center">
  <a href="https://x.com/firstadopter/status/1973126057227383219">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>这帮人发现了 Waymo<br/><em>"the gang discovers Waymo"</em></strong></td>
<td>南方公园关于 Waymo 自动驾驶汽车的剧集;生成完整剧集片段,对话忠实于该剧风格</td>
<td align="center">
  <a href="https://x.com/venturetwins/status/1973158674899280077">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

<tr>
<td><strong>恋爱岛揭秘场景。一位年轻女士在'电影之夜'坐在豪华别墅沙发上...<br/><em>"Love Island reveal scene. A young woman sits on a plush villa sofa during 'Movie Night'..."</em></strong></td>
<td>真人秀恶搞,麦当劳叔叔和温蒂;超现实的恋爱岛场景,混合品牌吉祥物和戏剧性反应</td>
<td align="center">
  <a href="https://x.com/Ror_Fly/status/1973220869318013399">
    <img src="https://img.shields.io/badge/▶️_观看-X/Twitter-1DA1F2?style=for-the-badge&logo=x" alt="在 X 上观看"/>
  </a>
</td>
</tr>

</tbody>
</table>

[→ 查看所有 Sora 2 爆款提示词及详细分析](./prompts/sora2-viral-prompts.md)

### 分类提示词集合

- [🌄 超写实与风景](./prompts/hyperrealism-landscapes.md)
- [🎨 超现实与想象](./prompts/surreal-imaginative.md)
- [👤 角色驱动叙事](./prompts/character-narratives.md)
- [🎭 风格化与动画](./prompts/stylized-animation.md)
- [📜 历史与档案](./prompts/historical-archival.md)
- [🎬 电影与导演风格](./prompts/cinematic-styles.md)

## 📖 提示词工程指南

想要创建你自己的惊艳提示词?查看我们的综合指南:

- [**入门指南**](./guides/getting-started.md) - 基本原则和你的第一个提示词
- [**五大支柱框架**](./guides/five-pillars.md) - 核心框架深度解析
- [**电影化技巧**](./guides/cinematic-techniques.md) - 镜头角度、运动和取景
- [**风格复制**](./guides/style-replication.md) - 模仿著名导演和艺术家
- [**物理与运动**](./guides/physics-motion.md) - 隐式物理指令
- [**Sora 2 音频指南**](./guides/audio-guide.md) - 使用同步音频

## 🤝 贡献指南

我们欢迎社区贡献!无论是新的提示词、分析还是改进建议,请查看我们的[贡献指南](CONTRIBUTING.md)。

### 快速贡献步骤

1. Fork 此仓库
2. 使用模板添加你的提示词
3. 包含视频链接和来源
4. 提交 Pull Request

## 📊 提示词分析洞察

基于对 32+ 个实验的社区分析:

- ✅ **120 词以下的提示词**在创意内容方面表现更好
- ✅ **具体的镜头指令**显著提升视觉冲击力
- ✅ **动物主题提示词**成功率高
- ✅ **感官细节**(纹理、光照、反射)增强真实感
- ⚠️ **过于复杂的物理**可能导致伪影
- ⚠️ **模糊的描述**导致不一致的结果

## 🔗 相关资源

### 官方资源
- [Sora 2 官方公告](https://openai.com/index/sora-2/)
- [视频生成模型作为世界模拟器](https://openai.com/index/video-generation-models-as-world-simulators/)
- [Sora 技术报告](https://openai.com/index/sora/)

### 社区资源
- [Best Sora Prompts](https://bestsoraprompts.com/)
- [Prompt Sora Community](https://prompts-sora.com/)
- [Sora Prompt Engineering Guide](https://www.promptingguide.ai/models/sora)

### 相关仓库
- [awesome-sora-prompts](https://github.com/xjpp22/awesome--sora-prompts)
- [Awesome-Open-AI-Sora](https://github.com/Curated-Awesome-Lists/Awesome-Open-AI-Sora)

## 📝 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件。

## ⭐ Star 历史

如果你觉得这个仓库有用,请考虑给它一个 Star!这有助于其他人发现这些资源。

---

**由社区维护** | **最后更新**: 2025 年 10 月 | [报告问题](https://github.com/zhangchenchen/awesome-sora2-prompt/issues)

---

### awesome-seedance-2.5

> 原始仓库：[xianyu110/awesome-seedance-2.5](https://github.com/xianyu110/awesome-seedance-2.5) · 本总库已去除装饰性徽章并统一排版，提示词内容保留原样。

[English](README.en.md) | 简体中文

这里收集了创作者明确用 **Seedance 2.5** 做出、并**公开了提示词**的电影感短片、生活流 Vlog、角色一致图生视频、奇幻世界、品牌片等。当前共 **1174 个「视频 + 公开提示词」案例**（AtlasCloudAI/awesome-seedance-2.5-prompts-skills 415 · BeatAPI/awesome-seedance-2-5-prompts 318 · LearnPrompt/awesome-seedance 141 · incendies/seedance-2.5-prompts-api-and-guide 100 · X original post 84 · X original post (author reply) 79 · EvoLinkAI/awesome-seedance-2.5-guide 24 · apimodels/awesome-seedance2.5-prompts 8 · other 4 · LearnPrompt/awesome-seedance + X 1），分 8 类。每条都署名并链接到原帖，可一键复制提示词。

**这是 Seedance 2.5 版本专项、且只收有公开提示词的画廊**。仅有视频、无提示词的帖子不收录。跨版本大合集请看 [LearnPrompt/awesome-seedance](https://github.com/LearnPrompt/awesome-seedance)；结构对齐 [awesome-nano-banana-2.1](https://github.com/xianyu110/awesome-nano-banana-2.1)。

**[🌐 打开在线画廊：按分类筛选、搜索、一键复制提示词 →](https://xianyu110.github.io/awesome-seedance-2.5/)**

<table>
  <tr>
    <td width="25%" align="center"><a href="https://x.com/techhalla/status/2083389002552664385"><img src="https://media.goodcase.ai/media/poster/seedance-25-diner-frozen-time-rewind.jpg" width="200" alt="复古餐厅时间冻结与倒放"></a><br><sub>复古餐厅时间冻结与倒放 · @techhalla</sub></td>
    <td width="25%" align="center"><a href="https://x.com/AIwithkhan/status/2092971211169100048"><img src="https://media.goodcase.ai/media/poster/vlog-c8171f712492.jpg" width="200" alt="首尔夏夜 Vlog"></a><br><sub>首尔夏夜 Vlog · @AIwithkhan</sub></td>
    <td width="25%" align="center"><a href="https://x.com/abxxai/status/2095179656802844727"><img src="https://media.goodcase.ai/cases/c28b3bfa6a04.jpg" width="200" alt="护肤品自拍口播 UGC 广告"></a><br><sub>护肤品自拍口播 UGC 广告 · @abxxai</sub></td>
    <td width="25%" align="center"><a href="https://x.com/Strength04_X/status/2083094742682787939"><img src="https://media.goodcase.ai/media/poster/seedance-25-minidv-coffee-asmr-vlog.jpg" width="200" alt="mini DV 咖啡 ASMR vlog"></a><br><sub>mini DV 咖啡 ASMR vlog · @Strength04_X</sub></td>
  </tr>
  <tr>
    <td width="25%" align="center"><a href="https://x.com/Just_sharon7/status/2083422886686031982"><img src="https://media.goodcase.ai/media/poster/seedance-25-kpop-mv-dual-idol.jpg" width="200" alt="双人 K-pop MV 逐镜分镜"></a><br><sub>双人 K-pop MV 逐镜分镜 · @Just_sharon7</sub></td>
    <td width="25%" align="center"><a href="https://x.com/AIwithSynthia/status/2108760866422415701"><img src="https://media.goodcase.ai/cases/e7a04f6d6d46.jpg" width="200" alt="首尔地铁反击：女子将挑衅者扔进垃圾桶"></a><br><sub>首尔地铁反击：女子将挑衅者扔进垃圾桶 · @AIwithSynthia</sub></td>
    <td width="25%" align="center"><a href="https://x.com/cnyzgkc/status/2099029556434985065"><img src="https://media.goodcase.ai/cases/f16c9f956a8d.jpg" width="200" alt="Seedance 2.5 超真实 AI 动态桌面壁纸：换装互动女主一镜到底"></a><br><sub>Seedance 2.5 超真实 AI 动态桌面壁纸：换装互动女主一镜到底 · @cnyzgkc</sub></td>
    <td width="25%" align="center"><a href="https://x.com/Zarnab_with_Ai/status/2104764823091490851"><img src="https://media.goodcase.ai/cases/88ca30c0568f.jpg" width="200" alt="幼儿开门学字母与单词"></a><br><sub>幼儿开门学字母与单词 · @Zarnab_with_Ai</sub></td>
  </tr>
  <tr>
    <td width="25%" align="center"><a href="https://x.com/Zarnab_with_Ai/status/2106560621932384657"><img src="https://media.goodcase.ai/cases/e7b938f20d48.jpg" width="200" alt="萌娃学爸爸剃须，泡沫胡子逗笑父母"></a><br><sub>萌娃学爸爸剃须，泡沫胡子逗笑父母 · @Zarnab_with_Ai</sub></td>
    <td width="25%" align="center"><a href="https://x.com/beechinour/status/2088736757802209676"><img src="https://pbs.twimg.com/amplify_video_thumb/2088736718908510208/img/NpUihwLqH6NaL6cd.jpg" width="200" alt="2000s TV Style Pool Party Montage"></a><br><sub>2000s TV Style Pool Party Montage · @beechinour</sub></td>
    <td width="25%" align="center"><a href="https://x.com/sipteaandcoffee/status/2104887547243774358"><img src="https://media.goodcase.ai/cases/8394fd6c092a.jpg" width="200" alt="韩国女生的社区健身房晨练"></a><br><sub>韩国女生的社区健身房晨练 · @sipteaandcoffee</sub></td>
    <td width="25%" align="center"><a href="https://x.com/levelsio/status/2086224231277216132"><img src="https://pbs.twimg.com/amplify_video_thumb/2086223902473109504/img/cgmqX3A3aoO0C3S-.jpg" width="200" alt="As Always Everyone Is Blind Staring At The"></a><br><sub>As Always Everyone Is Blind Staring At The · @levelsio</sub></td>
  </tr>
</table>

[🎬 电影感 / 动作](#cinematic) · [🎒 生活流 / Vlog](#lifestyle) · [🧑‍🎨 角色一致 / 图生视频](#character) · [🐉 奇幻 / 世界观](#fantasy) · [📣 品牌 / 广告](#commercial) · [🎵 音乐 / 长片](#music) · [⚖️ 对比评测](#compare) · [🧩 其他](#other) · [收录标准](#收录标准) · [Seedance 2.5 是什么](#seedance-25-是什么) · [Agent Skills](#agent-skills) · [来源仓库](#来源仓库) · [数据](#数据)

## 收录标准

- 只收**创作者本人发布的原帖**、官方演示，或公开仓库中带署名的可复制提示词；搬运、纯转发不收。
- 作者/条目**明确写了是 Seedance 2.5**（含 Seedance2.5 / #Seedance2.5）。**不收录**仅写 Seedance / 2.0 / Mini / Fast 而未标明 2.5 的作品。
- **必须有公开提示词**（≥80 字）与预览封面。
- 按 URL / 提示词哈希去重；README 每类展示代表作，完整列表见在线画廊。
- 互动数为整理时快照（2026-10-23 12:00 (UTC+8)）。导入条目在 `cases.json` 的 `source_attribution` 字段署名。

## Seedance 2.5 是什么

ByteDance Seed 团队在 Seedance 2.0 音视频联合架构上的下一代模型，强调：

- 单次生成约 **4–30 秒**音视频，并支持续写扩展
- 更强的多模态参照（多图 / 多视频 / 多音频）
- 面向「一口气讲完一段故事」的创作，而非只出 5 秒碎片

官方页面：[seed.bytedance.com/en/seedance2_5](https://seed.bytedance.com/en/seedance2_5) · 发布博文：[Introducing Seedance 2.5](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5)

常见体验入口：即梦 / Dreamina、Jimeng、Doubao，以及 Higgsfield、Flova、OpenArt、CapCut AI Lab 等第三方。

<a id="cinematic"></a>
## 🎬 电影感 / 动作

609 个作品 · [在线画廊查看本类](https://xianyu110.github.io/awesome-seedance-2.5/?cat=cinematic)

| 预览 | 作品 | 模型 | 创作者 | 时长 | 提示词 |
|---|---|---|---|---|---|
| <a href="https://x.com/cnyzgkc/status/2099029556434985065"><img src="https://media.goodcase.ai/cases/f16c9f956a8d.jpg" width="160" alt="Seedance 2.5 超真实 AI 动态桌面壁纸：换装互动女主一镜到底"></a> | [Seedance 2.5 超真实 AI 动态桌面壁纸：换装互动女主一镜到底](https://x.com/cnyzgkc/status/2099029556434985065) | Seedance 2.5 | [@cnyzgkc](https://x.com/cnyzgkc) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2099029556434985065) |
| <a href="https://x.com/Zarnab_with_Ai/status/2104764823091490851"><img src="https://media.goodcase.ai/cases/88ca30c0568f.jpg" width="160" alt="幼儿开门学字母与单词"></a> | [幼儿开门学字母与单词](https://x.com/Zarnab_with_Ai/status/2104764823091490851) | Seedance 2.5 | [@Zarnab_with_Ai](https://x.com/Zarnab_with_Ai) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2104764823091490851) |
| <a href="https://x.com/Zarnab_with_Ai/status/2106560621932384657"><img src="https://media.goodcase.ai/cases/e7b938f20d48.jpg" width="160" alt="萌娃学爸爸剃须，泡沫胡子逗笑父母"></a> | [萌娃学爸爸剃须，泡沫胡子逗笑父母](https://x.com/Zarnab_with_Ai/status/2106560621932384657) | Seedance 2.5 | [@Zarnab_with_Ai](https://x.com/Zarnab_with_Ai) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2106560621932384657) |
| <a href="https://x.com/beechinour/status/2088736757802209676"><img src="https://pbs.twimg.com/amplify_video_thumb/2088736718908510208/img/NpUihwLqH6NaL6cd.jpg" width="160" alt="2000s TV Style Pool Party Montage"></a> | [2000s TV Style Pool Party Montage](https://x.com/beechinour/status/2088736757802209676) | Seedance 2.5 | [@beechinour](https://x.com/beechinour) | 0:15 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2088736757802209676) |
| <a href="https://x.com/levelsio/status/2086224231277216132"><img src="https://pbs.twimg.com/amplify_video_thumb/2086223902473109504/img/cgmqX3A3aoO0C3S-.jpg" width="160" alt="As Always Everyone Is Blind Staring At The"></a> | [As Always Everyone Is Blind Staring At The](https://x.com/levelsio/status/2086224231277216132) | Seedance 2.5 | [@levelsio](https://x.com/levelsio) | 0:15 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2086224231277216132) |
| <a href="https://x.com/masahirochaen/status/2085557899896742103"><img src="https://pbs.twimg.com/amplify_video_thumb/2085557822893559808/img/u9-j-wZZy1RwldTq.jpg" width="160" alt="【朗報】Higgsfieldが動画生成モデル「Seedance 2.5」を7日間クレジット消費ゼロで無制限開放。 最もリアルで実運用に耐える動画モデル。触ってお"></a> | [【朗報】Higgsfieldが動画生成モデル「Seedance 2.5」を7日間クレジット消費ゼロで無制限開放。 最もリアルで実運用に耐える動画モデル。触ってお](https://x.com/masahirochaen/status/2085557899896742103) | Seedance 2.5 | [@masahirochaen](https://x.com/masahirochaen) | 0:53 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2085557899896742103) |
| <a href="https://x.com/RishuaVR/status/2089204108175741157"><img src="https://media.goodcase.ai/media/poster/rishuavr-seedance-ai-ad4e6de3949d.jpg" width="160" alt="Seedance 2.5 印尼女生日常写实短片"></a> | [Seedance 2.5 印尼女生日常写实短片](https://x.com/RishuaVR/status/2089204108175741157) | Seedance 2.5 | [@RishuaVR](https://x.com/RishuaVR) | 0:20 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2089204108175741157) |
| <a href="https://x.com/AIwithSynthia/status/2106955772395659431"><img src="https://media.goodcase.ai/cases/17336ecf1069.jpg" width="160" alt="大学实验室感染失控，学生变成丧尸"></a> | [大学实验室感染失控，学生变成丧尸](https://x.com/AIwithSynthia/status/2106955772395659431) | Seedance 2.5 | [@AIwithSynthia](https://x.com/AIwithSynthia) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2106955772395659431) |
| <a href="https://x.com/aimikoda/status/2111824828009193814"><img src="https://pbs.twimg.com/amplify_video_thumb/2111824675219107840/img/UAyp8YVyn7mxzYHL.jpg" width="160" alt="动能格斗双人近战一镜到底"></a> | [动能格斗双人近战一镜到底](https://x.com/aimikoda/status/2111824828009193814) | Seedance 2.5 | [@aimikoda](https://x.com/aimikoda) | 0:30 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2111824828009193814) |
| <a href="https://x.com/AIwithkhan/status/2106397932304191969"><img src="https://media.goodcase.ai/cases/3b9300fbc51d.jpg" width="160" alt="微缩女子的便利店跑酷冒险"></a> | [微缩女子的便利店跑酷冒险](https://x.com/AIwithkhan/status/2106397932304191969) | Seedance 2.5 | [@AIwithkhan](https://x.com/AIwithkhan) | 0:30 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2106397932304191969) |
| <a href="https://x.com/wavespeed_ai/status/2087366157489803693"><img src="https://pbs.twimg.com/amplify_video_thumb/2087365178522468352/img/JATIs7lVH9GlLvkI.jpg" width="160" alt="Seedance 2.5. Wan 3.0. Minimax H3. Three Of"></a> | [Seedance 2.5. Wan 3.0. Minimax H3. Three Of](https://x.com/wavespeed_ai/status/2087366157489803693) | Seedance 2.5 | [@wavespeed_ai](https://x.com/wavespeed_ai) | 0:12 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2087366157489803693) |
| <a href="https://x.com/johnAGI168/status/2095025524586193105"><img src="https://media.goodcase.ai/media/poster/seedance-269d1fc95820.jpg" width="160" alt="Seedance：不会有人认为这是真的吧？😄"></a> | [Seedance：不会有人认为这是真的吧？😄](https://x.com/johnAGI168/status/2095025524586193105) | Seedance 2.5 | [@johnAGI168](https://x.com/johnAGI168) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2095025524586193105) |

<sub>本类另有 597 条，见 [在线画廊](https://xianyu110.github.io/awesome-seedance-2.5/?cat=cinematic) / `cases.json`。</sub>
<a id="lifestyle"></a>
## 🎒 生活流 / Vlog

108 个作品 · [在线画廊查看本类](https://xianyu110.github.io/awesome-seedance-2.5/?cat=lifestyle)

| 预览 | 作品 | 模型 | 创作者 | 时长 | 提示词 |
|---|---|---|---|---|---|
| <a href="https://x.com/techhalla/status/2083389002552664385"><img src="https://media.goodcase.ai/media/poster/seedance-25-diner-frozen-time-rewind.jpg" width="160" alt="复古餐厅时间冻结与倒放"></a> | [复古餐厅时间冻结与倒放](https://x.com/techhalla/status/2083389002552664385) | Seedance 2.5 | [@techhalla](https://x.com/techhalla) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2083389002552664385) |
| <a href="https://x.com/AIwithkhan/status/2092971211169100048"><img src="https://media.goodcase.ai/media/poster/vlog-c8171f712492.jpg" width="160" alt="首尔夏夜 Vlog"></a> | [首尔夏夜 Vlog](https://x.com/AIwithkhan/status/2092971211169100048) | Seedance 2.5 | [@AIwithkhan](https://x.com/AIwithkhan) | 0:30 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2092971211169100048) |
| <a href="https://x.com/Strength04_X/status/2083094742682787939"><img src="https://media.goodcase.ai/media/poster/seedance-25-minidv-coffee-asmr-vlog.jpg" width="160" alt="mini DV 咖啡 ASMR vlog"></a> | [mini DV 咖啡 ASMR vlog](https://x.com/Strength04_X/status/2083094742682787939) | Seedance 2.5 | [@Strength04_X](https://x.com/Strength04_X) | 0:20 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2083094742682787939) |
| <a href="https://x.com/AIwithSynthia/status/2108760866422415701"><img src="https://media.goodcase.ai/cases/e7a04f6d6d46.jpg" width="160" alt="首尔地铁反击：女子将挑衅者扔进垃圾桶"></a> | [首尔地铁反击：女子将挑衅者扔进垃圾桶](https://x.com/AIwithSynthia/status/2108760866422415701) | Seedance 2.5 | [@AIwithSynthia](https://x.com/AIwithSynthia) | 0:20 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2108760866422415701) |
| <a href="https://x.com/sipteaandcoffee/status/2104887547243774358"><img src="https://media.goodcase.ai/cases/8394fd6c092a.jpg" width="160" alt="韩国女生的社区健身房晨练"></a> | [韩国女生的社区健身房晨练](https://x.com/sipteaandcoffee/status/2104887547243774358) | Seedance 2.5 | [@sipteaandcoffee](https://x.com/sipteaandcoffee) | 0:45 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2104887547243774358) |
| <a href="https://x.com/BubbleBrain/status/2083659648108990925"><img src="https://media.goodcase.ai/media/poster/youmind-travel-vlog-city-to-beach.jpg" width="160" alt="手持感旅行 Vlog：从公寓到海滩"></a> | [手持感旅行 Vlog：从公寓到海滩](https://x.com/BubbleBrain/status/2083659648108990925) | Seedance 2.5 | [@BubbleBrain](https://x.com/BubbleBrain) | 0:05 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2083659648108990925) |
| <a href="https://x.com/techhalla/status/2083585132917579834"><img src="https://media.goodcase.ai/media/poster/youmind-rollercoaster-wig-time-freeze.jpg" width="160" alt="过山车假发闹剧：冻结与倒放的第二次演练"></a> | [过山车假发闹剧：冻结与倒放的第二次演练](https://x.com/techhalla/status/2083585132917579834) | Seedance 2.5 | [@techhalla](https://x.com/techhalla) | 0:05 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2083585132917579834) |
| <a href="https://x.com/Strength04_X/status/2091737661061095648"><img src="https://media.goodcase.ai/cases/68ae69f99fe4.jpg" width="160" alt="韩国女生户外泳池 Vlog"></a> | [韩国女生户外泳池 Vlog](https://x.com/Strength04_X/status/2091737661061095648) | Seedance 2.5 | [@Strength04_X](https://x.com/Strength04_X) | 0:20 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2091737661061095648) |
| <a href="https://x.com/Zarnab_with_Ai/status/2106347953711661482"><img src="https://media.goodcase.ai/cases/9f5595620b50.jpg" width="160" alt="宝宝模仿妈妈晨间瑜伽，最后温暖相拥"></a> | [宝宝模仿妈妈晨间瑜伽，最后温暖相拥](https://x.com/Zarnab_with_Ai/status/2106347953711661482) | Seedance 2.5 | [@Zarnab_with_Ai](https://x.com/Zarnab_with_Ai) | 0:20 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2106347953711661482) |
| <a href="https://x.com/saniaspeaks_/status/2098742251472261330"><img src="https://media.goodcase.ai/cases/38369ab7e574.jpg" width="160" alt="韩国女孩的夏日农场体验"></a> | [韩国女孩的夏日农场体验](https://x.com/saniaspeaks_/status/2098742251472261330) | Seedance 2.5 | [@saniaspeaks_](https://x.com/saniaspeaks_) | 0:30 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2098742251472261330) |
| <a href="https://x.com/Lianaalane/status/2106951270380802264"><img src="https://media.goodcase.ai/cases/44495a5166ef.jpg" width="160" alt="韩国女孩的雨天街巷与小店之旅"></a> | [韩国女孩的雨天街巷与小店之旅](https://x.com/Lianaalane/status/2106951270380802264) | Seedance 2.5 | [@Lianaalane](https://x.com/Lianaalane) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2106951270380802264) |
| <a href="https://x.com/doctorwasif/status/2107824210899055039"><img src="https://media.goodcase.ai/cases/a904b5da80b2.jpg" width="160" alt="韩国女子的居家午后：护绿植、叠衣与美甲"></a> | [韩国女子的居家午后：护绿植、叠衣与美甲](https://x.com/doctorwasif/status/2107824210899055039) | Seedance 2.5 | [@doctorwasif](https://x.com/doctorwasif) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2107824210899055039) |

<sub>本类另有 96 条，见 [在线画廊](https://xianyu110.github.io/awesome-seedance-2.5/?cat=lifestyle) / `cases.json`。</sub>
<a id="character"></a>
## 🧑‍🎨 角色一致 / 图生视频

84 个作品 · [在线画廊查看本类](https://xianyu110.github.io/awesome-seedance-2.5/?cat=character)

| 预览 | 作品 | 模型 | 创作者 | 时长 | 提示词 |
|---|---|---|---|---|---|
| <a href="https://x.com/aimikoda/status/2106044483863191748"><img src="https://media.goodcase.ai/cases/4e5f9347c75d.jpg" width="160" alt="蓝夹克双辫女剑士破框而出"></a> | [蓝夹克双辫女剑士破框而出](https://x.com/aimikoda/status/2106044483863191748) | Seedance 2.5 | [@aimikoda](https://x.com/aimikoda) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2106044483863191748) |
| <a href="https://x.com/QtImVCr6WK56152/status/2106252278940541142"><img src="https://media.goodcase.ai/cases/9e3e27e76494.jpg" width="160" alt="Seedance 2.5 生成 30 秒情侣卧室 POV：男友不会哄人只会捏脸（需自备参考图）"></a> | [Seedance 2.5 生成 30 秒情侣卧室 POV：男友不会哄人只会捏脸（需自备参考图）](https://x.com/QtImVCr6WK56152/status/2106252278940541142) | Seedance 2.5 | [@QtImVCr6WK56152](https://x.com/QtImVCr6WK56152) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2106252278940541142) |
| <a href="https://x.com/Chengzilhy/status/2087458506123465088"><img src="https://media.goodcase.ai/media/poster/boa-hancock-water-obstacle-race-prompt.jpg" width="160" alt="Boa Hancock Water Obstacle Race Prompt"></a> | [Boa Hancock Water Obstacle Race Prompt](https://x.com/Chengzilhy/status/2087458506123465088) | Seedance 2.5 | [@Chengzilhy](https://x.com/Chengzilhy) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2087458506123465088) |
| <a href="https://x.com/techhalla/status/2085200942060691807"><img src="https://media.goodcase.ai/media/poster/90s-diner-time-freeze-effect.jpg" width="160" alt="90s Diner Time Freeze Effect"></a> | [90s Diner Time Freeze Effect](https://x.com/techhalla/status/2085200942060691807) | Seedance 2.5 | [@techhalla](https://x.com/techhalla) | 0:05 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2085200942060691807) |
| <a href="https://x.com/Xaroon_x/status/2107412153577935128"><img src="https://media.goodcase.ai/cases/474b42d3e724.jpg" width="160" alt="八角笼激战中的逆转击倒"></a> | [八角笼激战中的逆转击倒](https://x.com/Xaroon_x/status/2107412153577935128) | Seedance 2.5 | [@Xaroon_x](https://x.com/Xaroon_x) | 0:30 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2107412153577935128) |
| <a href="https://x.com/Chaemate_/status/2107691578605322348"><img src="https://media.goodcase.ai/cases/f2027a8ab748.jpg" width="160" alt="双人舞从东京夕照舞室到霓虹街巷与天台"></a> | [双人舞从东京夕照舞室到霓虹街巷与天台](https://x.com/Chaemate_/status/2107691578605322348) | Seedance 2.5 | [@Chaemate_](https://x.com/Chaemate_) | 0:05 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2107691578605322348) |
| <a href="https://x.com/CaliraVal/status/2107697202646987178"><img src="https://media.goodcase.ai/cases/c5e375e7e334.jpg" width="160" alt="白色皮草外套女子漫步雪山"></a> | [白色皮草外套女子漫步雪山](https://x.com/CaliraVal/status/2107697202646987178) | Seedance 2.5 | [@CaliraVal](https://x.com/CaliraVal) | 0:04 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2107697202646987178) |
| <a href="https://x.com/saniaspeaks_/status/2091103923440328783"><img src="https://media.goodcase.ai/media/poster/case-365f2a3615b1.jpg" width="160" alt="韩国城市公交站偶遇"></a> | [韩国城市公交站偶遇](https://x.com/saniaspeaks_/status/2091103923440328783) | Seedance 2.5 | [@saniaspeaks_](https://x.com/saniaspeaks_) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2091103923440328783) |
| <a href="https://x.com/dreamina_ai/status/2085077886072222118"><img src="https://pbs.twimg.com/media/HO-gOuZbMAA1qc-.jpg" width="160" alt="Submissions Now Open For The Story Unboxed –"></a> | [Submissions Now Open For The Story Unboxed –](https://x.com/dreamina_ai/status/2085077886072222118) | Seedance 2.5 | [@dreamina_ai](https://x.com/dreamina_ai) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2085077886072222118) |
| <a href="https://x.com/VORTEX_Promos/status/2084733686130385014"><img src="https://pbs.twimg.com/amplify_video_thumb/2084732923006025729/img/iWGg8dMblY6fQRQ8.jpg" width="160" alt="Guys! Ai Video Wars Are On! Flux 3"></a> | [Guys! Ai Video Wars Are On! Flux 3](https://x.com/VORTEX_Promos/status/2084733686130385014) | Seedance 2.5 | [@VORTEX_Promos](https://x.com/VORTEX_Promos) | 0:31 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2084733686130385014) |
| <a href="https://x.com/FellMentKE/status/2084150223723753857"><img src="https://pbs.twimg.com/amplify_video_thumb/2084150200281812993/img/1yL5Ml7uEpY6kGf9.jpg" width="160" alt="I’Ve Been Playing With Seedance 2.5 On Capcut"></a> | [I’Ve Been Playing With Seedance 2.5 On Capcut](https://x.com/FellMentKE/status/2084150223723753857) | Seedance 2.5 | [@FellMentKE](https://x.com/FellMentKE) | 0:15 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2084150223723753857) |
| <a href="https://x.com/n__deborah/status/2084150186474119296"><img src="https://pbs.twimg.com/amplify_video_thumb/2084150166156869632/img/fYV3s7UddqIii_eS.jpg" width="160" alt="Not Going To Lie, Seedance 2.5 Being On"></a> | [Not Going To Lie, Seedance 2.5 Being On](https://x.com/n__deborah/status/2084150186474119296) | Seedance 2.5 | [@n__deborah](https://x.com/n__deborah) | 0:15 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2084150186474119296) |

<sub>本类另有 72 条，见 [在线画廊](https://xianyu110.github.io/awesome-seedance-2.5/?cat=character) / `cases.json`。</sub>
<a id="fantasy"></a>
## 🐉 奇幻 / 世界观

96 个作品 · [在线画廊查看本类](https://xianyu110.github.io/awesome-seedance-2.5/?cat=fantasy)

| 预览 | 作品 | 模型 | 创作者 | 时长 | 提示词 |
|---|---|---|---|---|---|
| <a href="https://x.com/itsSaira_1/status/2107685928647160275"><img src="https://media.goodcase.ai/cases/4a7f9d53f8c5.jpg" width="160" alt="绿裙女子召唤烈焰树灵迎战恶魔群"></a> | [绿裙女子召唤烈焰树灵迎战恶魔群](https://x.com/itsSaira_1/status/2107685928647160275) | Seedance 2.5 | [@itsSaira_1](https://x.com/itsSaira_1) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2107685928647160275) |
| <a href="https://x.com/itsSaira_1/status/2108049177259462719"><img src="https://media.goodcase.ai/cases/680efb813c0b.jpg" width="160" alt="修女化身绿光天使迎战教堂恶魔"></a> | [修女化身绿光天使迎战教堂恶魔](https://x.com/itsSaira_1/status/2108049177259462719) | Seedance 2.5 | [@itsSaira_1](https://x.com/itsSaira_1) | 0:10 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2108049177259462719) |
| <a href="https://x.com/doctorwasif/status/2094285140247896553"><img src="https://media.goodcase.ai/media/poster/case-3b1796c66ab4.jpg" width="160" alt="丧尸列车爆发"></a> | [丧尸列车爆发](https://x.com/doctorwasif/status/2094285140247896553) | Seedance 2.5 | [@doctorwasif](https://x.com/doctorwasif) | 0:02 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2094285140247896553) |
| <a href="https://x.com/frametheory058/status/2087007818721423855"><img src="https://media.goodcase.ai/cases/464939ccd5ab.jpg" width="160" alt="First-Person POV Dragon Rider Cinematic"></a> | [First-Person POV Dragon Rider Cinematic](https://x.com/frametheory058/status/2087007818721423855) | Seedance 2.5 | [@frametheory058](https://x.com/frametheory058) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2087007818721423855) |
| <a href="https://x.com/RuzainaMeer/status/2089595902818398461"><img src="https://media.goodcase.ai/media/poster/ruzainameer-seedance-ai-e6073ec318f1.jpg" width="160" alt="Seedance 2.5 1080P 三十秒超写实奇幻大片"></a> | [Seedance 2.5 1080P 三十秒超写实奇幻大片](https://x.com/RuzainaMeer/status/2089595902818398461) | Seedance 2.5 | [@RuzainaMeer](https://x.com/RuzainaMeer) | 0:30 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2089595902818398461) |
| <a href="https://x.com/laviniavelle/status/2107333176985317886"><img src="https://media.goodcase.ai/cases/8bed65d44d4c.jpg" width="160" alt="紫发女巫在暴雨古堡召唤水兽迎敌"></a> | [紫发女巫在暴雨古堡召唤水兽迎敌](https://x.com/laviniavelle/status/2107333176985317886) | Seedance 2.5 | [@laviniavelle](https://x.com/laviniavelle) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2107333176985317886) |
| <a href="https://x.com/laviniavelle/status/2105889515948921057"><img src="https://media.goodcase.ai/cases/3b8cf445eb84.jpg" width="160" alt="白裙女子奔出古堡，飞向粉月浮岛天空"></a> | [白裙女子奔出古堡，飞向粉月浮岛天空](https://x.com/laviniavelle/status/2105889515948921057) | Seedance 2.5 | [@laviniavelle](https://x.com/laviniavelle) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2105889515948921057) |
| <a href="https://x.com/Chaemate_/status/2105958420088328486"><img src="https://media.goodcase.ai/cases/614552b6a770.jpg" width="160" alt="银发双刀女剑士突袭日式城堡"></a> | [银发双刀女剑士突袭日式城堡](https://x.com/Chaemate_/status/2105958420088328486) | Seedance 2.5 | [@Chaemate_](https://x.com/Chaemate_) | 0:30 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2105958420088328486) |
| <a href="https://x.com/Zyrellix/status/2106604455151980846"><img src="https://media.goodcase.ai/cases/2a36c8531837.jpg" width="160" alt="头巾女孩与小鸭兔子的月夜提灯漫游"></a> | [头巾女孩与小鸭兔子的月夜提灯漫游](https://x.com/Zyrellix/status/2106604455151980846) | Seedance 2.5 | [@Zyrellix](https://x.com/Zyrellix) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2106604455151980846) |
| <a href="https://x.com/Zyrellix/status/2108498562199753052"><img src="https://media.goodcase.ai/cases/c9c113132f69.jpg" width="160" alt="紫裙女子在废墟战场挥拳御火"></a> | [紫裙女子在废墟战场挥拳御火](https://x.com/Zyrellix/status/2108498562199753052) | Seedance 2.5 | [@Zyrellix](https://x.com/Zyrellix) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2108498562199753052) |
| <a href="https://x.com/itxabdullaa/status/2107792780395458733"><img src="https://media.goodcase.ai/cases/2ecf28ab3d4e.jpg" width="160" alt="林间守护者循灯发现古树秘境"></a> | [林间守护者循灯发现古树秘境](https://x.com/itxabdullaa/status/2107792780395458733) | Seedance 2.5 | [@itxabdullaa](https://x.com/itxabdullaa) | 0:30 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2107792780395458733) |
| <a href="https://x.com/Zarnab_with_Ai/status/2108504570603491475"><img src="https://media.goodcase.ai/cases/9784906f7de1.jpg" width="160" alt="宝宝与小动物乘西瓜船畅游奇幻水果河"></a> | [宝宝与小动物乘西瓜船畅游奇幻水果河](https://x.com/Zarnab_with_Ai/status/2108504570603491475) | Seedance 2.5 | [@Zarnab_with_Ai](https://x.com/Zarnab_with_Ai) | 0:03 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2108504570603491475) |

<sub>本类另有 84 条，见 [在线画廊](https://xianyu110.github.io/awesome-seedance-2.5/?cat=fantasy) / `cases.json`。</sub>
<a id="commercial"></a>
## 📣 品牌 / 广告

154 个作品 · [在线画廊查看本类](https://xianyu110.github.io/awesome-seedance-2.5/?cat=commercial)

| 预览 | 作品 | 模型 | 创作者 | 时长 | 提示词 |
|---|---|---|---|---|---|
| <a href="https://x.com/abxxai/status/2095179656802844727"><img src="https://media.goodcase.ai/cases/c28b3bfa6a04.jpg" width="160" alt="护肤品自拍口播 UGC 广告"></a> | [护肤品自拍口播 UGC 广告](https://x.com/abxxai/status/2095179656802844727) | Seedance 2.5 | [@abxxai](https://x.com/abxxai) | 0:15 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2095179656802844727) |
| <a href="https://x.com/Just_sharon7/status/2085277106960007654"><img src="https://media.goodcase.ai/cases/5144aead9488.jpg" width="160" alt="Classic Mustang Golden Hour Drive"></a> | [Classic Mustang Golden Hour Drive](https://x.com/Just_sharon7/status/2085277106960007654) | Seedance 2.5 | [@Just_sharon7](https://x.com/Just_sharon7) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2085277106960007654) |
| <a href="https://x.com/AIwithAliya/status/2090780603872624826"><img src="https://media.goodcase.ai/cases/a7f53c61f405.jpg" width="160" alt="手工烘焙坊电影感商业广告"></a> | [手工烘焙坊电影感商业广告](https://x.com/AIwithAliya/status/2090780603872624826) | Seedance 2.5 | [@AIwithAliya](https://x.com/AIwithAliya) | 0:06 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2090780603872624826) |
| <a href="https://x.com/AIWithRay/status/2087544594384773346"><img src="https://media.goodcase.ai/media/poster/seedance-2-5-eba905fedcff.jpg" width="160" alt="Seedance 2.5 深夜厨房手机实录做饭"></a> | [Seedance 2.5 深夜厨房手机实录做饭](https://x.com/AIWithRay/status/2087544594384773346) | Seedance 2.5 | [@AIWithRay](https://x.com/AIWithRay) | 0:30 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2087544594384773346) |
| <a href="https://x.com/AIwithWania/status/2108420649467457557"><img src="https://media.goodcase.ai/cases/4e32f2f8334d.jpg" width="160" alt="三位闺蜜的精品店购物与绿裙试穿"></a> | [三位闺蜜的精品店购物与绿裙试穿](https://x.com/AIwithWania/status/2108420649467457557) | Seedance 2.5 | [@AIwithWania](https://x.com/AIwithWania) | 0:05 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2108420649467457557) |
| <a href="https://x.com/sipteaandcoffee/status/2107060987157524524"><img src="https://media.goodcase.ai/cases/ec4e8d1301a8.jpg" width="160" alt="大象抛起女杂技演员翻空落上马背"></a> | [大象抛起女杂技演员翻空落上马背](https://x.com/sipteaandcoffee/status/2107060987157524524) | Seedance 2.5 | [@sipteaandcoffee](https://x.com/sipteaandcoffee) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2107060987157524524) |
| <a href="https://x.com/saniaspeaks_/status/2088605003112235033"><img src="https://media.goodcase.ai/media/poster/vlog-b7d2a3d9d7f2.jpg" width="160" alt="东京手机美食 Vlog"></a> | [东京手机美食 Vlog](https://x.com/saniaspeaks_/status/2088605003112235033) | Seedance 2.5 | [@saniaspeaks_](https://x.com/saniaspeaks_) | 0:05 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2088605003112235033) |
| <a href="https://x.com/AIwithkhan/status/2107081013583089797"><img src="https://media.goodcase.ai/cases/94eb3d1f1cb9.jpg" width="160" alt="戴耳机的女子漫步都市，静享天台落日"></a> | [戴耳机的女子漫步都市，静享天台落日](https://x.com/AIwithkhan/status/2107081013583089797) | Seedance 2.5 | [@AIwithkhan](https://x.com/AIwithkhan) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2107081013583089797) |
| <a href="https://x.com/Naiknelofar788/status/2106439652278411435"><img src="https://media.goodcase.ai/cases/313dd39b0f8a.jpg" width="160" alt="穿越土耳其霓虹古城、碧海与热气球天空"></a> | [穿越土耳其霓虹古城、碧海与热气球天空](https://x.com/Naiknelofar788/status/2106439652278411435) | Seedance 2.5 | [@Naiknelofar788](https://x.com/Naiknelofar788) | 0:06 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2106439652278411435) |
| <a href="https://x.com/MissDelulu9/status/2108101531426083045"><img src="https://media.goodcase.ai/cases/26efe02e5e88.jpg" width="160" alt="素颜女子挥手变身华丽妆容"></a> | [素颜女子挥手变身华丽妆容](https://x.com/MissDelulu9/status/2108101531426083045) | Seedance 2.5 | [@MissDelulu9](https://x.com/MissDelulu9) | 0:05 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2108101531426083045) |
| <a href="https://x.com/AIwithkhan/status/2108180243244818861"><img src="https://media.goodcase.ai/cases/508218b6096e.jpg" width="160" alt="微缩女子的巨型洗衣房冒险"></a> | [微缩女子的巨型洗衣房冒险](https://x.com/AIwithkhan/status/2108180243244818861) | Seedance 2.5 | [@AIwithkhan](https://x.com/AIwithkhan) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2108180243244818861) |
| <a href="https://x.com/tanabe_fragm/status/2096136682055864564"><img src="https://media.goodcase.ai/cases/9012527ae2ae.jpg" width="160" alt="日本网红假日 Vlog"></a> | [日本网红假日 Vlog](https://x.com/tanabe_fragm/status/2096136682055864564) | Seedance 2.5 | [@tanabe_fragm](https://x.com/tanabe_fragm) | 0:30 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2096136682055864564) |

<sub>本类另有 142 条，见 [在线画廊](https://xianyu110.github.io/awesome-seedance-2.5/?cat=commercial) / `cases.json`。</sub>
<a id="music"></a>
## 🎵 音乐 / 长片

76 个作品 · [在线画廊查看本类](https://xianyu110.github.io/awesome-seedance-2.5/?cat=music)

| 预览 | 作品 | 模型 | 创作者 | 时长 | 提示词 |
|---|---|---|---|---|---|
| <a href="https://x.com/Just_sharon7/status/2083422886686031982"><img src="https://media.goodcase.ai/media/poster/seedance-25-kpop-mv-dual-idol.jpg" width="160" alt="双人 K-pop MV 逐镜分镜"></a> | [双人 K-pop MV 逐镜分镜](https://x.com/Just_sharon7/status/2083422886686031982) | Seedance 2.5 | [@Just_sharon7](https://x.com/Just_sharon7) | 0:30 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2083422886686031982) |
| <a href="https://x.com/aiwarts/status/2085736621685764503"><img src="https://media.goodcase.ai/cases/seedance-25-kpop-mv-zero-to-pop/poster.jpg" width="160" alt="单人 K-POP MV · Y2K 糖果世界逐秒分镜"></a> | [单人 K-POP MV · Y2K 糖果世界逐秒分镜](https://x.com/aiwarts/status/2085736621685764503) | Seedance 2.5 | [@aiwarts](https://x.com/aiwarts) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2085736621685764503) |
| <a href="https://x.com/Just_sharon7/status/2086067758970851614"><img src="https://media.goodcase.ai/media/poster/seedance-2-5-k-pop-87e2d00e2fe8.jpg" width="160" alt="Seedance 2.5 涩谷街头K-pop舞蹈同步字幕"></a> | [Seedance 2.5 涩谷街头K-pop舞蹈同步字幕](https://x.com/Just_sharon7/status/2086067758970851614) | Seedance 2.5 | [@Just_sharon7](https://x.com/Just_sharon7) | 0:30 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2086067758970851614) |
| <a href="https://x.com/marcusyul/status/2087319758504919472"><img src="https://pbs.twimg.com/amplify_video_thumb/2087319660756652032/img/aBmueXHEF7XzloKE.jpg" width="160" alt="Te Acaban De Regalar El Guion Técnico De"></a> | [Te Acaban De Regalar El Guion Técnico De](https://x.com/marcusyul/status/2087319758504919472) | Seedance 2.5 | [@marcusyul](https://x.com/marcusyul) | 0:17 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2087319758504919472) |
| <a href="https://x.com/aresotik/status/2087314208727933229"><img src="https://pbs.twimg.com/amplify_video_thumb/2087314152394231809/img/bkKCh_IfUsU-omBI.jpg" width="160" alt="🚨 Última Hora: Han Abierto La Receta Entera"></a> | [🚨 Última Hora: Han Abierto La Receta Entera](https://x.com/aresotik/status/2087314208727933229) | Seedance 2.5 | [@aresotik](https://x.com/aresotik) | 0:34 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2087314208727933229) |
| <a href="https://x.com/manushak17/status/2087314145939202249"><img src="https://pbs.twimg.com/amplify_video_thumb/2087313867282026497/img/kMGKXs5kUQC4uAXW.jpg" width="160" alt="The Newest Episode Of Higgsfield’S K-Pop Action Series"></a> | [The Newest Episode Of Higgsfield’S K-Pop Action Series](https://x.com/manushak17/status/2087314145939202249) | Seedance 2.5 | [@manushak17](https://x.com/manushak17) | 0:19 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2087314145939202249) |
| <a href="https://x.com/MonetizationDon/status/2086585814624919552"><img src="https://pbs.twimg.com/amplify_video_thumb/2086583513290043392/img/oTsR31Uu25KuRgJe.jpg" width="160" alt="I Turned Alexa Grey Into The Lead Of"></a> | [I Turned Alexa Grey Into The Lead Of](https://x.com/MonetizationDon/status/2086585814624919552) | Seedance 2.5 | [@MonetizationDon](https://x.com/MonetizationDon) | 0:30 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2086585814624919552) |
| <a href="https://x.com/JamianGerard/status/2085556430833131701"><img src="https://pbs.twimg.com/amplify_video_thumb/2085556273215307776/img/MFzoncztyQoKvsdf.jpg" width="160" alt="First Test With Us Seedance 2.5, Focused On"></a> | [First Test With Us Seedance 2.5, Focused On](https://x.com/JamianGerard/status/2085556430833131701) | Seedance 2.5 | [@JamianGerard](https://x.com/JamianGerard) | 0:15 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2085556430833131701) |
| <a href="https://x.com/tokyo_Valentine/status/2112737005155295509"><img src="https://pbs.twimg.com/amplify_video_thumb/2112736018587914240/img/zEpU3uNQ_90V_L8h.jpg" width="160" alt="15 秒迷幻恐怖音乐视频：脑浆融化"></a> | [15 秒迷幻恐怖音乐视频：脑浆融化](https://x.com/tokyo_Valentine/status/2112737005155295509) | Seedance 2.5 | [@tokyo_Valentine](https://x.com/tokyo_Valentine) | 0:15 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2112737005155295509) |
| <a href="https://x.com/Christian_Luoma/status/2092377741974810834"><img src="https://pbs.twimg.com/amplify_video_thumb/2092377000153407488/img/NKQ274r_lBTX95eP.jpg" width="160" alt="Dark Playful Dinner Music Video"></a> | [Dark Playful Dinner Music Video](https://x.com/Christian_Luoma/status/2092377741974810834) | Seedance 2.5 | [@Christian_Luoma](https://x.com/Christian_Luoma) | 2:25 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2092377741974810834) |
| <a href="https://x.com/westkast/status/2084815172900663735"><img src="https://pbs.twimg.com/amplify_video_thumb/2084814267765710848/img/GQUFVJwGTvs1QIIU.jpg" width="160" alt="Fashion Fiction — Music Muses Seedance 2.5 Is"></a> | [Fashion Fiction — Music Muses Seedance 2.5 Is](https://x.com/westkast/status/2084815172900663735) | Seedance 2.5 | [@westkast](https://x.com/westkast) | 0:30 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2084815172900663735) |
| <a href="https://x.com/TopMediai/status/2086996076842631488"><img src="https://pbs.twimg.com/amplify_video_thumb/2086995666971279360/img/J-KL2UhmlGnRUBV8.jpg" width="160" alt="𝐒𝐞𝐞𝐝𝐚𝐧𝐜𝐞 𝟐.𝟓 For A Hip-Hop Music Video… In"></a> | [𝐒𝐞𝐞𝐝𝐚𝐧𝐜𝐞 𝟐.𝟓 For A Hip-Hop Music Video… In](https://x.com/TopMediai/status/2086996076842631488) | Seedance 2.5 | [@TopMediai](https://x.com/TopMediai) | 0:30 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2086996076842631488) |

<sub>本类另有 64 条，见 [在线画廊](https://xianyu110.github.io/awesome-seedance-2.5/?cat=music) / `cases.json`。</sub>
<a id="compare"></a>
## ⚖️ 对比评测

32 个作品 · [在线画廊查看本类](https://xianyu110.github.io/awesome-seedance-2.5/?cat=compare)

| 预览 | 作品 | 模型 | 创作者 | 时长 | 提示词 |
|---|---|---|---|---|---|
| <a href="https://x.com/Just_sharon7/status/2088878042034868640"><img src="https://media.goodcase.ai/cases/8ca3ebd21bfe.jpg" width="160" alt="Seedance 2.5 同人对打：Sharon 大战 Sharon"></a> | [Seedance 2.5 同人对打：Sharon 大战 Sharon](https://x.com/Just_sharon7/status/2088878042034868640) | Seedance 2.5 | [@Just_sharon7](https://x.com/Just_sharon7) | 0:10 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2088878042034868640) |
| <a href="https://x.com/aisearchio/status/2084120629788479615"><img src="https://pbs.twimg.com/amplify_video_thumb/2084120520447119360/img/yXEQZ8XG8Z1o3d32.jpg" width="160" alt="Seedance 2.5 Is The Undisputed King In Terms"></a> | [Seedance 2.5 Is The Undisputed King In Terms](https://x.com/aisearchio/status/2084120629788479615) | Seedance 2.5 | [@aisearchio](https://x.com/aisearchio) | 0:30 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2084120629788479615) |
| <a href="https://x.com/WonderStudiosX/status/2084738823364219317"><img src="https://pbs.twimg.com/amplify_video_thumb/2084738722998697984/img/8tcfWxA7K4ltlNfu.jpg" width="160" alt="Raw Footage Vs. Finished Product. This Is How"></a> | [Raw Footage Vs. Finished Product. This Is How](https://x.com/WonderStudiosX/status/2084738823364219317) | Seedance 2.5 | [@WonderStudiosX](https://x.com/WonderStudiosX) | 1:49 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2084738823364219317) |
| <a href="https://x.com/opener_ai/status/2085542413729513534"><img src="https://pbs.twimg.com/amplify_video_thumb/2085541080712491008/img/XHpGFP034D7H9zSC.jpg" width="160" alt="Hailuo Minimax H3 Vs Seedance 2.5 I Actually"></a> | [Hailuo Minimax H3 Vs Seedance 2.5 I Actually](https://x.com/opener_ai/status/2085542413729513534) | Seedance 2.5 | [@opener_ai](https://x.com/opener_ai) | 0:15 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2085542413729513534) |
| <a href="https://x.com/yesand_ai/status/2084129969421357353"><img src="https://pbs.twimg.com/amplify_video_thumb/2084123482745675776/img/MZ4MYj_yO9EXaLmH.jpg" width="160" alt="'S Seedance 2.5 And 'S H3 Both Just"></a> | ['S Seedance 2.5 And 'S H3 Both Just](https://x.com/yesand_ai/status/2084129969421357353) | Seedance 2.5 | [@yesand_ai](https://x.com/yesand_ai) | 0:20 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2084129969421357353) |
| <a href="https://x.com/BrentLynch/status/2085152679601623085"><img src="https://pbs.twimg.com/amplify_video_thumb/2085152183625166848/img/QKjUMXGSkAhP1a4u.jpg" width="160" alt="Is Seedance 2.5 Really A Beast? 👺 Let'S"></a> | [Is Seedance 2.5 Really A Beast? 👺 Let'S](https://x.com/BrentLynch/status/2085152679601623085) | Seedance 2.5 | [@BrentLynch](https://x.com/BrentLynch) | 0:15 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2085152679601623085) |
| <a href="https://x.com/PixWizardry/status/2085493352502284575"><img src="https://pbs.twimg.com/amplify_video_thumb/2085492585578070016/img/JB5tv8x6ygaY59KT.jpg" width="160" alt="H3 Model Vs Seedance 2.5? Just T2V And"></a> | [H3 Model Vs Seedance 2.5? Just T2V And](https://x.com/PixWizardry/status/2085493352502284575) | Seedance 2.5 | [@PixWizardry](https://x.com/PixWizardry) | 0:10 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2085493352502284575) |
| <a href="https://x.com/hxhxhx0916/status/2110911411295748373"><img src="https://pbs.twimg.com/amplify_video_thumb/2110910614545829888/img/T0-jMgo59G91jzE2.jpg" width="160" alt="工业仓库超现实格斗慢镜对决"></a> | [工业仓库超现实格斗慢镜对决](https://x.com/hxhxhx0916/status/2110911411295748373) | Seedance 2.5 | [@hxhxhx0916](https://x.com/hxhxhx0916) | 0:15 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2110911411295748373) |
| <a href="https://x.com/yesand_ai/status/2084129980351656404"><img src="https://pbs.twimg.com/amplify_video_thumb/2084126097067900928/img/rFm5vdw48WE-ZVqI.jpg" width="160" alt="Seedance 2.5 Vs Minimax H3 Prompt Skateboarding City"></a> | [Seedance 2.5 Vs Minimax H3 Prompt Skateboarding City](https://x.com/yesand_ai/status/2084129980351656404) | Seedance 2.5 | [@yesand_ai](https://x.com/yesand_ai) | 0:15 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2084129980351656404) |
| <a href="https://x.com/yesand_ai/status/2084129993052021093"><img src="https://pbs.twimg.com/amplify_video_thumb/2084128531244838913/img/GpQP1JpafQx_jAT4.jpg" width="160" alt="Seedance 2.5 Vs Minimax H3 Prompt Time-Lapse Effect"></a> | [Seedance 2.5 Vs Minimax H3 Prompt Time-Lapse Effect](https://x.com/yesand_ai/status/2084129993052021093) | Seedance 2.5 | [@yesand_ai](https://x.com/yesand_ai) | 0:05 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2084129993052021093) |
| <a href="https://x.com/yesand_ai/status/2084130823054201207"><img src="https://pbs.twimg.com/amplify_video_thumb/2084130732625256448/img/hbSXcuaeoizxxk-p.jpg" width="160" alt="Seedance 2.5 Vs Minimax H3 Prompt Gravity-Style Space"></a> | [Seedance 2.5 Vs Minimax H3 Prompt Gravity-Style Space](https://x.com/yesand_ai/status/2084130823054201207) | Seedance 2.5 | [@yesand_ai](https://x.com/yesand_ai) | 0:10 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2084130823054201207) |
| <a href="https://x.com/atlas_cloud_ai/status/2084828944436711679"><img src="https://pbs.twimg.com/amplify_video_thumb/2084828463828185088/img/wufRZmZfxKKe1vXs.jpg" width="160" alt="Seedance 2.0 Vs Seedance 2.5 Vs Minimax H3"></a> | [Seedance 2.0 Vs Seedance 2.5 Vs Minimax H3](https://x.com/atlas_cloud_ai/status/2084828944436711679) | Seedance 2.5 | [@atlas_cloud_ai](https://x.com/atlas_cloud_ai) | 0:20 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2084828944436711679) |

<sub>本类另有 20 条，见 [在线画廊](https://xianyu110.github.io/awesome-seedance-2.5/?cat=compare) / `cases.json`。</sub>
<a id="other"></a>
## 🧩 其他（趣味 / 平台试水）

15 个作品 · [在线画廊查看本类](https://xianyu110.github.io/awesome-seedance-2.5/?cat=other)

| 预览 | 作品 | 模型 | 创作者 | 时长 | 提示词 |
|---|---|---|---|---|---|
| <a href="https://x.com/Zarnab_with_Ai/status/2109964438225002843"><img src="https://pbs.twimg.com/amplify_video_thumb/2109964284637966336/img/eJ9XMBV5mEIF9m6c.jpg" width="160" alt="3D 萌娃字母玩具玩耍"></a> | [3D 萌娃字母玩具玩耍](https://x.com/Zarnab_with_Ai/status/2109964438225002843) | Seedance 2.5 | [@Zarnab_with_Ai](https://x.com/Zarnab_with_Ai) | 0:18 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2109964438225002843) |
| <a href="https://x.com/Ruslanchain/status/2110473985292931429"><img src="https://pbs.twimg.com/amplify_video_thumb/2110473959749677056/img/TR_eal20CDj896tm.jpg" width="160" alt="攀爬巨型火箭竖屏纪录片风"></a> | [攀爬巨型火箭竖屏纪录片风](https://x.com/Ruslanchain/status/2110473985292931429) | Seedance 2.5 | [@Ruslanchain](https://x.com/Ruslanchain) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2110473985292931429) |
| <a href="https://x.com/samOliveroh8j/status/2110937123201355920"><img src="https://pbs.twimg.com/amplify_video_thumb/2110937089097560064/img/jPDBd3n2k8jKpkC6.jpg" width="160" alt="撕裂旧照修复俯拍档案质感"></a> | [撕裂旧照修复俯拍档案质感](https://x.com/samOliveroh8j/status/2110937123201355920) | Seedance 2.5 | [@samOliveroh8j](https://x.com/samOliveroh8j) | 0:10 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2110937123201355920) |
| <a href="https://x.com/Deosmith123/status/2111795920329216123"><img src="https://pbs.twimg.com/amplify_video_thumb/2111795895482359809/img/7lMRHjC1-bMHxVwz.jpg" width="160" alt="雨夜警犬湿毛低角度特写"></a> | [雨夜警犬湿毛低角度特写](https://x.com/Deosmith123/status/2111795920329216123) | Seedance 2.5 | [@Deosmith123](https://x.com/Deosmith123) | 0:10 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2111795920329216123) |
| <a href="https://x.com/Alanamahim779/status/2111796019252072907"><img src="https://pbs.twimg.com/amplify_video_thumb/2111795986930819072/img/tFzwfuJfQXoNjCj-.jpg" width="160" alt="公路骑行者卡入脚踏加速"></a> | [公路骑行者卡入脚踏加速](https://x.com/Alanamahim779/status/2111796019252072907) | Seedance 2.5 | [@Alanamahim779](https://x.com/Alanamahim779) | 0:10 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2111796019252072907) |
| <a href="https://x.com/Arkmathew/status/2111815830736638067"><img src="https://pbs.twimg.com/amplify_video_thumb/2111815803595374592/img/7fktX330kSF8F_5W.jpg" width="160" alt="铁匠锻造红热马蹄铁过肩特写"></a> | [铁匠锻造红热马蹄铁过肩特写](https://x.com/Arkmathew/status/2111815830736638067) | Seedance 2.5 | [@Arkmathew](https://x.com/Arkmathew) | 0:10 | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#2111815830736638067) |
| <a href="https://github.com/AtlasCloudAI/awesome-seedance-2.5-prompts-skills#prompt-sd25cap_001"><img src="https://xianyu110.github.io/awesome-seedance-2.5/assets/covers/atlas/sd25cap_001.jpg" width="160" alt="Extended Scene: Warm Living Room Life"></a> | [Extended Scene: Warm Living Room Life](https://github.com/AtlasCloudAI/awesome-seedance-2.5-prompts-skills#prompt-sd25cap_001) | Seedance 2.5 | [@ByteDance_Seedance](https://x.com/ByteDance_Seedance) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#sd25cap_001) |
| <a href="https://github.com/AtlasCloudAI/awesome-seedance-2.5-prompts-skills#prompt-sd25cap_002"><img src="https://xianyu110.github.io/awesome-seedance-2.5/assets/covers/atlas/sd25cap_002.jpg" width="160" alt="Gecko Escape Plan: Audio Reference"></a> | [Gecko Escape Plan: Audio Reference](https://github.com/AtlasCloudAI/awesome-seedance-2.5-prompts-skills#prompt-sd25cap_002) | Seedance 2.5 | [@ByteDance_Seedance](https://x.com/ByteDance_Seedance) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#sd25cap_002) |
| <a href="https://github.com/AtlasCloudAI/awesome-seedance-2.5-prompts-skills#prompt-sd25cap_003"><img src="https://xianyu110.github.io/awesome-seedance-2.5/assets/covers/atlas/sd25cap_003.jpg" width="160" alt="Headphone Ad: Cinematic Motion And Rhythm Transfer"></a> | [Headphone Ad: Cinematic Motion And Rhythm Transfer](https://github.com/AtlasCloudAI/awesome-seedance-2.5-prompts-skills#prompt-sd25cap_003) | Seedance 2.5 | [@ByteDance_Seedance](https://x.com/ByteDance_Seedance) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#sd25cap_003) |
| <a href="https://github.com/AtlasCloudAI/awesome-seedance-2.5-prompts-skills#prompt-sd25cap_004"><img src="https://xianyu110.github.io/awesome-seedance-2.5/assets/covers/atlas/sd25cap_004.jpg" width="160" alt="One-Shot Journey Through Time"></a> | [One-Shot Journey Through Time](https://github.com/AtlasCloudAI/awesome-seedance-2.5-prompts-skills#prompt-sd25cap_004) | Seedance 2.5 | [@ByteDance_Seedance](https://x.com/ByteDance_Seedance) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#sd25cap_004) |
| <a href="https://github.com/AtlasCloudAI/awesome-seedance-2.5-prompts-skills#prompt-sd25cap_005"><img src="https://xianyu110.github.io/awesome-seedance-2.5/assets/covers/atlas/sd25cap_005.jpg" width="160" alt="Martial Scene Swap: Cold Weapon Duel"></a> | [Martial Scene Swap: Cold Weapon Duel](https://github.com/AtlasCloudAI/awesome-seedance-2.5-prompts-skills#prompt-sd25cap_005) | Seedance 2.5 | [@ByteDance_Seedance](https://x.com/ByteDance_Seedance) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#sd25cap_005) |
| <a href="https://github.com/AtlasCloudAI/awesome-seedance-2.5-prompts-skills#prompt-sd25cap_006"><img src="https://xianyu110.github.io/awesome-seedance-2.5/assets/covers/atlas/sd25cap_006.jpg" width="160" alt="Complex Emotions In Theater Audience"></a> | [Complex Emotions In Theater Audience](https://github.com/AtlasCloudAI/awesome-seedance-2.5-prompts-skills#prompt-sd25cap_006) | Seedance 2.5 | [@ByteDance_Seedance](https://x.com/ByteDance_Seedance) | — | [提示词](https://xianyu110.github.io/awesome-seedance-2.5/#sd25cap_006) |

<sub>本类另有 3 条，见 [在线画廊](https://xianyu110.github.io/awesome-seedance-2.5/?cat=other) / `cases.json`。</sub>

## Agent Skills

本仓库同时提供可安装的 **Agent Skills**（Claude Code / Codex / Cursor）：

```bash
npx skills add xianyu110/awesome-seedance-2.5
```

- 导演总控与主题技能见 `skills/`（含 cinematic / lifestyle / character / fantasy / commercial / music 等**分类技能包**，内附 `prompts/` 精选公开提示词）。
- 安装说明与 marketplace 清单：`.claude-plugin/marketplace.json` · `skills/catalog.json`
- 画廊索引技能：`seedance-25-gallery-index` 指向本仓库完整 `cases.json`

## 来源仓库

| 来源 | 说明 |
|---|---|
| [LearnPrompt/awesome-seedance](https://github.com/LearnPrompt/awesome-seedance) | 证据链案例库 |
| [BeatAPI/awesome-seedance-2-5-prompts](https://github.com/BeatAPI/awesome-seedance-2-5-prompts) | 2.5 提示词+成片 |
| [AtlasCloudAI/awesome-seedance-2.5-prompts-skills](https://github.com/AtlasCloudAI/awesome-seedance-2.5-prompts-skills) | 2.5 提示词库（本轮主增量，仅收有封面条目） |
| [EvoLinkAI/awesome-seedance-2.5-guide](https://github.com/EvoLinkAI/awesome-seedance-2.5-guide) | 官方演示素材+提示词 |
| X 原帖 | 创作者公开提示词 |

## 数据

- 机器可读：[`cases.json`](cases.json)（1174 条）
- 在线画廊：[https://xianyu110.github.io/awesome-seedance-2.5/](https://xianyu110.github.io/awesome-seedance-2.5/)
- 更新于 2026-10-22 12:00 (UTC+8)

## License

案例版权归原作者；仓库整理与文档采用 [MIT](LICENSE)。

---

### awesome-video-prompts

> 原始仓库：[xianyu110/awesome-video-prompts](https://github.com/xianyu110/awesome-video-prompts) · 本总库已去除装饰性徽章并统一排版，提示词内容保留原样。

<a id="readme-top"></a>

> 分镜关键帧、封面图和视觉预研可配合 [GPT Image 2](https://gptimage2.asia/) 先做在线生图/图片编辑，再扩展成视频提示词。

---
<a id="prompt-toc"></a>
## 📖 案例目录
*   [案例 50：人类与未来家居界面互动 ](#prompt-50)
*   [案例 49：一支小队艰难地穿越冰脊对峙怪兽 ](#prompt-49)
*   [案例 48：女子触摸一道明亮的金色弧线 ](#prompt-48)
*   [案例 47：蜜蜂惊慌失措地全速穿过大学走廊 ](#prompt-47)
*   [案例 46：黏土动画比尔博·巴金斯走过一座金山 ](#prompt-46)
*   [案例 45：粘土动画库珀身着雕刻的飞行服 ](#prompt-45)
*   [案例 44：黏土动画《哈利·波特》探出火车窗外 ](#prompt-44)
*   [案例 43：男人沿着一条漆黑的小巷奔跑 ](#prompt-43)
*   [案例 42：PS5控制器组装 ](#prompt-42)
*   [案例 41：中国女性介绍音箱产品 ](#prompt-41)
*   [案例 40：GTA、宝可梦、马里奥赛车 ](#prompt-40)
*   [案例 39：复仇者联盟，指环王，变形金刚 ](#prompt-39)
*   [案例 38：开箱-淡粉色卧室 ](#prompt-38)
*   [案例 37：开箱-Chewy ](#prompt-37)
*   [案例 36：开箱-未来主义 ](#prompt-36)
*   [案例 35：情侣看电视里的自己 ](#prompt-35)
*   [案例 34：可口可乐广告 ](#prompt-34)
*   [案例 33：ASMR火焰键盘 ](#prompt-33)
*   [案例 32：乐高星球大战 ](#prompt-32)
*   [案例 31：动漫风格的战斗 ](#prompt-31)
*   [案例 30：黑客帝国游戏 ](#prompt-30)
*   [案例 29：乐高分解为颗粒 ](#prompt-29)
*   [案例 28：开箱3 ](#prompt-28)
*   [案例 27：开箱2 ](#prompt-27)
*   [案例 26：开箱-IKEA ](#prompt-26)
*   [案例 25：行李箱快速旋转 ](#prompt-25)
*   [案例 24：电臀舞 ](#prompt-24)
*   [案例 23：NIKE广告 ](#prompt-23)
*   [案例 22：开箱1 ](#prompt-22)
*   [案例 21：开箱-亚马逊盒子 ](#prompt-21)
*   [案例 20：Vans变装 ](#prompt-20)
*   [案例 19：滑板爱好者 ](#prompt-19)
*   [案例 18：摄影师拍老虎 ](#prompt-18)
*   [案例 17：ROG电路板 ](#prompt-17)
*   [案例 16：斗牛 ](#prompt-16)
*   [案例 15：登山者到达顶峰 ](#prompt-15)
*   [案例 14：Corona科罗拉啤酒 ](#prompt-14)
*   [案例 13：Apple耳机 ](#prompt-13)
*   [案例 12：走廊里女人举起双手眨眼 ](#prompt-12)
*   [案例 11：雪人自拍 ](#prompt-11)
*   [案例 10：微型乐高世界冒险](#prompt-10)
*   [案例 9：ASMR-女人吃玻璃炸鸡腿 ](#prompt-9)
*   [案例 8：ASMR-切玻璃火龙果 ](#prompt-8)
*   [案例 7：ASMR-煎牛排滋滋作响 ](#prompt-7)
*   [案例 6：ASMR-吃乐高热狗 ](#prompt-6)
*   [案例 5：ASMR-挤压粉嫩的果冻甜甜圈 ](#prompt-5)
*   [案例 4：ASMR-男人吃融化的岩浆 ](#prompt-4)
*   [案例 3：一只公鸡跳操 ](#prompt-3)
*   [案例 2：女性在书桌前主持播客 ](#prompt-2)
*   [案例 1：ASMR-切猕猴桃 ](#prompt-1)
---
<a id="prompt-50"></a>
## 案例50 (来源 [@azed_ai](https://x.com/azed_ai/status/1966509746107871273))

**英文提示词：**
```
{
  "shot": {
    "composition": "wide establishing shots transitioning to medium orbit and macro close-up",
    "lens": "24mm for wide interior, 50mm for orbit, 90mm macro for device",
    "frame_rate": "30fps standard with subtle ramping during gesture moments",
    "camera_movement": "smooth orbital tracking around subject, gentle push-in for close-up"
  },

  "subject": {
    "description": "androgynous individual interacting with futuristic home interface",
    "wardrobe": "monochromatic high-tech loungewear with subtle metallic textures",
    "props": "transparent ripple-reactive interfaces, glass-like control device"
  },

  "scene": {
    "location": "suspended apartment overlooking neon cyberpunk cityscape",
    "time_of_day": "twilight",
    "environment": "minimalist architecture with panoramic windows, glowing neon haze outside"
  },

  "visual_details": {
    "action": "gestures in air controlling environment, responsive lighting, final close-up of device",
    "special_effects": "holographic UI, liquid ripple transitions, adaptive lighting",
    "hair_clothing_motion": "minimal motion, soft fabric flow with elegant gesturing"
  },

  "cinematography": {
    "lighting": "ambient interior glow with reactive accents, neon reflections",
    "color_palette": "cool cyans, deep purples, soft whites with glass highlights",
    "tone": "elevated, futuristic, serene"
  },

  "audio": {
    "music": "ambient synthwave with digital chimes and subtle builds",
    "ambient": "soft city hum, electronic interface whispers",
    "sound_effects": "gesture-triggered whooshes, soft chime on logo",
    "mix_level": "refined spatial mix with immersive clarity"
  },

  "dialogue": {
    "character": "",
    "line": "",
    "subtitles": false
  }
}
```

**中文提示词：**
```
{
“拍摄”：{
“构图”：“广角定场镜头过渡到中景轨道和微距特写”，
镜头：24mm 用于宽阔的内部空间，50mm 用于轨道，90mm 用于设备微距，
"frame_rate": "标准 30fps，手势动作时有细微变化",
"camera_movement": "围绕拍摄对象进行平滑的轨道跟踪，轻轻推入以进行特写"
}，

“主题”： {
“描述”：“雌雄同体个体与未来家居界面互动”，
“wardrobe”：“单色高科技家居服，带有微妙的金属质感”，
“道具”：“透明的波纹反应界面，类似玻璃的控制装置”
}，

“场景”： {
“location”：“悬浮公寓，俯瞰霓虹赛博朋克城市景观”，
"time_of_day": "黄昏",
“环境”：“极简主义建筑，全景窗户，外面霓虹闪烁”
}，

"visual_details": {
“动作”：“空中控制环境的手势，响应式照明，设备的最终特写”，
"special_effects": "全息 UI、液体波纹过渡、自适应照明",
"hair_clothing_motion": "最小的动作，柔软的织物流动，优雅的手势"
}，

“电影摄影”：{
“照明”：“带有反应性点缀和霓虹灯反射的室内环境光”，
"color_palette": "冷青色、深紫色、柔和的白色，带有玻璃亮点",
“tone”：高雅、未来主义、宁静
}，

“声音的”： {
“音乐”：“带有数字钟声和微妙构造的环境合成波”，
"ambient": "柔和的城市嗡嗡声，电子界面的低语声",
"sound_effects": "手势触发的呼呼声，标志上的轻柔铃声",
"mix_level": "精致的空间混合，沉浸式清晰度"
}，

“对话”：{
“特点”： ””，
“线”： ””，
“字幕”：false
}
}
```
https://github.com/user-attachments/assets/51191eeb-c848-4a4f-b3e3-6bdf6224c497

<a id="prompt-49"></a>
## 案例49 (来源 [@azed_ai](https://x.com/azed_ai/status/1969079543286939993))

**英文提示词：**
```
Cinematic long shot with forward tracking: In a frozen wasteland under a black sky filled with auroras, a small squad treks across an ice ridge, their footsteps crunching over ancient wreckage. Wind howls. One pauses, raising a scope. In the valley below: dozens of beasts, dormant, coiled around a shattered mech carrier. The camera slowly tracks forward as the squad descends each step heavy, uncertain. Then one of the creatures stirs. Its eyes glow. Others follow. The ice begins to crack beneath their feet. The camera pulls upward as all hell breaks loose, beasts charging up the slope, soldiers scrambling, rifles lighting up the darkness in staccato bursts.
```

**中文提示词：**
```
电影式长镜头，带前推：在一片冰冻荒原上，在极光弥漫的漆黑天空下，一支小队艰难地穿越冰脊，他们的脚步踩在古老的残骸上，发出嘎吱嘎吱的响声。狂风呼啸。其中一人停下脚步，举起瞄准镜。山谷下方：数十只野兽蛰伏，盘绕着一辆破碎的机甲运输车。随着小队每一步沉重而迷茫地下降，镜头缓慢地向前移动。然后，其中一只野兽动了动。它的眼睛闪闪发光。其他的也跟着动了起来。他们脚下的冰开始龟裂。镜头向上拉起，地狱之门打开，野兽冲上斜坡，士兵们手忙脚乱，步枪的枪声断断续续地照亮了黑暗。
```
https://github.com/user-attachments/assets/94c1e824-eb67-4645-abe4-78cad82ec3b7

<a id="prompt-48"></a>
## 案例48 (来源 [@IamEmily2050](https://x.com/IamEmily2050/status/1968877704876589314))

**英文提示词：**
```
{
  "shot": {
    "type": "single",
    "camera_motion": "slow top-down crane descend with subtle push-in (no cuts)",
    "loop_hint": "hold final 6 frames for seamless autoplay"
  },
  "subject": {
    "character": "blonde woman with a single back braid, wearing a flowing black evening dress with thigh-high slit; barefoot; goddess-ritual vibe",
    "pose": "arms outstretched overhead touching a luminous golden arc; head bowed slightly",
    "expression": "calm, reverent focus",
    "wardrobe_motion": "fabric breathes gently; hem sways from faint updraft"
  },
  "scene": {
    "environment": "black void stage with sparse floating dust motes",
    "hero_prop": "crescent-like golden light arc above her hands (liquid-light ribbon)",
    "fx": ["soft volumetric glow", "micro-particle drift", "subtle heat shimmer near arc"],
    "time_of_day": "timeless night"
  },
  "visual_details": {
    "beats": [
      {
        "time": "0.0-2.4",
        "action": "Camera descends from above; subject silhouette resolves; dormant gold arc begins to glimmer as hands make contact.",
        "focus": "top-down framing, shoulders and braid highlighted"
      },
      {
        "time": "2.4-5.4",
        "action": "Arc brightens and bends smoothly into a perfect crescent; light blooms along her arms; dust motes orbit slowly.",
        "focus": "rim highlights on skin; gentle lens bloom on the arc"
      },
      {
        "time": "5.4-8.0",
        "action": "She rises a few centimeters (levitation hint) while arc hums and stabilizes; fabric lifts softly; camera finishes push-in and settles for loop.",
        "focus": "hero tableau centered; clean negative space around figure"
      }
    ]
  },
  "cinematography": {
    "lens": "portrait 65–85mm feel, shallow depth (f/2.0)",
    "framing": "centered vertical figure; arc sits just above frame midline; low key with strong speculars",
    "exposure": "protect highlights on arc, maintain true blacks; mild roll-off on skin",
    "post": "cinematic contrast; glow bloom on arc; very light film grain; negligible chromatic aberration"
  },
  "audio": {
    "fx": [
      "low airy shimmer tied to the arc brightness",
      "soft cloth rustle on levitation",
      "sub-bass swell at 5.4s"
    ],
    "music": "minimal drone in D minor, barely rising toward the final hold",
    "dialogue": "none"
  },
  "color_palette": {
    "primary": "molten gold (#F5C76A)",
    "secondary": "amber highlights (#D69B3A)",
    "accents": "skin neutrals with warm rim",
    "background": "pure black (#000000)"
  },
  "physics_rules": [
    "dust motes drift on gentle convection; no chaotic turbulence",
    "cloth responds to continuous mild updraft; inertia preserved",
    "arc emits soft light that illuminates nearby skin and fabric with inverse-square falloff"
  ],
  "visual_rules": [
    "no text, captions, or watermarks",
    "keep background clean; no extra props",
    "avoid camera shake and excessive bloom; preserve detail in highlights",
    "maintain elegant anatomy and natural hand poses"
  ],
  "negative_prompt": [
    "cartoonish rendering",
    "overexposed arc clipping",
    "banding or posterization in blacks",
    "extra limbs or finger artifacts",
    "busy background",
    "harsh color shifts (green, magenta)"
  ],
  "metadata": {
    "mood": "sacred, poised, ascendant",
    "platform_goal": "high-readability loop thumbnail with bright gold arc framing the centered subject"
  }
}
```

**中文提示词：**
```
{
“拍摄”：{
“类型”：“单个”，
"camera_motion": "缓慢的自上而下的起重机下降，并带有微妙的推入（无剪切）",
"loop_hint": "保留最后 6 帧以实现无缝自动播放"
}，
“主题”： {
"character": "金发女子，背后扎着一条辫子，身穿飘逸的黑色晚礼服，开衩至大腿；赤脚；女神仪式感",
“姿势”：“双臂伸过头顶，触摸一道明亮的金色弧线；头部微微低垂”，
"expression": "平静、虔诚的专注",
"wardrobe_motion": "布料轻轻呼吸；衣摆因微弱的上升气流而摇摆"
}，
“场景”： {
“环境”：“黑色虚空舞台，稀疏漂浮的尘埃”，
"hero_prop": "她双手上方有一道月牙状的金色光弧（液态光带）",
"fx": ["柔和体积光晕"、"微粒漂移"、"电弧附近微妙的热闪烁"],
"time_of_day": "永恒之夜"
}，
“视觉细节”：{
"节拍": [
{
"时间": "0.0-2.4",
"action": "摄像机从上方下降；主体轮廓消失；当双手接触时，休眠的金色弧光开始闪烁。",
“焦点”：“自上而下的构图，突出肩膀和辫子”
}，
{
"时间": "2.4-5.4",
"action": "弧光明亮，平滑地弯曲成完美的新月形；光芒沿着她的手臂绽放；尘埃缓慢地旋转。",
“焦点”：“皮肤上的边缘亮点；弧线上的柔和镜头光晕”
}，
{
"时间": "5.4-8.0",
"action": "她上升了几厘米（悬浮提示），同时电弧嗡嗡作响并稳定下来；布料轻轻升起；相机完成推入并稳定下来。",
“焦点”：“英雄画面居中；清理人物周围的负空间”
}
]
}，
“电影摄影”：{
"lens": "人像 65–85mm 感觉，浅景深 (f/2. 0)" ,
"framing": "居中垂直图形；弧线位于框架中线正上方；低调且具有强烈的镜面反射",
"exposure": "保护弧光上的高光，保持真正的黑色；在皮肤上轻微衰减",
"post": "电影对比度；弧光绽放；非常轻的胶片颗粒；可忽略不计的色差"
}，
“声音的”： {
"fx": [
“低空闪烁与弧光亮度相关”，
“悬浮时柔软布料的沙沙声”，
“超低音在 5.4 秒时增强”
]，
"music": "D 小调的极简嗡嗡声，几乎没有上升到最后的停顿",
“对话”：“无”
}，
“调色板”：{
"primary": "熔融的金子 ( #F5C76A )",
"secondary": "琥珀色高光 ( #D69B3A )",
“accents”：“带有暖色边缘的中性肤色”，
“背景”：“纯黑色(#000000)"
}，
“物理规则”：[
“尘埃粒子在温和的对流中飘移；没有混乱的湍流”，
“布料对持续温和的上升气流做出反应；惯性得以保留”，
“弧光发出柔和的光线，以平方反比衰减照亮附近的皮肤和织物”
]，
"visual_rules": [
“无文字、标题或水印”，
“保持背景干净；没有多余的道具”，
“避免相机抖动和过度光晕；保留高光部分的细节”，
“保持优雅的身体结构和自然的手势”
]，
"negative_prompt": [
“卡通渲染”，
“过度曝光的弧形剪辑”，
“黑色条纹或色调分离”，
“额外的肢体或手指制品”，
“繁忙的背景”，
“严重的色彩变化（绿色、洋红色）”
]，
“元数据”：{
"mood": "神圣、泰然、上升",
"platform_goal": "高可读性的循环缩略图，以明亮的金色弧线框住中心主题"
}
}
```
https://github.com/user-attachments/assets/6b8e0a44-a042-4f9e-858a-ac4536a1f5f2

<a id="prompt-47"></a>
## 案例47 (来源 [@CharaspowerAI](https://x.com/CharaspowerAI/status/1970163711185649943))

**英文提示词：**
```
{
  "shot": {
    "composition": "tight rear POV shot directly behind frantic bee, wings vibrating violently in frame",
    "lens": "GoPro ultra-wide with extreme distortion to amplify speed",
    "frame_rate": "180fps with ramping slow-motion bursts on near collisions",
    "camera_movement": "hyper-fast forward rush with jitter, mimicking chaotic flight path"
  },
  "subject": {
    "description": "bee racing full throttle through university corridors in panic, wings shaking violently",
    "wardrobe": "",
    "props": "students dodging aside, papers and books scattering, doors slamming open"
  },
  "scene": {
    "location": "endless university hallway with fluorescent lights and lockers",
    "time_of_day": "midday rush, crowded corridors",
    "environment": "blurred faces of surprised students, moving obstacles flying past in streaks"
  },
  "visual_details": {
    "action": "bee blasts forward in straight chaotic line, barely missing heads and shoulders, narrowly escaping slamming doors and spinning around obstacles",
    "special_effects": "extreme motion blur, speed warp trails, shockwave distortion around wings, lights streaking by"
  },
  "cinematography": {
    "lighting": "harsh fluorescent lighting flickering as speed distorts space",
    "color_palette": "cool whites, blurred neon streaks, chaotic color flashes from student clothing",
    "tone": "frenetic, high-adrenaline, disorienting"
  },
  "audio": {
    "music": "fast EDM with rising tempo and heavy drops synced to near misses",
    "ambient": "chaotic corridor reverberation fading under speed",
    "sound_effects": "intense buzzing amplified, violent whooshes, crashes and startled shouts passing rapidly",
    "mix_level": "overwhelming immersive mix, pushing speed sensation"
  }
}
```

**中文提示词：**
```
{
“拍摄”：{
“构图”：“从后方近距离拍摄疯狂蜜蜂的正后方，画面中蜜蜂的翅膀剧烈颤动”，
“镜头”：“GoPro 超广角镜头，具有极强的失真度，可提高速度”，
"frame_rate": "180fps，近距离碰撞时慢动作爆发",
"camera_movement": "超快速度抖动前进，模仿混乱的飞行路径"
}，
“主题”： {
"description": "蜜蜂惊慌失措地全速穿过大学走廊，翅膀剧烈颤抖",
“衣柜”： ””，
“道具”：“学生们闪开，纸张和书籍散落一地，门砰地一声打开”
}，
“场景”： {
"location": "无尽的大学走廊，有荧光灯和储物柜",
"time_of_day": "中午高峰，走廊拥挤",
“环境”：“惊讶的学生的模糊面孔，移动的障碍物以条纹形式飞过”
}，
“视觉细节”：{
"action": "蜜蜂以混乱的直线向前飞去，几乎没有击中头部和肩膀，险些撞到关门声和在障碍物周围旋转，"
"special_effects": "极端运动模糊、速度扭曲轨迹、机翼周围的冲击波扭曲、灯光划过"
}，
“电影摄影”：{
“照明”：“刺眼的荧光灯闪烁，速度扭曲了空间”，
"color_palette": "冷白色、模糊的霓虹条纹、学生服装上混乱的色彩闪光",
“语气”：狂热、肾上腺素飙升、迷失方向
}，
“声音的”： {
"music": "快速的 EDM，节奏加快，重低音与近乎失准的音调同步",
“ambient”：“混乱的走廊混响在速度下逐渐消退”，
"sound_effects": "强烈的嗡嗡声被放大，剧烈的呼啸声、撞击声和惊叫声迅速传来",
"mix_level": "震撼沉浸式混音，极速快感"
}
}
```
https://github.com/user-attachments/assets/3c9966d0-0b39-4bff-bc0f-2baf6d104ba0

<a id="prompt-46"></a>
## 案例46 (来源 [@azed_ai](https://x.com/azed_ai/status/1970488823382790164))

**英文提示词：**
```
{
  "shot": {
    "composition": "medium-wide shot with claymation-style depth and handcrafted textures",
    "lens": "50mm virtual stop-motion lens with slight fisheye distortion",
    "frame_rate": "12fps to mimic traditional claymation pacing",
    "camera_movement": "slow dolly push-in toward Bilbo, with sudden tilt up on dragon reveal"
  },

  "subject": {
    "description": "claymation Bilbo Baggins, wide-eyed and trembling, tiptoes across a mountain of gold",
    "wardrobe": "tiny sculpted wool cloak, clay sword, hand-textured curls",
    "props": "glittered clay coins, oversized goblets, clay Arkenstone glowing subtly"
  },

  "scene": {
    "location": "Smaug’s hoarded treasure hall under the Lonely Mountain",
    "time_of_day": "dim cavern lit by fire-glow and scattered treasure reflections",
    "environment": "clay-crafted columns, soot-blackened walls, gold piles molded with finger prints"
  },

  "visual_details": {
    "action": "Bilbo freezes as a low rumble shakes the hoard and a massive clay claw emerges",
    "special_effects": "stop-motion fire breath effect using layered painted cellophane, glowing eyes frame-by-frame animated",
    "hair_clothing_motion": "subtle, jittery frame-to-frame cloak motion and expressive clay eye shifts"
  },

  "cinematography": {
    "lighting": "warm clay-fire bounce lighting mixed with cool cavern shadows",
    "color_palette": "burnt oranges, muted browns, deep shadows, with gold shimmer",
    "tone": "tense, handcrafted, whimsically eerie"
  },

  "audio": {
    "music": "orchestral clay percussion and slow string plucks with echo",
    "ambient": "distant rumbling, coin shifts, a single deep dragon breath",
    "sound_effects": "creaky stop-motion footsteps, crackling treasure slide",
    "mix_level": "ambience forward with subtle music underlay"
  },

  "dialogue": {
    "character": "Smaug (claymation voice)",
    "line": "I smell you, thief... Do not think you can hide from me.",
    "subtitles": false
  }
}
```

**中文提示词：**
```
{
“拍摄”：{
"composition": "具有黏土动画风格深度和手工制作纹理的中广角镜头",
"lens": "50mm 虚拟定格镜头，略带鱼眼失真",
"frame_rate": "12fps 模仿传统黏土动画的节奏",
"camera_movement": "缓慢的移动摄影车向比尔博推近，当巨龙现身时突然向上倾斜"
}，

“主题”： {
"description": "黏土动画比尔博·巴金斯，睁大眼睛，浑身颤抖，踮着脚尖走过一座金山",
“衣柜”：“微型雕刻羊毛斗篷、粘土剑、手工纹理卷发”，
“道具”：“闪闪发光的粘土硬币，超大高脚杯，粘土阿肯石散发着微妙的光芒”
}，

“场景”： {
"location": "孤山之下史矛革的宝藏大厅",
"time_of_day": "昏暗的洞穴被火光照亮，散落的宝藏倒影",
“环境”：“粘土制作的柱子，烟灰熏黑的墙壁，用指纹塑造的金堆”
}，

“视觉细节”：{
“动作”：“低沉的隆隆声震动了宝藏，一只巨大的粘土爪子浮现出来，比尔博僵住了”，
"special_effects": "使用分层彩绘玻璃纸制作的定格火焰吐息效果，逐帧动画呈现发光的眼睛",
"hair_clothing_motion": "微妙、抖动的逐帧斗篷运动和富有表现力的粘土眼球变化"
}，

“电影摄影”：{
“照明”：“温暖的粘土火反射照明与凉爽的洞穴阴影混合”，
"color_palette": "焦橙色、柔和的棕色、深色阴影、带有金色光泽",
“语气”：“紧张、手工制作、怪诞怪诞”
}，

“声音的”： {
"music": "管弦乐陶土打击乐和慢速弦乐拨奏，伴有回声",
"ambient": "远处的隆隆声、硬币的移动声、一声深沉的龙息",
"sound_effects": "吱吱作响的定格脚步声，噼啪作响的宝藏滑梯",
"mix_level": "氛围突出，带有微妙的音乐底色"
}，

“对话”：{
"character": "史矛革（黏土动画配音）",
"line": "我闻到你了，小偷……别以为你能躲过我的追捕。",
“字幕”：false
}
}
```
https://github.com/user-attachments/assets/d4d5acbf-7b3d-41f0-8865-ddb191189604

<a id="prompt-45"></a>
## 案例45 (来源 [@azed_ai](https://x.com/azed_ai/status/1970488757922210148))

**英文提示词：**
```
{
  "shot": {
    "composition": "top-down spinning claymation shot of the Endurance aligning with the docking station",
    "lens": "virtual macro lens with slight barrel distortion for handmade effect",
    "frame_rate": "12fps with deliberate clay flicker",
    "camera_movement": "rotational tracking around the spinning ships, tightening as docking nears"
  },

  "subject": {
    "description": "claymation Cooper in a sculpted flight suit, intensely controlling the Endurance as it rotates into place",
    "wardrobe": "tiny molded astronaut suit with moving clay tubes and helmet visor reflections",
    "props": "hand-sculpted console with blinking lights, rotating docking clamps, clay ring segments"
  },

  "scene": {
    "location": "orbit above a stylized black hole with painted light swirl backdrop",
    "time_of_day": "deep space — star-speckled black with ambient glow from distant galaxy",
    "environment": "floating clay debris, sculpted ring shadows, mini clay model of Gargantua in the distance"
  },

  "visual_details": {
    "action": "the ships spin faster, Cooper aligns them with pinpoint timing, the clamps connect in a satisfying clay click",
    "special_effects": "hand-drawn star trails, layered glow from the black hole, clay particles flung by centrifugal motion",
    "hair_clothing_motion": "helmet strap sways inside the capsule, clay fingers twitch on the controls"
  },

  "cinematography": {
    "lighting": "subtle clay studio-style lighting with harsh contrast from the black hole side",
    "color_palette": "matte black, dusty gray, and blue glow tones with bursts of warm orange during connection",
    "tone": "intense, handcrafted, suspenseful"
  },

  "audio": {
    "music": "claypipe organ version of Interstellar theme with chime loops",
    "ambient": "muted beeps, radio static, deep space hum",
    "sound_effects": "clicking clay clamps, creaky plastic panels, muffled breathing inside helmet",
    "mix_level": "music builds to climax with sound FX punched forward during final lock"
  },

  "dialogue": {
    "character": "Cooper (claymation voice)",
    "line": "Hold on... we’re going to dock manually.",
    "subtitles": false
  }
}
```

**中文提示词：**
```
{
“拍摄”：{
"composition": "自上而下的旋转黏土动画镜头，展现耐力号与对接站对齐的场景",
“镜头”：“带有轻微桶形失真的虚拟微距镜头，可实现手工效果”，
"frame_rate": "12fps，故意使粘土闪烁",
"camera_movement": "围绕旋转的船只进行旋转跟踪，随着对接的临近而收紧"
}，

“主题”： {
"description": "粘土动画库珀身着雕刻的飞行服，密切控制着耐力号旋转到位",
“衣柜”：“微型模制宇航服，带有移动粘土管和头盔面罩反射”，
“道具”：“手工雕刻的控制台，带有闪烁的灯光、旋转的对接夹、粘土环段”
}，

“场景”： {
“location”：“围绕风格化的黑洞运行，背景为彩绘的灯光漩涡”，
"time_of_day": "深空——星光点缀的黑色，周围散发着来自遥远星系的光芒",
“环境”：“漂浮的粘土碎片，雕刻的环形阴影，远处的 Gargantua 迷你粘土模型”
}，

“视觉细节”：{
“动作”：“飞船旋转得更快，库珀以精确的时间对准它们，夹具连接在一起，发出令人满意的粘土咔哒声”，
"special_effects": "手绘星迹、黑洞的分层辉光、离心运动甩出的粘土颗粒",
"hair_clothing_motion": "头盔带在太空舱内摇晃，粘土手指在控制器上抽搐"
}，

“电影摄影”：{
"lighting": "微妙的粘土工作室风格灯光与黑洞侧面的强烈对比",
"color_palette": "哑光黑色、灰暗灰色和蓝色光晕色调，连接时伴有暖橙色"
“tone”：“紧张、精心制作、悬念迭起”
}，

“声音的”： {
"music": "带有钟声循环的星际主题的陶土管风琴版本",
"ambient": "静音哔哔声、无线电静电噪音、深空嗡嗡声",
"sound_effects": "咔哒咔哒的粘土夹子声、吱吱作响的塑料面板声、头盔内低沉的呼吸声",
"mix_level": "音乐在最后的锁定过程中随着音效的推进而达到高潮"
}，

“对话”：{
"character": "Cooper (黏土动画配音)",
"line": "按住on...我们将手动停靠。",
“字幕”：false
}
}
```
https://github.com/user-attachments/assets/3612dee1-4641-4ded-84b2-b82a6e465c73

<a id="prompt-44"></a>
## 案例44 (来源 [@azed_ai](https://x.com/azed_ai/status/1970488692826611894))

**英文提示词：**
```
{
  "shot": {
    "composition": "sweeping wide claymation shot of the Hogwarts Express approaching the castle",
    "lens": "virtual tilt-shift clay camera with exaggerated depth",
    "frame_rate": "12fps classic stop-motion pace",
    "camera_movement": "dolly shot following train, crane-style tilt up to reveal clay Hogwarts"
  },

  "subject": {
    "description": "claymation Harry Potter leaning out of the train window, eyes wide with wonder",
    "wardrobe": "miniature sculpted robes, scarf with moving clay fringe, round glasses molded on",
    "props": "clay owl in cage, sculpted suitcase with spellbooks, hand-shaped wand in pocket"
  },

  "scene": {
    "location": "Hogwarts Express track curving beside a clay river, leading to Hogwarts castle on a hill",
    "time_of_day": "twilight with fading sculpted sky gradients",
    "environment": "rolling clay hills, fiber-clouds on strings, flickering castle windows made of translucent clay"
  },

  "visual_details": {
    "action": "train puffs clay steam as Harry gazes at the glowing castle, cloak fluttering slightly",
    "special_effects": "stop-motion light flickers in the windows, twinkling stars added frame-by-frame",
    "hair_clothing_motion": "Harry’s hair shifts subtly between frames, scarf bobs in the wind"
  },

  "cinematography": {
    "lighting": "soft clay-style ambient lighting with glowing castle highlights",
    "color_palette": "deep blues, warm golds, and hand-painted brick reds",
    "tone": "magical, nostalgic, hand-crafted"
  },

  "audio": {
    "music": "gentle clay-bell chimes and whimsical glockenspiel melody",
    "ambient": "train wheels clacking, faint owl hoot, breeze on the hill",
    "sound_effects": "soft clay footsteps, luggage bump, magical sparkle twinkles",
    "mix_level": "music-forward mix with delicate ambient textures"
  },

  "dialogue": {
    "character": "Harry Potter (child voice, claymation-style)",
    "line": "Is that... Hogwarts?",
    "subtitles": false
  }
}
```

**中文提示词：**
```
{
“拍摄”：{
“构图”：“霍格沃茨特快列车驶近城堡的广角黏土动画镜头”，
“镜头”：“具有夸张深度的虚拟移轴粘土相机”，
"frame_rate": "12fps 经典定格动画速度",
"camera_movement": "移动摄影机跟随火车拍摄，起重机式倾斜以显示粘土霍格沃茨"
}，

“主题”： {
"description": "黏土动画《哈利·波特》探出火车窗外，惊奇地睁大眼睛",
"wardrobe": "微型雕刻长袍、带有动态粘土流苏的围巾、模制圆形眼镜",
“道具”：“笼子里的粘土猫头鹰，装有咒语书的雕刻手提箱，口袋里的手形魔杖”
}，

“场景”： {
"location": "霍格沃茨特快列车轨道沿着一条粘土河蜿蜒而行，通往山上的霍格沃茨城堡",
"time_of_day": "暮色渐浓，天空的渐变色逐渐褪色",
“环境”：“起伏的粘土山丘，弦上的纤维云，由半透明粘土制成的闪烁的城堡窗户”
}，

“视觉细节”：{
"action": "火车喷出泥土蒸汽，哈利凝视着发光的城堡，斗篷微微飘动"
"special_effects": "定格动画的灯光在窗户中闪烁，闪烁的星星逐帧添加",
"hair_clothing_motion": "哈利的头发在各个画面之间微妙地移动，围巾在风中飘动"
}，

“电影摄影”：{
"lighting": "柔和的粘土风格环境照明，带有发光的城堡亮点",
"color_palette": "深蓝色、暖金色和手绘砖红色",
“tone”：“神奇、怀旧、手工制作”
}，

“声音的”： {
“音乐”：“轻柔的陶铃声和异想天开的钟琴旋律”，
"ambient": "火车车轮的咔哒声、微弱的猫头鹰鸣叫声、山上的微风",
"sound_effects": "柔软的粘土脚步声、行李碰撞声、魔法闪光闪烁",
"mix_level": "具有精致环境纹理的音乐前向混合"
}，

“对话”：{
"character": "哈利·波特（童声，黏土动画风格）",
"line": "那是...霍格沃茨吗？",
“字幕”：false
}
}
```
https://github.com/user-attachments/assets/2c9f1be4-5528-4fe5-b2bd-1afef2fd8bb5

<a id="prompt-43"></a>
## 案例43 (来源 [@azed_ai](https://x.com/azed_ai/status/1946245757759361491))

**英文提示词：**
```
A man runs down a dark alley at night with a gun in his hand. Handheld 35mm medium shot tracks behind him, then whip-pans as he checks a corner. Dim streetlights, rising steam, cold breath. Slow motion pulse as he lifts the gun. He mutters, “Of course it had to be this alley…”
```

**中文提示词：**
```
夜里，一个男人手持枪，沿着一条漆黑的小巷奔跑。手持35毫米中景镜头在他身后跟踪，然后随着他检查街角而快速摇摄。昏暗的路灯，升腾的蒸汽，冰冷的呼吸。他举起枪，脉搏慢动作跳动。他喃喃自语：“当然是这条小巷……”
```
https://github.com/user-attachments/assets/2e48a090-4b9e-4df7-9ea4-917104bcc91b

<a id="prompt-42"></a>
## 案例42 (来源 [@CharaspowerAI](https://x.com/CharaspowerAI/status/1976686684684042371))

**英文提示词：**
```
{
  "shot": {
    "composition": "fragmented pieces of a PS5 DualSense controller assembling mid-air with zero-gravity motion and explosive impact points",
    "lens": "35mm virtual lens with fast rack focus and shallow depth of field on each part",
    "frame_rate": "1000fps during slow-motion assembly, 60fps in between",
    "camera_movement": "ultra-dynamic orbital spins, snap-zooms on triggers, inside-out fly-through of the controller body, ending in hard push-in on the completed device"
  },

  "subject": {
    "description": "PS5 DualSense controller forming from raw floating components — triggers, face buttons, analog sticks, haptic core — coming together with sonic force",
    "wardrobe": "",
    "props": "transparent trigger shells, vibrating actuator module, light bar strip, PlayStation symbols spinning before locking into buttons"
  },

  "scene": {
    "location": "digital void resembling a dark console startup space with particle fog and ambient grid lighting",
    "time_of_day": "stylized tech-space",
    "environment": "hovering digital dust, low-lying mist, energy lines pulsing with every part assembled"
  },

  "visual_details": {
    "action": "each piece enters frame like a precision missile, locking into place with sonic booms — thumbsticks spiral in, faceplate slams down with micro-explosions of light, final PlayStation logo burns in at the center — controller lands on glass surface, sending out shock ripples and lighting up its LEDs",
    "special_effects": "light trail streaks, magnetic snap FX, glitch pulses, haptic vibration simulated in slow motion, LED ignition flare",
    "hair_clothing_motion": ""
  },

  "cinematography": {
    "lighting": "pulsed spotlight bursts from above and below, reflective surfaces bouncing light off every plastic curve",
    "color_palette": "ice white, midnight black, pulse blue, reactive neon flares",
    "tone": "tech-futuristic, powerful, sleek"
  },

  "audio": {
    "music": "cinematic synthwave with layered build-ups and sharp percussive drops",
    "ambient": "low digital hum, frequency sweeps, energy pulses rising",
    "sound_effects": "clicks, pressure pops, deep magnetic lock-ins, startup chime reimagined as an impact sting",
    "mix_level": "studio-grade mix with 3D stereo positioning, sharp highs for clicks and wide low-end on impacts"
  },

  "dialogue": {
    "character": "",
    "line": "",
    "subtitles": false
  }
}
```

**中文提示词：**
```
{
“拍摄”：{
"composition": "PS5 DualSense 控制器的碎片在空中组装，具有零重力运动和爆炸性撞击点",
“镜头”：“35mm 虚拟镜头，具有快速对焦和各部分浅景深”，
"frame_rate": "慢动作组装时 1000fps，中间 60fps",
"camera_movement": "超动态轨道旋转，扳机快速缩放，控制器主体内外飞越，最后在完成的设备上用力推入"
}，

“主题”： {
"description": "PS5 DualSense 控制器由原始浮动组件（扳机键、正面按钮、模拟摇杆、触觉核心）与声波力量相结合而成",
“衣柜”： ””，
“道具”：“透明扳机壳、振动执行器模块、灯条、在锁定按钮之前旋转的 PlayStation 符号”
}，

“场景”： {
"location": "数字虚空类似于带有粒子雾和环境网格照明的黑暗控制台启动空间",
"time_of_day": "风格化的科技空间",
“环境”：“悬浮的数字尘埃，低洼的薄雾，能量线随着每个部件的组装而脉动”
}，

“视觉细节”：{
“动作”：“每个部件都像一枚精确的导弹一样进入画面，在音爆中锁定到位——拇指杆盘旋而入，面板在微光爆炸中猛地落下，最后的 PlayStation 标志在中心燃烧——控制器落在玻璃表面上，发出冲击波并点亮其 LED”，
"special_effects": "光迹条纹、磁力捕捉特效、故障脉冲、慢动作模拟触觉振动、LED 点火火焰",
"hair_clothing_motion": ""
}，

“电影摄影”：{
"lighting": "脉冲聚光灯从上方和下方射出，反射面将光线从每个塑料曲线上反射回来",
"color_palette": "冰白色、午夜黑色、脉冲蓝色、反应霓虹光",
“tone”：“科技未来主义、强大、时尚”
}，

“声音的”： {
"music": "具有层次感和尖锐打击乐效果的电影合成波",
"ambient": "低数字嗡嗡声、频率扫描、能量脉冲上升",
"sound_effects": "咔哒声、压力爆裂声、深度磁锁定、启动铃声被重新想象成撞击声",
"mix_level": "录音棚级混音，具有 3D 立体声定位、清晰的点击高音和宽广的低音效果"
}，

“对话”：{
“特点”： ””，
“线”： ””，
“字幕”：false
}
}
```
https://github.com/user-attachments/assets/4a8c540d-7efb-48b7-8953-8e041fc3453f

<a id="prompt-41"></a>
## 案例41 (来源 [@hellokaton](https://x.com/hellokaton/status/1979076853341024466))

**中文提示词：**
```
tiktok 风格的影响者视频。一位年轻的中国女性举起并谈论这个产品，她用清晰的中文说到："欢迎大家来尝试我们家新出的 katon 音响，音质超一流，支持 ChatGPT"，用手机拍摄的低质量业余视频。
```
https://github.com/user-attachments/assets/35fbbc30-dac9-424d-8bd0-1d54c8240a9d

<a id="prompt-40"></a>
## 案例40 (来源 [@emollick](https://x.com/emollick/status/1946406544171569438))

**英文提示词：**
```
Please enjoy, in order: GTA, Pokemon, Mario Kart, The Witcher 3, Stardew Valley,  Tetris, Mortal Kombat, The Sims, & Death Stranding(!)
```

**中文提示词：**
```
请按顺序欣赏：GTA、宝可梦、马里奥赛车、巫师 3、星露谷物语、俄罗斯方块、真人快打、模拟人生、以及死亡搁浅(!)
```
https://github.com/user-attachments/assets/ee334512-c6c7-4deb-ad30-74e6675db52b

<a id="prompt-39"></a>
## 案例39 (来源 [@CoffeeVectors](https://x.com/CoffeeVectors/status/1946596924313772117))

**英文提示词：**
```
Avengers, Lord of the Rings, Transformers, Harry Potter, Top Gun, Dune, Predator, Ghostbusters, Titanic, Wakanda Forever, Batman, 300
```

**中文提示词：**
```
复仇者联盟，指环王，变形金刚，哈利波特，壮志凌云，沙丘，掠食者，捉鬼敢死队，泰坦尼克号，瓦坎达永远，蝙蝠侠，300
```
https://github.com/user-attachments/assets/f4d16caa-bc10-4fd2-942b-431804ea15ce

<a id="prompt-38"></a>
## 案例38 (来源 [@venturetwins](https://x.com/venturetwins/status/1946641844005490809))

**英文提示词：**
```
{ "description": "Photorealistic cinematic shot of an empty pastel-pink bedroom with white wood floors and soft daylight streaming in. A sealed Hello Kitty box with a pink bow sits in the center. It wiggles, then bursts open in a bright, sparkly puff. The room transforms instantly No text.", 
"style": "photorealistic cinematic", 
"camera": "fixed wide angle, front-facing for symmetrical reveal", 
"lighting": "soft, diffused natural light with subtle pink glow accents", 
"room": "blank pastel bedroom transformed into a Hello Kitty sanctuary", 
"elements": [ "Hello Kitty box (logo and bow visible)", "Hello Kitty bedding and pillows", 
"plushies (Hello Kitty, My Melody, Cinnamoroll, Kuromi)", "wall art or framed posters", "floating shelves with figurines and pastel accessories", "vanity with mirror and pink chair", "Hello Kitty lamp or neon sign", "heart rug or fluffy floor mat", "bow-shaped throw pillows" ], 
"motion": "box opens, cute Sanrio items explode out and assemble rapidly and precisely", "ending": "soft, cozy Hello Kitty room glowing with pink warmth and charm", 
"text": "none", 
"keywords": [ "16:9", "Hello Kitty", "Sanrio", "pastel bedroom", "fast assembly", "no text", "photorealistic", "pink explosion", "cozy kawaii" 
] 
}
```

**中文提示词：**
```
{ "description": "一张空旷的淡粉色卧室的逼真电影镜头拍摄照片，白色木地板和柔和的日光流进。一个系着粉色蝴蝶结的密封 Hello Kitty 盒子坐在中间。它晃动了一下，然后在一个明亮、闪亮的爆炸中打开。房间瞬间变化，没有文字。", 
"style": "逼真电影风格", 
"camera": "固定广角，正面拍摄以对称揭示"
"光线": "柔和、散射的自然光，带有微妙的粉色光晕点缀", 
"房间": "空白的淡粉色卧室转变为 Hello Kitty 圣地", 
"元素": [ "Hello Kitty 盒子（标志和蝴蝶结可见）", "Hello Kitty 床品和枕头", 
"毛绒玩具（Hello Kitty、My Melody、Cinnamoroll、Kuromi）", "墙画或装裱海报", "带有摆件和淡粉色装饰品的悬浮架", "带镜子和粉色椅子的梳妆台", "Hello Kitty 灯或霓虹灯牌", "心形地毯或蓬松的地垫", "蝴蝶结形状的抱枕" ],
"motion": "盒子打开，可爱的三丽鸥商品爆炸般飞出并迅速精确地组装起来", "ending": "柔和温馨的 Hello Kitty 房间散发着粉色温暖与魅力", 
"text": "无", 
"keywords": [ "16:9", "Hello Kitty", "三丽鸥", "淡彩色卧室", "快速组装", "无文字", "照片级真实", "粉色爆炸", "舒适可爱" ]
] 
}
```
https://github.com/user-attachments/assets/dab6310f-773b-467b-8c34-bad66ab0f1c4

<a id="prompt-37"></a>
## 案例37 (来源 [@venturetwins](https://x.com/venturetwins/status/1946582970380501122))

**英文提示词：**
```
{
"description": "Cinematic shot of a sunlit, empty kitchen. A sealed Chewy box sits in the center. It trembles, explodes open in one burst, and pet supplies rapidly assemble into place: food and water bowls, a dog bed, toys, and a bag of food. A dog runs in and flops into the bed. No text.",
"style": "cinematic",
"camera": "fixed wide angle",
"lighting": "natural warm with soft shadows",
"room": "modern kitchen with hardwood floors",
"elements": [
"Chewy box (logo visible)",
"dog food and water bowls", "
dog bed",
"dog toys (rope, ball, bone)",
"bag of dog food",
"wall hook with leash",
"dog (golden retriever)" ],
"motion": "box explodes open, dog items fly out and assemble rapidly and precisely",
"ending": "dog enters and settles happily into the bed",
"text": "none",
"keywords": [
"16:9",
"Chewy",
"pet supplies",
"fast assembly",
"dog",
"no text",
"warm lighting"
]
}
```

**中文提示词：**
```
{
"description": "阳光明媚、空旷的厨房的影棚拍摄画面。一个密封的 Chewy 盒子位于中央。它颤抖着，突然爆炸开来，宠物用品迅速组装到位：食物和水碗、狗床、玩具和一袋食物。一只狗跑进来，扑到床上。无文字。",
"风格": "电影感",
"相机": "固定广角",
"灯光": "自然温暖柔和阴影",
"房间": "现代厨房，硬木地板"
"元素": [
"Chewy 盒子（可见标志）",
"狗粮和水碗",
"狗床",
"狗玩具（绳索、球、骨头）",
"狗粮袋",
"带牵引绳的墙钩",
"狗（金毛寻回犬）" ],
"动作": "盒子爆炸打开，狗的物品飞出并迅速精确地组装起来",
"结局": "狗进入并愉快地安顿在床上",
"文字": "无",
"关键词": []
"16:9",
"Chewy",
"宠物用品",
"快速组装",
"狗",
"无文字",
"暖色调灯光"
]
}
```
https://github.com/user-attachments/assets/b84e1bc3-f4ec-4a82-a824-ad4feb498280

<a id="prompt-36"></a>
## 案例36 (来源 [@oran_ge](https://x.com/oran_ge/status/1946792652122525801))

**中文提示词：**
```
Photorealistic cinematic shot of an empty [未来主义极简风格] bedroom with white wood floors and soft daylight streaming in. A sealed [印有'Orange AI'标志的金属科技箱] sits in the center. It wiggles, then bursts open in a bright, [橙色] sparkly puff. The room transforms instantly into a [未来科技实验室] sanctuary. No text. 风格: photorealistic cinematic 镜头: fixed wide angle, front-facing for symmetrical reveal 灯光: soft, diffused natural light with subtle [橙色] glow accents 房间: blank [未来主义极简风格] bedroom transformed into a [未来科技实验室] sanctuary 核心元素: [印有'Orange AI'标志的金属科技箱] (logo and details visible) [全息数据显示屏和人体工学指挥椅] plushies ([瓦力机器人模型], [MOSS核心单元模型], [大白模型], [塔奇克马模型]) wall art or framed posters of [J.A.R.V.I.S.界面] and their world floating shelves with figurines and [橙色] accessories vanity with mirror and [橙色] chair [AI实验室] lamp or a neon sign of a [大脑神经元符号] [电路板图案] rug or fluffy floor mat [机器人头盔]-shaped throw pillows 动态: [印有'Orange AI'标志的金属科技箱] opens, themed [人工智能] items explode out and assemble rapidly and precisely, [一只拟人化的橘子出现在桌前对着麦克风说话] 结局: soft, cozy [未来科技实验室] room glowing with [橙色] warmth and [智能与创新] charm 文本: none 关键词: 16:9, [人工智能], [科幻电影], [橙色] bedroom, fast assembly, no text, photorealistic, [橙色] explosion, [智能与创新]
```
https://github.com/user-attachments/assets/885e67a5-84b7-4d5e-901e-a0b10cbe3192

<a id="prompt-35"></a>
## 案例35 (来源 [@umesh_ai](https://x.com/umesh_ai/status/1946640269451083971))

**英文提示词：**
```
A warmly lit living room at night, seen from an angle that shows the couple on a couch and part of the television screen. They sit relaxed, in the soft glow of a table lamp, surrounded by cozy decor blankets, a coffee table with snacks. The TV plays an indistinct show until it abruptly flickers. The screen now displays a live feed of the exact living room, same lighting, same posture, same moment. The couple stares in disbelief as they recognize themselves onscreen. The woman gasps, clutching the man’s arm. The candlelight trembles. They remain frozen, disturbed by the uncanny reflection.
```

**中文提示词：**
```
一个夜晚温暖明亮的客厅，从能看到沙发上情侣和部分电视屏幕的角度拍摄。他们放松地坐着，被桌灯柔和的光芒包围，周围是舒适的装饰毯子、摆满零食的咖啡桌。电视播放着模糊不清的节目，突然闪烁了一下。屏幕现在显示的是这个客厅的实时画面，同样的光线，同样的姿势，同样的时刻。情侣们难以置信地认出屏幕上的自己。女人倒吸一口冷气，抓住男人的手臂。烛光摇曳。他们僵住，被这诡异的反影所困扰。
```
https://github.com/user-attachments/assets/be7b40ec-86e5-4a4b-9f80-a13df9bb6ee0

<a id="prompt-34"></a>
## 案例34 (来源 [@aziz4ai](https://x.com/aziz4ai/status/1946869636563185884))

**英文提示词：**
```
{
  "video_length": 8,
  "scenes": [
    {
      "start": 0.0,
      "end": 2.0,
      "visual": "A cold Coca-Cola glass bottle stands upright against a deep red gradient background. It’s covered in glistening condensation. The red bottle cap, embossed with the Coca-Cola logo, shines under a spotlight. Vapor gently rises from the base.",
      "camera": "quick dolly-in toward the bottle with a slight tilt up, shallow depth of field",
      "sound": "soft ambient fizzing, subtle whoosh as camera moves"
    },
    {
      "start": 2.0,
      "end": 3.5,
      "visual": "Close-up: the red Coca-Cola cap twists sharply and pops off with force. The cap spins in the air, showing the Coca-Cola logo in full as it rotates. Droplets fly off naturally with realistic gravity and inertia.",
      "camera": "snap zoom-in then slow-motion tracking of the cap mid-air",
      "sound": "crisp metallic twist, loud pop, carbonated hiss, followed by airy spin whoosh"
    },
    {
      "start": 3.5,
      "end": 5.5,
      "visual": "The Coca-Cola liquid flows out slightly, then wraps around the bottle in a high-speed swirl. The swirl follows a natural spiral pattern, with tiny droplets flying in all directions — rendered with realistic physics. The bottle remains still at the center.",
      "camera": "dynamic orbit shot around the bottle as liquid spins",
      "sound": "rich flowing liquid SFX, sparkling fizz buildup, airy rise"
    },
    {
      "start": 5.5,
      "end": 8.0,
      "visual": "Final wide shot: the Coca-Cola bottle stands proud in the center. Red background glows subtly. Coca-Cola logo fades in above the bottle. A voice clearly says 'Coca-Cola' as the sonic sparkle finishes. Lens flare glides across as the screen fades out.",
      "camera": "locked hero shot, slow ambient glow increase",
      "sound": "bottle clink, soft chime, then voice saying 'Coca-Cola' with natural tone"
    }
  ]
}
```

**中文提示词：**
```
{
"视频长度": 8,
"场景": [
    {
"start": 0.0,
      "end": 2.0,
      "visual": "一个冰冷的可口可乐玻璃瓶直立在深红色渐变背景前。它覆盖着闪亮的冷凝水。带有可口可乐标志的红色瓶盖在聚光灯下闪耀。瓶底有轻柔的蒸汽升起。",
      "camera": "快速向前推镜头靠近瓶子，略微向上倾斜，浅景深"
"声音": "柔和的环境气泡声，相机移动时轻微的呼啸声"
    },
    {
      "开始": 2.0,
"end": 3.5,
      "visual": "特写：红色可口可乐瓶盖猛地旋转并用力弹开。瓶盖在空中旋转，随着旋转可口可乐标志完全显现。水滴自然飞溅，具有逼真的重力和惯性效果。",
      "camera": "快速拉近后转为空中瓶盖的慢动作跟踪",
      "sound": "清脆的金属旋转声，响亮的弹开声，碳酸嘶嘶声，随后是空中的旋转呼啸声"
    },
    {
"start": 3.5,
      "end": 5.5,
"视觉": "可口可乐液体略微流出，然后以高速旋转包裹瓶身。旋转遵循自然螺旋模式，细小的液滴向四面八方飞溅——采用逼真的物理渲染。瓶子保持在中心静止。",
"相机": "围绕瓶子动态环绕拍摄，液体旋转时拍摄",
"声音": "丰富的流动液体音效，气泡积聚的嘶嘶声，轻柔的上升声"
    },
    {
"start": 5.5,
      "end": 8.0,
      "visual": "最终全景：可口可乐瓶子傲然立于画面中央。红色背景微弱发光。可口可乐标志在瓶子上方逐渐浮现。随着音效火花结束，清晰地说出'可口可乐'。镜头眩光划过，屏幕逐渐变暗。",
"camera": "锁定主角镜头，环境光缓慢增强",
      "sound": "瓶盖碰撞声，轻柔的叮铃声，随后是自然语调的‘可口可乐’声"
    }
  ]
}
```
https://github.com/user-attachments/assets/05886d84-2949-4075-a3cc-4d77e15bc0fc

<a id="prompt-33"></a>
## 案例33 (来源 [@heyglif](https://x.com/heyglif/status/1947035392496238817))

**英文提示词：**
```
{
  "shot": {
    "composition": "Extreme close-up, 135mm lens, shoulder-mounted for subtle sway",
    "camera_motion": "slow left-to-right pan with slight handheld shake",
    "frame_rate": "60fps",
    "film_grain": "slight vintage grain with digital clarity"
  },
  "subject": {
    "description": "calloused hands with soot-stained fingertips rapidly typing on burning keys",
    "wardrobe": "charcoal black hoodie sleeves pushed up to elbows",
    "character_consistency": "calloused hands with soot-stained fingertips rapidly typing on burning keys"
  },
  "scene": {
    "location": "dark forge-style desktop lit by glowing coals",
    "time_of_day": "late evening",
    "environment": "embers floating in smoky low-light haze"
  },
  "visual_details": {
    "action": "keys ignite on each press, flaring momentarily before cooling to a glow, smoke curling with every impact",
    "props": "keyboard forged from volcanic glass and ember veins",
    "physics": "realistic ember flare-up and ash behavior with particle glow diffusion"
  },
  "cinematography": {
    "lighting": "backlit ember underglow with dynamic contrast",
    "tone": "intense, elemental, darkly magical",
    "color_palette": "burnt oranges, obsidian black, crimson pulses"
  },
  "audio": {
    "dialogue": null,
    "primary_sounds": "crackles, fire pops, crunch of hot glass under fingers",
    "ambient": "deep furnace hum and distant metallic resonance",
    "environmental_details": "ash settling and faint ember crackling",
    "music": "no music",
    "technical_effects": "ASMR mic with heat-reactive reverb tail"
  },
  "style": {
    "visual_aesthetic": "fantasy realism with ASMR emphasis",
    "aspect_ratio": "16:9",
    "quality": "4K"
  }
}
```

**中文提示词：**
```
{
"shot": {
    "composition": "极近距离拍摄，135mm 镜头，肩扛式以实现轻微摇摆",
"camera_motion": "缓慢的从左到右的摇摄，带有轻微的手持晃动",
"frame_rate": "60fps",
"film_grain": "轻微的复古颗粒感与数字清晰度"
  },
"subject": {
    "description": "布满老茧的手指沾满烟灰，在燃烧的键盘上快速打字",
    "wardrobe": "煤黑色连帽衫袖子推到肘部",
    "character_consistency": "布满老茧的手指沾满烟灰，在燃烧的键盘上快速打字"
  },
"场景": {
"地点": "由发光煤炭照亮的黑暗锻造风格桌面",
"一天中的时间": "深夜",
"环境": "火星在烟雾弥漫的低光薄雾中漂浮"
  },
"视觉细节": {
"动作": "每次按键时钥匙都会点燃，短暂闪烁后冷却成微光，每次撞击都有烟雾盘旋"
"props": "火山玻璃锻造的键盘，带有余烬脉络",
    "physics": "逼真的余烬爆发和灰烬行为，带有粒子光晕扩散"
  },
  "cinematography": {
"lighting": "逆光下的余烬辉光，动态对比强烈",
    "tone": "激烈，原始，暗黑魔法感",
    "color_palette": "焦橙色，黑曜石黑，深红脉冲"
  },
"audio": {
"dialogue": null,
"primary_sounds": "噼啪声，火焰爆裂声，手指下热玻璃的碎裂声",
"ambient": "深重的炉火嗡鸣声和遥远的金属共鸣声",
"环境细节": "灰烬沉降和微弱的余烬噼啪声",
    "音乐": "无音乐",
    "技术特效": "ASMR 麦克风配带热反应混响尾音"
  },
"style": {
    "visual_aesthetic": "奇幻写实风格，强调 ASMR 效果",
    "aspect_ratio": "16:9",
    "quality": "4K"
  }
}
```
https://github.com/user-attachments/assets/9339d8aa-31a7-4c29-8279-9936eb62076e

<a id="prompt-32"></a>
## 案例32 (来源 [@NotPhilSledge](https://x.com/NotPhilSledge/status/1946882353709883451))

**英文提示词：**
```
{
  "description": "Photorealistic cinematic shot of a sunlit minimalist living room. A sealed LEGO Star Wars Millennium Falcon box trembles, opens, and hundreds of detailed gray, silver, and blue LEGO pieces assemble rapidly into the iconic Millennium Falcon spacecraft—complete with rotating turrets, satellite dish, cockpit, and rear thrusters—on a large wooden table. No text.",
  "style": "photorealistic cinematic",
  "camera": "fixed overhead to capture full spacecraft layout",
  "lighting": "natural bright with soft highlights and gentle shadows",
  "room": "minimalist living room with large wooden table and neutral décor",
  "elements": [
    "LEGO Star Wars Millennium Falcon box (Star Wars logo visible)",
    "gray, silver, and blue LEGO pieces",
    "detailed Millennium Falcon body",
    "rotating gun turrets",
    "sensor dish",
    "cockpit canopy",
    "engine thrusters",
    "boarding ramp extended",
    "LEGO Star Wars minifigures (Han Solo, Chewbacca, Leia, C-3PO, R2-D2)",
    "small display of spare tools and blasters nearby"
  ],
  "motion": "box rattles, lid bursts open, bricks and plates fly out and lock together mid-air to form the Millennium Falcon, rotating turrets and sensor dish assemble dynamically, minifigures position themselves around the ship",
  "ending": "a fully assembled, iconic LEGO Millennium Falcon glistens in sunlight across the table, cockpit facing forward",
  "text": "none",
  "keywords": [
    "16:9",
    "LEGO Star Wars",
    "Millennium Falcon",
    "fast assembly",
    "photorealistic",
    "no text",
    "overhead shot",
    "bright natural lighting",
    "detailed spacecraft"
  ]
}
```

**中文提示词：**
```
{
 "描述": "阳光明媚的极简主义客厅的逼真电影镜头。一个密封的乐高星球大战千年隼盒子颤抖、打开，数百个详细的灰色、银色和蓝色乐高零件迅速组装成标志性的千年隼太空船——配有旋转炮塔、卫星天线、驾驶舱和后部推进器——放在一张大木桌上。没有文字。",
 "风格": "逼真电影"
"相机": "固定在头顶以捕捉完整航天器布局",
  "照明": "自然明亮，带有柔和高光和柔和阴影",
  "房间": "极简主义客厅，有大木桌和中性装饰",
  "元素": []
"乐高星球大战千年隼盒子（可见星球大战标志）",
"灰色、银色和蓝色的乐高零件",
"细节丰富的千年隼机身",
"旋转的炮塔"
"传感器碟",
"驾驶舱罩",
"引擎推进器",
"登机坡道展开"
"乐高星球大战小人（汉·索罗、楚巴卡、莉亚公主、C-3PO、R2-D2)",
"附近摆放着一些小工具和激光枪"
],
"动作": "盒子发出嘎嘎声，盖子突然炸开，积木和底板飞出并在空中锁在一起形成千年隼，旋转炮塔和传感器盘动态组装，小人围绕飞船定位"
"结尾": "一辆完全组装好的、标志性的乐高千年隼在阳光下闪闪发光，停在桌子上，驾驶舱朝前",
"text": "none",
"关键词": [
    "16:9"
"乐高星球大战",
"千年隼",
"快速组装",
"照片级真实感",
"没有文字",
"俯拍视角",
"明亮自然光照",
"精细的航天器"
  ]
}
```
https://github.com/user-attachments/assets/49a34403-2c6a-4fbf-a719-5feab42d3f8f

<a id="prompt-31"></a>
## 案例31 (来源 [@Artedeingenio](https://x.com/Artedeingenio/status/1946702904896684040))

**英文提示词：**
```
Anime-style combat sequence: two rivals fight in an abandoned factory — the camera bounces with each impact, handheld-style — steel sparks, crates shatter, and their final clash sends a shockwave through the walls
```

**中文提示词：**
```
动漫风格的战斗序列：两个对手在废弃工厂中战斗——摄像机随着每次撞击而晃动，手持式拍摄——钢花四溅，箱子碎裂，他们的最终碰撞在墙壁上激起冲击波
```
https://github.com/user-attachments/assets/3389b7a6-4910-4e21-8d22-31e5d5affa53

<a id="prompt-30"></a>
## 案例30 (来源 [@op7418](https://x.com/op7418/status/1947148251100319979))

**英文提示词：**
```
Classic Scene Description:At the top of a skyscraper, in a torrential downpour, Neo, having just rescued Morpheus, stays behind to cover his allies' escape, facing his nemesis, Agent Smith. When Smith draws his signature Desert Eagle and fires, Neo's latent potential as "The One" fully awakens. He no longer dodges but leans back, defying the laws of physics, as time itself seems to slow down. Bullets trail past him with a visible, rippling distortion of the air. This is the birth of the iconic "bullet time" in cinema history, symbolizing the awakening of Neo's belief in himself.
Core Characters:

Neo: At this moment, he is in the midst of his transformation from a confused programmer to the awakened savior. He wears his iconic long black trench coat and sunglasses, his expression focused and calm, filled with a newfound power and conviction.

Agent Smith: A sentient program within the Matrix, appearing in human form. His actions are efficient, cold, and relentless. He wears a standard business suit, an earpiece, and sunglasses. He is the embodiment of control and the most formidable obstacle on Neo's path to awakening.

Game Art Style: Pixel Art (16-bit Style)

Game Genre: Side-Scrolling Action Shooter

Gamified Scene Recreation: The classic "bullet time" sequence is translated into a retro pixel art aesthetic with gameplay focused on precise movement and shooting.

Visuals:The entire scene is a side-scrolling view rendered in a 16-bit pixel art style. The color palette is predominantly dark green and gray, reflecting the rainy night. Pixelated raindrops fall visibly, creating subtle reflections on the blocky rooftop tiles. The background features a low-resolution cityscape with simple, flickering pixelated neon signs written in a generic digital font. The player controls "Neo," depicted as a sprite with clear pixel definition, wearing his long black coat and sunglasses. When "Agent Smith," another similarly detailed sprite in a black suit and sunglasses, fires his weapon (represented by a small burst of pixels), the game enters a visual "bullet time" effect. While not a true slowdown of the game engine in the traditional sense of modern "bullet time," the animation of the bullets (larger, more distinct pixel shapes with a short trail of lighter pixels) becomes noticeably slower, and Neo gains a slightly increased window for movement. His dodge maneuver is a deliberate, frame-by-frame animation of him leaning back, perhaps with a slight pixelated "blur" effect to convey speed.

User Interface (UI):
Top Left: A pixelated green bar represents Neo's health. Below it, a smaller, yellow pixelated bar indicates a "Focus" meter, which might be consumed by performing special actions or entering a heightened state reminiscent of his growing powers.

Top Right: A simple pixelated score counter and possibly a combo counter that increases with rapid, successive shots.

Bottom Right: Icons representing Neo's currently equipped weapon (initially just fists, but potentially gaining access to pixelated firearms) and a numerical display of his ammo count (if applicable).

Music & Sound (Audio):

Background Music (BGM): A synthesized, chiptune rendition of a track from The Matrix soundtrack, perhaps a 16-bit interpretation of "Spybreak!" or another iconic theme, featuring driving rhythms and digitized instruments.

Sound Effects (SFX):
Blocky, digitized gunshots ("pew-pew!").
A distinct "whizz" or "zip" sound effect for the pixelated bullets as they travel through the air.
A simple "thunk" sound when a character is hit.
A brief, digitized sound effect to signify the activation of a "Focus" state.
```

**中文提示词：**
```
经典场景描述：在摩天大楼的顶层，在倾盆大雨中，刚刚救出墨菲斯的尼奥留下来掩护盟友的逃跑，面对他的宿敌史密斯特工。当史密斯抽出他标志性的沙漠之鹰并开火时，尼奥作为“The One”的潜在潜力完全觉醒。他不再躲闪，而是向后倾斜，违背物理定律，因为时间本身似乎变慢了。子弹从他身边掠过，空气中出现了明显的涟漪扭曲。这是电影史上标志性的“子弹时间”的诞生，象征着尼奥对自己的信念的觉醒。
核心人物：

尼奥：此刻，他正处于从一个迷茫的程序员到觉醒的救世主的转变之中。他穿着标志性的黑色长风衣，戴着墨镜，表情专注而平静，充满了一种新发现的力量和信念。

史密斯特工：黑客帝国中的一个有知觉的程序，以人类形态出现。他的行动高效、冷酷、无情。他穿着标准的西装，戴着耳机，戴着墨镜。他是控制的化身，也是尼奥觉醒之路上最可怕的障碍。

游戏艺术风格：像素艺术（16 位风格）

游戏类型：横向卷轴动作射击游戏

游戏化场景再现：经典的“子弹时间”序列被转化为复古像素艺术美学，游戏玩法侧重于精确移动和射击。

视觉效果：整个场景是以 16 位像素艺术风格渲染的横向卷轴视图。调色板以深绿色和灰色为主，反映了雨夜。像素化的雨滴明显落下，在块状屋顶瓦片上产生微妙的反射。背景是低分辨率的城市景观，带有简单、闪烁的像素化霓虹灯标志，以通用数字字体书写。玩家控制“Neo”，被描绘成一个像素清晰度的精灵，穿着黑色长外套，戴着墨镜。当“史密斯特工”（另一个穿着黑色西装、戴着墨镜的类似细节精灵）开火时（由一小段像素表示），游戏进入视觉“子弹时间”效果。虽然不是传统意义上的现代“子弹时间”游戏引擎的真正减速，但子弹的动画（更大、更明显的像素形状和较浅的像素的短轨迹）变得明显变慢，并且 Neo 获得了稍微增加的移动窗口。他的闪避动作是他故意向后倾斜的逐帧动画，也许带有轻微的像素化“模糊”效果来传达速度。

用户界面 （UI）：
左上：像素化的绿色条代表 Neo 的生命值。在它下面，一个较小的黄色像素条表示一个“专注”表，可以通过执行特殊动作或进入让人想起他不断增长的力量的高度状态来消耗它。

右上：一个简单的像素化分数计数器，可能还有一个组合计数器，随着快速、连续的射击而增加。

右下：代表尼奥当前装备的武器（最初只是拳头，但有可能获得像素化枪支）的图标和弹药数量的数字显示（如果适用）。

音乐和声音（音频）：

背景音乐 （BGM）：《黑客帝国》原声带中曲目的合成芯片曲演绎，可能是对“Spybreak！”或其他标志性主题的 16 位诠释，具有驱动节奏和数字化乐器。

音效 （SFX）：
块状的、数字化的枪声（“pew-pew！
像素化子弹在空中传播时发出明显的“嗖嗖”或“拉链”音效。
角色被击中时发出简单的“砰砰”声。
简短的数字化音效，表示“专注”状态的激活。
```
https://github.com/user-attachments/assets/9db52d16-6cc7-4d4b-8c94-05aecaaf3b36

<a id="prompt-29"></a>
## 案例29 (来源 [@op7418](https://x.com/op7418/status/1947136935648219329))

**中文提示词：**
```
在一个充满趣味的一镜到底镜头中，经典的乐高标志将分解为无数色彩斑斓的积木颗粒，并在空中自动拼搭成一个充满想象力的模型。

详细场景描述:

画面始于一个纯白背景前，标志性的红色方形乐高（LEGO）标志静静悬浮。整个过程将由一个流畅、不间断的镜头完成。 标志突然轻微晃动，随后“咔”的一声，它分解为“L-E-G-O”四个独立的字母积木。紧接着，这四个字母再次爆开，化作一场五彩斑斓的积木“阵雨”倾泻而下。这些红、黄、蓝、白的标准积木颗粒在空中飞舞、旋转，被一股无形的力量牵引，以极快的速度和精准度相互“咔哒、咔哒”地扣合在一起。镜头可以跟随其中一块关键积木，看它如何找到自己的位置。最终，这些积木在空中完美地拼装成一个活泼的乐高小汽车模型。

核心创意: 标志的解构与充满乐趣的重组。

镜头与运镜: 严格的一镜到底（Single take / One-shot），可以带有趣味性的轻微环绕运镜，以展现拼搭过程的动态感。

整体风格: 充满童趣、活泼、有创造力、令人满足。

灯光: 明亮、均匀、欢快的影棚灯光，让积木的色彩显得格外鲜艳。

环境: 纯白或浅灰色的极简背景，以最大限度地突出乐高积木的色彩。

核心元素:

经典的乐高标志

分解后飞舞的各色积木颗粒

空中自动拼搭的过程

最终成型的乐高模型

音效:

背景音乐: 轻快、俏皮的旋律，可使用木琴、打击乐等乐器。

特效音: 整个过程的核心是乐高积木相互扣合时清脆、悦耳、富有节奏感的“咔哒”声。

结尾: 拼搭完成的乐高模型完美地静置在画面中央。画面淡出为白色。全程无任何文字。
```
https://github.com/user-attachments/assets/f7a48546-ddf2-41a7-bd47-620d59284a5c

<a id="prompt-28"></a>
## 案例28 (来源 [@JoshuaWorth](https://x.com/JoshuaWorth/status/1946674900615516202))

**英文提示词：**
```
{
  "description": "Cinematic shot of a sun-blasted Florida garage-bedroom hybrid. A sketchy, duct-taped flat-pack crate labeled “HANDLE WITH PRAYER” rattles like it’s trying to hatch a demon, then bursts open—parts ricochet everywhere, assembling themselves into an absurd gamer-lair crowned by a neon-pink flamingo blanket on the bed. No on-screen text.",
  "style": "chaotic comedy",
  "camera": "fixed wide angle (slightly shaky, like the cam operator is dodging shrapnel)",
  "lighting": "blinding Gulf-Coast afternoon sunlight with sweaty RGB under-glow accents",
  "room": "Florida-man garage-turned-bedroom (tool chests, surfboard, gator warning sign)",
  "elements": [
    "mystery crate (HANDLE WITH PRAYER stencil)",
    "bed with neon-pink flamingo throw",
    "tool-chest nightstands",
    "lava-lamp bedside lights",
    "wardrobe built from repurposed pallet wood",
    "floating shelves holding an intimidating hot-sauce arsenal",
    "mirror with a heroic crack",
    "retro arcade poster wall art",
    "pizza-slice area rug",
    "curtains made from faded beach towels",
    "bean-bag gaming throne",
    "potted cactus wearing dollar-store sunglasses"
  ],
  "motion": "crate detonates popcorn-style; boards spin, screws zip, everything snap-locks with cartoon THWOOPS; final touch—a lone screwdriver drops from the ceiling, thunk.",
  "ending": "camera creeps in on the now-pristine, ridiculous space as a ‘SEND IT’ neon sign flickers triumphantly above the bed.",
  "text": "none (crate stencil counts as prop, not overlay)",
  "keywords": [
    "16:9",
    "Florida-man",
    "flat-pack mayhem",
    "fast assembly",
    "neon flamingo",
    "hot & cool tones"
  ]
}
```

**中文提示词：**
```
{
“description”： “佛罗里达州车库卧室混合体的电影镜头。一个标有“HANDLE WITH PRAYER”的粗略胶带扁平包装板条箱嘎嘎作响，就像它试图孵化恶魔一样，然后爆裂开来——零件到处弹跳，组装成一个荒谬的游戏玩家巢穴，床上铺着一条霓虹粉色的火烈鸟毯子。没有屏幕上的文字。
“style”： “混乱喜剧”，
“camera”： “固定广角（略微晃动，就像凸作员在躲避弹片）”，
“lighting”： “墨西哥湾沿岸午后的阳光令人眼花缭乱，带有汗流浃背的 RGB 底光点缀”，
“room”： “佛罗里达人车库改建的卧室（工具箱、冲浪板、鳄鱼警告标志）”，
“元素”： [
“神秘板条箱（HANDLE WITH PRAYER 模板）”，
“带霓虹粉色火烈鸟毯的床”，
“工具箱床头柜”，
“熔岩灯床头灯”，
“用重新利用的托盘木制成的衣柜”，
“漂浮的架子上装着令人生畏的辣酱库”，
“英勇裂纹的镜子”，
“复古街机海报墙艺术”，
“披萨片区域地毯”，
“用褪色的沙滩巾制成的窗帘”，
“豆袋游戏王座”，
“戴着一元店太阳镜的盆栽仙人掌”
],
“motion”： “板条箱引爆爆米花式;木板旋转，螺丝拉链，一切都用卡通 THWOOPS 卡扣锁;最后的润色——一把孤零零的螺丝刀从天花板上掉下来，砰的一声。
“ending”： “摄像机悄悄进入现在原始、荒谬的空间，床头上方'SEND IT'霓虹灯得意洋洋地闪烁。”
“text”： “none （crate stencil 算作 prop，而不是叠加）”，
“关键字”： [
"16:9",
“佛罗里达人”，
“扁平包装混乱”，
“快速组装”，
“霓虹火烈鸟”，
“冷热色调”
  ]
}
```
https://github.com/user-attachments/assets/b5fa36ad-9d31-4479-bb71-a34cb652e282

<a id="prompt-27"></a>
## 案例27 (来源 [@JayHygge](https://x.com/JayHygge/status/1946672756566671627))

**英文提示词：**
```
empty bedroom with a medium sized cartoon box. boxed opened and suddenly room fully furnished
```

**中文提示词：**
```
空荡荡的卧室里有一个中等大小的卡通盒子。盒装打开，突然间房间家具齐全
```
https://github.com/user-attachments/assets/4c1aa370-ce6b-4282-9765-e3733a40ecf8

<a id="prompt-26"></a>
## 案例26 (来源 [@Salmaaboukarr](https://x.com/Salmaaboukarr/status/1946530149299634618))

**英文提示词：**
```
{
  "description": "Cinematic shot of a sunlit Scandinavian bedroom. A sealed IKEA box trembles, opens, and flat pack furniture assembles rapidly into a serene, styled room highlighted by a yellow IKEA throw on the bed. No text.",
  "style": cinematic",
  "camera": "fixed wide angle",
  "lighting": "natural warm with cool accents",
  "room": "Scandinavian bedroom",
  "elements": [
    "IKEA box (logo visible)",
    "bed with yellow throw",
    "bedside tables",
    "lamps",
    "wardrobe",
    "shelves",
    "mirror",
    "art",
    "rug",
    "curtains",
    "reading chair",
    "plants"
  ],
  "motion": "box opens, furniture assembles precisely and rapidly",
  "ending": "calm, modern space with yellow IKEA accent",
  "text": "none",
  "keywords": [
    "16:9",
    "IKEA",
    "Scandinavian",
    "fast assembly",
    "no text",
    "warm & cool tones"
  ]
}
```

**中文提示词：**
```
{
“description”： “阳光明媚的斯堪的纳维亚卧室的电影镜头。一个密封的宜家盒子颤抖着打开，扁平包装的家具迅速组装成一个宁静、有风格的房间，床上放着黄色的宜家毯子。没有文字。
“style”：电影“，
“camera”： “固定广角”，
“lighting”：“自然温暖，带有冷色调”，
“room”： “斯堪的纳维亚卧室”，
“元素”： [
“宜家盒子（标志可见）”，
“带黄色毯子的床”，
“床头柜”，
“灯”，
“衣柜”，
“架子”，
“镜像”，
“艺术”，
“地毯”，
“窗帘”，
“阅读椅”，
“植物”
],
“motion”：“盒子打开，家具精确快速地组装”，
“ending”：“平静、现代的空间，带有黄色宜家的口音”，
“text”： “无”，
“关键字”： [
"16:9",
“宜家”，
“斯堪的纳维亚”，
“快速组装”，
“无文本”，
“暖色调和冷色调”
  ]
}
```
https://github.com/user-attachments/assets/6841698b-f300-4acb-81fa-4e41d9b521c5

<a id="prompt-25"></a>
## 案例25 (来源 [@Salmaaboukarr](https://x.com/Salmaaboukarr/status/1946929763030839573))

**英文提示词：**
```
{
  "description": "Cinematic editorial shot of an upright transparent suitcase in a plain white cyclorama studio. A burst of yellow mist fills the suitcase as it spins rapidly, transforming mid-spin into a solid yellow hard-shell suitcase. The camera pushes in smoothly before holding on the final form.",
  "style": "editorial cinematic",
  "camera": "precision dolly-in from 2.5m to 1.5m over 5 seconds, then static hero shot",
  "lighting": "clean, soft, and even—no visible light sources or reflections; lighting wraps naturally with minimal shadowing",
  "room": "plain infinite white cyclorama (no texture, no visible lights, seamless floor-to-wall transition)",
  "elements": [
    "transparent upright suitcase",
    "volumetric yellow mist",
    "solid yellow hard-shell suitcase with ribbed structure",
    "chrome latches and telescopic handle",
    "soft reflective white floor",
    "faint lingering mist at base"
  ],
  "motion": "yellow mist violently fills the suitcase in under 2s; suitcase spins upright on vertical axis and transforms mid-spin into solid yellow shell; spin halts cleanly; camera push-in and hold",
  "ending": "suitcase stops mid-frame in bold yellow form; mist dissipates; fade to white",
  "text": "none",
  "keywords": [
    "editorial",
    "product transformation",
    "white cyclorama",
    "clean studio",
    "yellow mist",
    "no text",
    "no humans",
    "4K",
    "minimalist"
  ]
}
```

**中文提示词：**
```
{
“description”： “在纯白色天幕工作室中拍摄直立透明手提箱的电影剪辑镜头。当行李箱快速旋转时，一阵黄色的雾气充满了行李箱，在旋转过程中变成了一个实心的黄色硬壳行李箱。相机在保持最终形状之前平稳地推入。
“style”： “编辑电影”，
“camera”： “在 5 秒内从 2.5m 精确推车进入 1.5m，然后静态英雄拍摄”，
“lighting”：“干净、柔和、均匀——没有可见的光源或反射;光线自然包裹，阴影最小“，
“room”： “Plain Infinite White Cyclorama（无纹理，无可见光，无缝落地过渡）”，
“元素”： [
“透明直立行李箱”，
“体积黄雾”，
“罗纹结构的实心黄色硬壳手提箱”，
“镀铬闩锁和伸缩手柄”，
“柔和反光白色地板”，
“底部微弱的挥之不去的雾气”
],
“motion”： “不到 2 秒，黄雾猛烈地填满了行李箱;手提箱在垂直轴上直立旋转，并将旋转中转变为实心黄色外壳;旋转干净地停止;相机推入并按住“，
“ending”： “手提箱以粗体黄色的形式停在画面中间;雾气消散;褪色为白色“，
“text”： “无”，
“关键字”： [
“社论”，
“产品改造”，
“白色天幕”，
“干净的工作室”，
“黄雾”，
“无文本”，
“没有人类”，
“4K”，
“极简主义”
]
}
```
https://github.com/user-attachments/assets/279bbdec-5324-4acc-a562-f1ab2efcb413

<a id="prompt-24"></a>
## 案例24 (来源 [@IamEmily2050](https://x.com/IamEmily2050/status/1946910756592820255))

**英文提示词：**
```
{
  "shot": {
    "composition": "waist-level medium tracking shot (focus on hips) → mid-torso push-in",
    "camera_motion": "smooth crane drop from 4 m to 1.0 m over 1 s, then gimbal sidestep left-right 40 cm each beat (follow hip sways) for remaining 7 s",
    "frame_rate": "24fps",
    "lens": "prime 40 mm throughout",
    "depth_of_field": "medium; hips sharp, background soft",
    "film_grain": 0.03
  },

  "subject": {
    "entity": "charismatic Latina hip-hop performer",
    "description": "athletic build, copper-toned skin, high velvet ponytail, holographic silver bodysuit with crystal fringes, thigh-high reflective boots; wireless mic in right hand, left hand free",
    "movement": "booty-dance isolations: knees bent 20°, pelvis pops backward on beat-one, forward on beat-two; controlled hip rolls (no leg crossing) plus three rapid twerk pulses at 3.2 Hz; shoulders stay steady to avoid torso distortion",
    "facial_expression": "confident smile, playful wink on downbeat two",
    "eyes": "smoky metallic eyeshadow catching key light"
  },

  "scene": {
    "location": "infinite white cyclorama studio (seamless wall-to-floor curve)",
    "time_of_day": "n/a (controlled studio lighting)",
    "environment_details": "polished white epoxy floor reflecting subtle pink/cyan rim lights; no crowd"
  },

  "visual_details": {
    "primary_action": "performer executes booty-dance routine for full 8 s while spitting rap hook; camera’s lateral sway syncs with hip pops",
    "secondary_motion": "thin RGB floor strips flash pink-aqua on each bass hit",
    "duration": "8s",
    "resolution": "4K",
    "special_effects": [
      "edge-lit panels sweep color across white surfaces",
      "micro-lens flares on chrome accessories",
      "sub-10 % slow-shutter smears on quickest hip pulses (safe threshold)"
    ]
  },

  "cinematography": {
    "lighting": "high-key softbox grid overhead (5600 K); magenta accent strip camera left, cyan accent camera right; gentle 0.5 s strobe on every fourth snare (≤ 0.5 stop)",
    "style": "glossy hyper-real studio aesthetic",
    "tone": "playful, high-energy"
  },

  "audio": {
    "music_track": "trap-pop beat at 190 BPM, heavy 808 sub, crisp claps on 2 & 4",
    "ambience": "subtle studio room tone (−60 LUFS)",
    "vocal_processing": "tight slapback delay (60 ms); gentle de-ess at 6 kHz"
  },

  "dialogue": {
    "spoken_lines": [
      {
        "speaker": "performer",
        "line": "Grok4 crashin' in, meltin' chips like fire,",
        "delivery": "assertive bounce, lands squarely on beat"
      },
      {
        "speaker": "performer",
        "line": "GPT-5 wired, but Grok takes it higher!",
        "delivery": "rising intonation with breathy laugh tail"
      }
    ],
    "subtitles": false
  },

  "color_palette": {
    "name": "Neon on White",
    "primary": "#FF007F",
    "secondary": "#00FFD5",
    "accents": "#C0C0C0",
    "background": "#FFFFFF"
  },

  "visual_rules": {
    "prohibited_elements": [
      "brand logos",
      "explicit nudity",
      "onscreen text overlays",
      "slow-motion exceeding 10 % stretch",
      "lens dirt or burn-in frame lines"
    ]
  }
}
```

**中文提示词：**
```
{
  "镜头": {
    "构图": "腰部水平中景跟拍（聚焦臀部）→ 向躯干中部推进",
    "相机运动": "1秒内从4米高度平稳摇臂下降至1.0米，剩余7秒内，云台随每一拍左右侧移各40厘米（跟随臀部摆动）",
    "帧率": "24帧/秒",
    "镜头": "全程使用40毫米定焦镜头",
    "景深": "中等；臀部清晰，背景虚化",
    "胶片颗粒感": 0.03
  },

  "拍摄主体": {
    "主体身份": "富有魅力的拉丁裔嘻哈表演者",
    "外形描述": "体格健硕，铜色皮肤，高束丝绒马尾辫，带水晶流苏的全息银色紧身衣，过膝反光长靴；右手持无线麦克风，左手自然下垂",
    "动作": "臀部舞蹈分离动作：膝盖弯曲20°，第一拍时骨盆向后顶，第二拍时向前顶；有控制地转动臀部（不交叉双腿），并以3.2赫兹的频率快速抖臀三次；肩膀保持稳定，避免躯干晃动",
    "面部表情": "自信的微笑，在第二拍强拍时俏皮地眨一下眼",
    "眼部": "烟熏金属色眼影在主光下闪闪发光"
  },

  "场景": {
    "地点": "无限白色环形布景工作室（墙面与地面无缝弧形衔接）",
    "时段": "不适用（受控的工作室灯光）",
    "环境细节": "抛光白色环氧地板反射出柔和的粉/青色轮廓光；无观众"
  },

  "视觉细节": {
    "主要动作": "表演者在整整8秒内完成臀部舞蹈动作，同时说唱副歌；相机的横向摆动与臀部顶动同步",
    "次要动态": "纤细的RGB地面灯带在每次贝斯响起时闪烁粉青色光芒",
    "时长": "8秒",
    "分辨率": "4K",
    "特效": [
      "边缘照明面板在白色表面扫过色彩",
      "镀铬配饰上的微镜头光晕",
      "在最快的臀部抖动动作上使用低于10%的慢快门模糊效果（安全阈值）"
    ]
  },

  "摄影": {
    "灯光": "顶部高键柔光箱网格布光（5600K）；相机左侧为品红色重点光条，右侧为青色重点光；每第四个军鼓响起时，柔和的0.5秒频闪灯亮起（≤0.5档）",
    "风格": "光泽感超写实工作室美学",
    "基调": "活泼、高能量"
  },

  "音频": {
    "音乐曲目": "190 BPM的陷阱流行节拍，厚重的808底鼓，在第2和第4拍有清晰的拍手声",
    "环境音": "轻微的工作室室内音（-60 LUFS）",
    "人声处理": "紧凑的回声延迟（60毫秒）；在6千赫兹处有柔和的去嘶音处理"
  },

  "对白": {
    "台词": [
      {
        "说话者": "表演者",
        "台词": "Grok4 强势登场，像火焰一样融化芯片，",
        "表达": "坚定有节奏，精准踩在节拍上"
      },
      {
        "说话者": "表演者",
        "台词": "GPT-5 已联网，但 Grok 更胜一筹！",
        "表达": "语调上扬，结尾带着轻快的笑声"
      }
    ],
    "字幕": 无
  },

  "色彩搭配": {
    "名称": "白色上的霓虹",
    "主色": "#FF007F（粉色）",
    "辅助色": "#00FFD5（青色）",
    "强调色": "#C0C0C0（银色）",
    "背景色": "#FFFFFF（白色）"
  },

  "视觉规则": {
    "禁止元素": [
      "品牌标识",
      "露骨裸露画面",
      "屏幕文字叠加",
      "超过10%拉伸比例的慢动作",
      "镜头污点或烙印式画框线"
    ]
  }
}
```
https://github.com/user-attachments/assets/96d204b6-74a7-4c46-8b74-06dd0ba25671

<a id="prompt-23"></a>
## 案例23 (来源 [@koldo2k](https://x.com/koldo2k/status/1946704345333932300))

**英文提示词：**
```
{
  "description": "Fixed wide-angle cinematic shot of a sunlit white backdrop. The Coca-Cola logo, drawn in flowing red script, floats midair with a soft glow. The letters begin to ripple like liquid, then collapse into a glossy red stream that spirals downward. As it coils and rises, it forms the silhouette of the classic Coca-Cola glass bottle. The bottle crystallizes into solid form, covered in condensation. A 'pssst' sound is heard as the cap pops off and fizzy bubbles rise. No text.",
  "style": "cinematic, nostalgic, sensory",
  "camera": "fixed wide angle",
  "lighting": "warm natural lighting with soft highlights and slight backlight",
  "environment": "white studio backdrop with faint texture",
  "elements": [
    "Coca-Cola logo (red script)",
    "liquid transformation stream",
    "glass Coca-Cola bottle",
    "fizz bubbles and condensation",
    "pop of the bottle cap",
    "reflections on the glass"
  ],
  "motion": {
    "type": "logo-to-liquid-to-object",
    "details": "logo ripples and melts into red stream, which forms the bottle and opens"
  },
  "ending": "The bottle stands upright, open, cold and glistening. Fade to black. No text.",
  "audio": {
    "voice_over": "none",
    "music": "gentle nostalgic acoustic strum or soft jazz piano",
    "sfx": "liquid ripple, bottle forming, fizz, bottle cap 'pssst'"
  },
  "text_overlay": "none",
  "format": "16:9",
  "keywords": [
    "Coca-Cola",
    "glass bottle",
    "liquid transformation",
    "nostalgia",
    "brand reveal",
    "cinematic"
  ]
}
```

**中文提示词：**
```
{
“description”： “修复了阳光照射的白色背景的广角电影镜头。可口可乐标志以流动的红色字体绘制，飘浮在半空中，散发着柔和的光芒。这些字母开始像液体一样荡漾，然后塌陷成一条有光泽的红色流，向下盘旋。当它盘绕和上升时，它形成了经典可口可乐玻璃瓶的轮廓。瓶子结晶成固体，被冷凝水覆盖。当盖子弹出并且起泡气泡升起时，会听到“噗噗”声。没有文字。
“style”： “电影、怀旧、感官”，
“camera”： “固定广角”，
“lighting”：“温暖的自然采光，高光柔和，背光轻微”，
“environment”： “白色工作室背景，纹理微弱”，
“元素”： [
“可口可乐标志（红色字体）”，
“液体转化流”，
“玻璃可口可乐瓶”，
“嘶嘶气泡和冷凝”，
“瓶盖的啪啪声”，
“玻璃上的倒影”
],
“运动”： {
“type”： “标志到液体到物体”，
“details”： “标志荡漾融化成红色的溪流，形成瓶子并打开”
  },
“ending”： “瓶子直立，打开，冰冷而闪闪发光。淡入黑色。没有文字。
“音频”： {
“voice_over”： “无”，
“music”： “温柔怀旧的原声弹奏或柔和的爵士钢琴”，
“sfx”： “液体波纹，瓶子成型，嘶嘶声，瓶盖'pssst'”
  },
“text_overlay”： “无”，
“格式”： “16：9”，
“关键字”： [
“可口可乐”，
“玻璃瓶”，
“液体转化”，
“怀旧”，
“品牌揭晓”，
“电影”
  ]
}
```
https://github.com/user-attachments/assets/290280be-8be6-493b-9727-e99f21c8d0c4

<a id="prompt-22"></a>
## 案例22 (来源 [@StelfieTT](https://x.com/StelfieTT/status/1946890560087666934))

**英文提示词：**
```
{
  "scene and action": "A woman stands in a completely empty kids bedroom in the morning light. A sealed box sits on the floor with the label 'Kids Room in a box'. The box rattles, then opens. Colorful, playful furniture pieces rapidly assemble , snapping, sliding, and unfolding across the room. As a bookshelf clicks into place and the bed rolls in, the girl watches calmly and says, 'Well..." and while the room finishes assembling into a bright, tidy, playful kids space takes her phone out and start scrolling and say "let[s see....husband in a box.... .",
  "camera angle": "fixed static ",
  "lighting": "natural soft morning light",
  "room": "kids bedroom",
  "ratio": "16:9",
"character" : blonde woman
"voice" : joyful and funny
  "furniture": [
    "low bed with animal-print sheets",
    "toy storage",
    "bookshelves",
    "desk and chair",
    "morning light",
    "wall decals",
    "rug",
    "plush toys",
    "bean bag",
    "child’s wardrobe",
    "curtains",
    "carton box with text Kids Room in a box"
  ],
  "action and motion": "box opens, elements move quickly into place, sliding, folding, stacking automatically",
  "keywords": [
    "kids room",
    "no text",
    "fast motion",
    "pastel tones",
    "room kids design"
  ]
}
```

**中文提示词：**
```
{
“scene and action”： “一个女人在晨光下站在一间完全空荡荡的儿童卧室里。地板上放着一个密封的盒子，上面贴着“盒子里的儿童房”的标签。盒子嘎嘎作响，然后打开。色彩缤纷、俏皮的家具在房间里迅速组装、折断、滑动和展开。当书架咔哒一声就位，床滚进来时，女孩平静地看着说，“好吧......”当房间完成组装成一个明亮、整洁、有趣的儿童空间时，她拿出手机开始滚动并说：“让我们看看......盒子里的丈夫......“，
“camera angle”： “固定静态”，
“lighting”：“自然柔和的晨光”，
“room”： “儿童卧室”，
“ratio”： “16：9”，
“角色”：金发女人
《声音》：欢乐搞笑
“家具”： [
“带动物图案床单的矮床”，
“玩具储物”，
“书架”，
“书桌椅”，
“晨光”，
“墙贴”，
“地毯”，
“毛绒玩具”，
“豆袋”，
“孩子的衣橱”，
“窗帘”，
“纸箱，上面写着盒子里的儿童房”
],
“action and motion”： “盒子打开，元素快速移动到位，自动滑动、折叠、堆叠”，
“关键字”： [
“儿童房”，
“无文本”，
“快动作”，
“柔和的色调”，
“房间儿童设计”
  ]
}
```
https://github.com/user-attachments/assets/88e7a2fe-61e9-4bb9-afb9-67b18899d2c0

<a id="prompt-21"></a>
## 案例21 (来源 [@techhalla](https://x.com/techhalla/status/1947265082653614244))

**英文提示词：**
```
{
  "scene_description": "A dull backyard seen from above. An Amazon package sits in the center. It opens instantly, triggering a fast, rhythmic transformation: sofas, pergola, fire pit, table, chairs, trees, plants, and lights blop into place, turning the space into a lush, high-end garden.",
  "visual_style": "realistic",
  "camera_movement": "aerial descent, then slow tracking-in as the garden builds",
  "main_subject": "Amazon box triggering the creation of a furnished modern garden",
  "background_setting": "residential backyard",
  "lighting_mood": "warm natural afternoon light",
  "audio_cue": "clean blop sounds for each object; soft ambient nature background"
}
```

**中文提示词：**
```
{
“scene_description”： “从上面看，一个沉闷的后院。一个亚马逊包裹位于中间。它立即打开，引发快速、有节奏的转变：沙发、凉棚、火坑、桌子、椅子、树木、植物和灯光就位，将空间变成一个郁郁葱葱的高端花园。
“visual_style”： “现实的”，
“camera_movement”： “空中下降，然后随着花园的建造而缓慢跟踪”，
“main_subject”： “亚马逊盒子触发了带家具的现代花园的创建”，
“background_setting”： “住宅后院”，
“lighting_mood”：“温暖的自然午后光”，
“audio_cue”： “每个对象的干净哔哔声;柔和的环境自然背景”
}
```
https://github.com/user-attachments/assets/67e87bc3-08f2-4f8e-98f2-4abe7fb7fe29

<a id="prompt-20"></a>
## 案例20 (来源 [@techhalla](https://x.com/techhalla/status/1947265104862474631))

**英文提示词：**
```
{ "scene_description": "A white classic Vans sneaker floats mid-air, slowly spinning. Suddenly, a burst of vibrant paint splashes across it — black and neon green. The shoe transforms instantly into a bold fashion-forward version in black with acid green details. In the blurred background, a skatepark can be seen, but the focus remains solely on the shoe.", "visual_style": "high-fashion streetwear", "camera_movement": "slow-motion rotation of the sneaker, locked-on shot with shallow depth of field", "main_subject": "Vans sneaker transforming mid-air from classic white to black and neon green", "background_setting": "blurred skatepark with ramps and urban textures", "lighting_mood": "even, soft light with focus on color contrast and texture", "audio_cue": "slow whoosh, paint burst impact, subtle tone shift at the transformation" }
```

**中文提示词：**
```
{ “scene_description”： “一双白色经典的 Vans 运动鞋漂浮在半空中，缓慢旋转。突然，一阵充满活力的油漆溅到它上面——黑色和霓虹绿。这款鞋立即转变为带有酸性绿色细节的黑色大胆时尚前卫版本。在模糊的背景中，可以看到一个滑板公园，但焦点仍然只集中在鞋子上。“， ”visual_style“： ”高级时装街头服饰“， ”camera_movement“： ”运动鞋的慢动作旋转，浅景深锁定镜头“， ”main_subject“： ”Vans 运动鞋在半空中从经典的白色转变为黑色和霓虹绿“， ”background_setting“： ”带有坡道和城市纹理的模糊滑板公园“， “lighting_mood”： “均匀、柔和的光线，注重色彩对比度和纹理”， “audio_cue”： “缓慢的嗖嗖声，油漆爆裂的冲击力，变换时微妙的色调变化” }
```
https://github.com/user-attachments/assets/102eb397-2c29-4792-93e9-ef030397f921

<a id="prompt-19"></a>
## 案例19 (来源 [@techhalla](https://x.com/techhalla/status/1947265101725114502))

**英文提示词：**
```
{ "scene_description": "A skateboarder flips a board over a set of stairs in slow motion. As the board spins, it reveals the Supreme logo underneath. The landing is hard and clean. The logo is reflected in a puddle next to the skater’s feet.", "visual_style": "gritty skate aesthetic", "camera_movement": "360 rotation during kickflip, locked-on landing", "main_subject": "Supreme board in mid-air with logo reveal", "background_setting": "concrete urban plaza", "lighting_mood": "late afternoon city shadows", "audio_cue": "board wheels, air whip, stomp, puddle ripple" }
```

**中文提示词：**
```
{ “scene_description”： “滑板手以慢动作将一块板翻转到一组楼梯上。当棋盘旋转时，它会露出下面的 Supreme 标志。着陆又硬又干净。标志反映在滑冰者脚边的水坑中。“， ”visual_style“： ”坚韧不拔的滑板美学“， ”camera_movement“： ”踢空翻时的 360 度旋转，锁定着陆“， ”main_subject“： ”半空中的至尊板，标志显现“， ”background_setting“： ”混凝土城市广场“， ”lighting_mood“： ”傍晚的城市阴影“， ”audio_cue“： ”板轮、空气鞭、跺脚、水坑涟漪“ }
```
https://github.com/user-attachments/assets/bfaddb02-617d-4eff-af9e-5a112bc2ea8e

<a id="prompt-18"></a>
## 案例18 (来源 [@techhalla](https://x.com/techhalla/status/1947265094620004700))

**英文提示词：**
```
{ "scene_description": "A photographer points a Canon EOS camera at a tiger walking slowly toward frame. The lens clicks — instantly, the scene freezes into a crystal-clear photo. The tiger disappears. Only the image remains, with the Canon logo in the bottom corner.", "visual_style": "wildlife cinematic", "camera_movement": "handheld feel, quick snap to static composition", "main_subject": "Canon camera capturing a wild animal mid-action", "background_setting": "jungle or dry grassland", "lighting_mood": "natural light with rich saturation", "audio_cue": "camera shutter snap, then ambient cutout to silence"}
```

**中文提示词：**
```
{ “scene_description”： “一位摄影师将佳能 EOS 相机对准一只慢慢走向画面的老虎。镜头咔嗒一声——瞬间，场景定格成一张水晶般清晰的照片。老虎消失了。“， ”visual_style“： ”野生动物电影“， ”camera_movement“： ”手持感觉，快速捕捉静态构图“， ”main_subject“： ”佳能相机捕捉野生动物的动作中“， ”background_setting“： ”丛林或干燥草原“， ”lighting_mood“： ”饱和度丰富的自然光“， ”audio_cue“： ”相机快门快照，然后环境切口到静音“}
```
https://github.com/user-attachments/assets/532c38cf-1055-444e-8a3e-e1d2edacef95

<a id="prompt-17"></a>
## 案例17 (来源 [@techhalla](https://x.com/techhalla/status/1947265091746844876))

**英文提示词：**
```
{ "scene_description": "A circuit board pulses with red energy. Sparks travel across its paths until they converge and explode into the ROG logo, which hovers above the board glowing in red and silver.", "visual_style": "futuristic high-tech", "camera_movement": "fast tracking over circuit paths, ending in dramatic logo reveal", "main_subject": "ROG logo forming from energy traveling across circuitry", "background_setting": "dark tech environment", "lighting_mood": "moody dark with neon red highlights", "audio_cue": "electric pulses, deep bass hum, digital spark"}
```

**中文提示词：**
```
{ “scene_description”： “电路板以红色能量脉冲。火花穿过它的路径，直到它们汇聚并爆炸成 ROG 标志，ROG 标志盘旋在电路板上方，发出红色和银色的光芒。“， ”visual_style“： ”未来派高科技“， ”camera_movement“： ”快速跟踪电路路径，以戏剧性的标志揭晓结束“， ”main_subject“： ”ROG 标志由能量穿过电路传播形成“， ”background_setting“： ”黑暗科技环境“， ”lighting_mood“： “Moody Dark with Neon Red Highlights”， “audio_cue”： “电脉冲、深沉的低音嗡嗡声、数字火花”}
```
https://github.com/user-attachments/assets/29fdc409-9d2f-4645-b2c5-87aa7005440a

<a id="prompt-16"></a>
## 案例16 (来源 [@techhalla](https://x.com/techhalla/status/1947265088391397689))

**英文提示词：**
```
{
  "scene_description": "A torero stands alone in an empty bullring, holding an ultra-slim LG TV like a shield. The screen shows a vivid, pure red. He shouts 'Hey!' and the camera cuts to a massive black bull. It charges. Right before impact, the scene cuts to solid red. The LG logo appears in white, then the words 'Pure Red'. Finally, the bull crashes through the red screen, shattering it visually.",
  "visual_style": "cinematic",
  "camera_movement": "push-in on torero, whip-pan to bull, sharp cut to red, final VFX screen break from off-screen",
  "main_subject": "torero with LG TV showing pure red, ending with bull breaking the final screen",
  "background_setting": "sunlit empty bullring",
  "lighting_mood": "golden-hour with strong contrast",
  "audio_cue": "wind, torero's shout, bull snort and charge, silence, glass break",
  "dialog": "0:04 — Torero: 'Hey!'\n0:08 — [Bull breaks screen]",
  "subtitles": "OFF"
}
```

**中文提示词：**
```
{
“scene_description”： “一个斗牛人独自站在空荡荡的斗牛场里，像盾牌一样拿着一台超薄的 LG 电视。屏幕显示鲜艳、纯净的红色。他大喊“嘿！”，镜头切换到一头巨大的黑牛。它收费。在撞击之前，场景切换为纯红色。LG 标志以白色出现，然后是“Pure Red”字样。最后，公牛冲破了红屏，在视觉上将其粉碎。
“visual_style”： “电影”，
“camera_movement”：“在托雷罗上推入，鞭打到公牛，锐切到红色，最终的视觉特效屏幕从屏幕外中断”，
“main_subject”： “torero 与 LG 电视呈现纯红色，以公牛打破最终屏幕而告终”，
“background_setting”： “阳光明媚的空斗牛场”，
“lighting_mood”：“对比强烈的黄金时段”，
“audio_cue”：“风，托雷罗的呐喊，公牛的鼻息和冲锋，寂静，玻璃破碎”，
“dialog”： “0：04 — Torero：'嘿！\n0：08 — [公牛打破屏幕]“，
“subtitles”： “关闭”
}
```
https://github.com/user-attachments/assets/6d5a4285-19c5-4431-acc1-90a4a1234e75

<a id="prompt-15"></a>
## 案例15 (来源 [@techhalla](https://x.com/techhalla/status/1947265085233102863))

**英文提示词：**
```
{ "scene_description": "A climber reaches a summit, gasping. As they raise their arms, a sudden gust of wind pushes back their hood — revealing the North Face logo on their shoulder. Quick cut to a wide shot of the climber silhouetted against the sky with the logo clear.", "visual_style": "epic outdoor documentary", "camera_movement": "POV pan + wide drone reveal", "main_subject": "North Face jacket worn during a summit achievement", "background_setting": "mountaintop above clouds", "lighting_mood": "harsh, high-altitude natural light", "audio_cue": "wind roar, breath, short dramatic swell" }
```

**中文提示词：**
```
{ “scene_description”： “登山者到达顶峰，喘着粗气。当他们举起手臂时，一阵突如其来的风将他们的兜帽推开，露出了他们肩膀上的 North Face 标志。“， ”visual_style“： ”史诗般的户外纪录片“， ”camera_movement“： ”POV 平移 + 宽无人机展示“， ”main_subject“： ”登顶成就时穿的北脸夹克“， ”background_setting“： ”云层之上的山顶“， ”lighting_mood“： ”刺眼的高海拔自然光“， ”audio_cue“： ”风咆哮，呼吸，短暂的戏剧性海浪“ }
```
https://github.com/user-attachments/assets/baf4bcee-642d-4f10-b907-f2790c4e7971

<a id="prompt-14"></a>
## 案例14 (来源 [@Ror_Fly](https://x.com/Ror_Fly/status/1947270362233761947))

**英文提示词：**
```
{ "description": "Cinematic close-up of a cold, dewy Corona bottle sitting alone on a weathered beach table. It begins to hum, vibrate. The bottle cap *pops*—and the entire environment unfolds from inside: palm trees rise, lights string themselves, speakers assemble mid-air, sand shifts into a dance floor. A DJ booth builds from driftwood. Music kicks in. A beach rave is born. No text.",
  "style": "cinematic, magical realism", "camera": "starts ultra close, zooms out and cranes overhead as the world expands", "lighting": "sunset turning to neon—golden hour into party glow", "environment": "quiet beach transforms into high-energy beach rave", "elements": [ "Corona bottle (label visible, condensation dripping)", "pop-top cap in slow motion", "exploding citrus slice", "sand morphing into dance floor", "palm trees rising", "neon lights snapping on", "DJ booth building itself", "crowd materializing mid-dance", "fire pit lighting", "surfboards as signage"], "motion": "explosion of elements from bottle, everything assembles in rapid time-lapse", "ending": "Corona bottle in foreground, beach rave in full swing behind it", "text": "none", "keywords": ["Corona", "beach party", "bottle transforms", "rave build", "sunset to night", "cinematic", "no text"] 
}
```

**中文提示词：**
```
{ “description”： “一个冰冷、露水的 Corona 瓶子独自坐在风化的沙滩桌上的电影特写镜头。它开始嗡嗡作响，振动。瓶盖“爆裂”——整个环境从里面展开：棕榈树升起，灯光串起，扬声器在半空中组装，沙子变成舞池。DJ 台是用浮木建造的。音乐开始了。海滩狂欢诞生了。没有文字。
“style”： “cinematic， magical realism”， “camera”： “随着世界的扩大，从超近距离开始，缩小并从头顶升起”， “lighting”： “夕阳变成霓虹灯——黄金时段变成派对光芒”， “environment”： “安静的海滩变成高能量的海滩狂欢”， “elements”： [ “Corona 瓶子（标签可见，冷凝水滴落）”， “慢动作弹出式盖子”， “爆炸的柑橘片”， “沙子变成舞池”， “棕榈树升起”， “霓虹灯啪啪作响”、“DJ 台建筑本身”、“舞中人群具体化”、“火坑照明”、“冲浪板作为标牌”]、“motion”： “元素从瓶子中爆炸，一切都在快速延时摄影中组装”， “ending”： “前景中的电晕瓶，后面如火如荼地进行海滩狂欢”， “text”： “none”， “keywords”： [“Corona”， “beach party”， “bottle transforms”， “rave build”， “sunset to night”， “cinematic”， “no text” ] 
}
```

https://github.com/user-attachments/assets/f64d0f07-49b6-4eef-b5ef-75d2f21d28ab

<a id="prompt-13"></a>
## 案例13 (来源 [@aziz4ai](https://x.com/aziz4ai/status/1947260745848168741))

**英文提示词：**
```
{
  "video_length": 8,
  "scenes": [
    {
      "start": 0.0,
      "end": 0.7,
      "visual": "Apple earbuds appear in flashes over black void. Each flash reveals angle: top, side, front. Particles burst with light impact.",
      "camera": "snap zooms, hard cuts",
      "sound": "tight bass drops per cut"
    },
    {
      "start": 0.7,
      "end": 2.0,
      "visual": "Case pops open mid-air. Earbuds launch out in sync with beat, glowing rim light follows motion arcs.",
      "camera": "explosive transitions, 3D spin",
      "sound": "fast-paced pulse"
    },
    {
      "start": 2.0,
      "end": 3.5,
      "visual": "Earbuds split apart mid-flight. Internal parts float, orbiting like choreography.",
      "camera": "slow-motion breakaway",
      "sound": "digital glitch rhythm"
    },
    {
      "start": 3.5,
      "end": 5.0,
      "visual": "Floating parts twist and merge into Apple logo. Logo turns pitch black, neon rim lights glow softly.",
      "camera": "cinematic orbit + pull back",
      "sound": "echoing synth + Apple tone"
    },
    {
      "start": 5.0,
      "end": 8.0,
      "visual": "Apple logo holds center with ambient glow. Background fades to deep black. Silence.",
      "camera": "static frame",
      "sound": "quiet fade-out"
    }
  ]
}
```

**中文提示词：**
```
{
“video_length”：8，
“场景”： [
    {
“开始”：0.0，
“结束”：0.7，
“visual”： “Apple 耳塞在黑色虚空中闪烁。每次闪光灯都会显示角度：顶部、侧面、正面。粒子在轻微的撞击下爆裂。
“camera”： “快照变焦，硬剪辑”，
“sound”： “每次剪辑的低音下降很紧”
    },
    {
“开始”：0.7，
“结束”：2.0，
“visual”： “箱子在半空中弹开。耳塞与节拍同步启动，发光的边缘灯跟随运动弧线。
“camera”： “爆炸性过渡，3D 旋转”，
“sound”： “快节奏的脉搏”
    },
    {
“开始”：2.0，
“结束”：3.5，
“visual”： “耳塞在飞行途中分开。内部部件漂浮，像编舞一样绕圈。
“camera”： “慢动作脱离”，
“sound”： “数字故障节奏”
    },
    {
“开始”：3.5，
“结束”：5.0，
“visual”： “浮动部件扭曲并合并成 Apple 标志。标志变成漆黑，霓虹灯边缘灯柔和地发光。
“camera”： “电影轨道 + 回拉”，
“sound”： “回声合成器+苹果音”
    },
    {
“开始”：5.0，
“结束”：8.0，
“visual”： “Apple 标志以环境光保持中心。背景逐渐变为深黑色。沉默。
“camera”： “静态帧”，
“sound”： “安静淡出”
    }
  ]
}
```
https://github.com/user-attachments/assets/d2af7ffa-8080-4a7e-820d-1a8e746f6e2c

<a id="prompt-12"></a>
## 案例12 (来源 [@IamEmily2050](https://x.com/IamEmily2050/status/1941717275628724371))

**英文提示词：**
```
{
  "shot": {
    "composition": "Medium shot, 35mm lens, shot on ARRI Alexa Mini LF, shallow depth of field, centered framing",
    "camera_motion": "static camera with slight handheld sway for liveliness",
    "frame_rate": "24fps",
    "film_grain": "subtle Kodak Vision3 250D grain overlay"
  },
  "subject": {
    "description": "A young woman with pale skin and long black wavy hair, dressed in a crisp white button-up shirt, a slim black tie, and dark tailored trousers",
    "wardrobe": "white dress shirt neatly tucked, black tie loosely knotted, dark fitted trousers, casual yet polished",
    "character_motion": "she raises both hands playfully like claws and winks with one eye, holding the pose for a beat"
  },
  "scene": {
    "location": "minimalist indoor studio hallway with matte gray walls and industrial door labeled with signage",
    "time_of_day": "midday with soft diffused light",
    "environment": "clean neutral-toned space, subtle overhead lighting, muted background for focus on subject"
  },
  "visual_details": {
    "action": "as the woman strikes her playful claw pose and winks, a pixel art character appears in the lower right corner, mimicking her motion in perfect sync with exaggerated cartoonish expression",
    "props": "visible door with white 'DO NOT OPEN' label, gray paneling, studio floor tiles"
  },
  "cinematography": {
    "lighting": "soft top-lighting with a hint of bounce to preserve facial charm and skin tone",
    "tone": "lighthearted, whimsical, charming with a touch of surreal contrast between realism and pixel art"
  },
  "audio": {
    "ambient": "soft studio room tone, faint echo of movement",
    "sound_effects": "light chime as both the woman and pixel character raise their hands, soft digital pop as pixel character appears"
  },
  "color_palette": "neutral grays with pops of black and white, slight pastel blush tones in the pixel character for warmth",
  "dialogue": {
    "character": "Woman",
    "line": "(cheerfully, winking) \"Rawr! I'm pixel-perfect!\"",
    "subtitles": false
  }
}
```

**中文提示词：**
```
{
“shot”： {
“composition”： “中景，35mm 镜头，使用 ARRI Alexa Mini LF 拍摄，浅景深，居中取景”，
“camera_motion”： “静态摄像机，手持轻微摇晃，生动活泼”，
“frame_rate”： “24fps”，
“film_grain”： “微妙的 Kodak Vision3 250D 颗粒叠加”
  },
“主题”： {
“description”： “一位年轻女子，皮肤苍白，黑色波浪长发，穿着一件清爽的白色纽扣衬衫，系着修身的黑色领带，穿着深色定制裤”，
“wardrobe”： “白色衬衫整齐地塞进去，黑色领带松散地打结，深色合身的裤子，休闲而优雅”，
“character_motion”： “她像爪子一样俏皮地举起双手，一只眼睛眨眼，保持姿势一拍”
  },
“场景”： {
“location”： “极简主义的室内工作室走廊，带有哑光灰色墙壁和标有标牌的工业门”，
“time_of_day”： “柔和漫射光的正午”，
“environment”： “干净的中性空间，微妙的头顶照明，柔和的背景，专注于主体”
  },
“visual_details”： {
“action”： “当女人摆出俏皮的爪子姿势并眨眼时，一个像素艺术人物出现在右下角，模仿她的动作与夸张的卡通表情完美同步”，
“props”： “带有白色'请勿打开'标签的可见门，灰色镶板，工作室地砖”
  },
“电影摄影”： {
“lighting”： “柔和的顶部照明，带有一丝弹性，以保持面部魅力和肤色”，
“tone”： “轻松愉快、异想天开、迷人，在现实主义和像素艺术之间带有一丝超现实主义的对比”
  },
“音频”： {
“ambient”： “柔和的工作室房间音调，微弱的运动回声”，
“sound_effects”： “当女性和像素角色都举起手时发出轻柔的蜂鸣声，当像素角色出现时发出柔和的数字爆裂声”
  },
“color_palette”： “中性灰色，带有黑白的流行效果，像素字符中略带柔和的腮红色调，以增强暖色”，
“对话”： {
“character”： “女人”，
“line”： “（欢快地，眨眼） \”Rawr！我是像素完美的！
“subtitles”： false
  }
}
```

https://github.com/user-attachments/assets/d49d432c-df2a-4a2b-86d0-389fcb6cf70e

<a id="prompt-11"></a>
## 案例11 (来源 [@IamEmily2050](https://x.com/IamEmily2050/status/1940631726507938275))

**英文提示词：**
```
{
  "shot": {
    "composition": "Medium shot, vertical format, handheld camera",
    "camera_motion": "slight natural shake",
    "frame_rate": "30fps",
    "film_grain": "none"
  },
  "subject": {
    "description": "A towering, snow-white Yeti with shaggy fur and expressive blue eyes",
    "wardrobe": "slightly oversized white T-shirt with the name 'Emily' in bold, blood-red letters across the chest"
  },
  "scene": {
    "location": "lush forest clearing",
    "time_of_day": "daytime",
    "environment": "sunlight filtering through the canopy, creating dappled light patterns on the forest floor"
  },
  "visual_details": {
    "action": "Yeti holds a smartphone on a selfie stick, speaking excitedly to the camera before letting out a dramatic scream",
    "props": "smartphone mounted on a selfie stick"
  },
  "cinematography": {
    "lighting": "natural sunlight with soft shadows",
    "tone": "lighthearted and humorous"
  },
  "audio": {
    "ambient": "rustling leaves, distant bird calls",
    "dialogue": {
      "character": "Yeti",
      "line": "Veo3 Fast is now available in the Gemini app—three videos per day! People are going to prompt me like crazy!",
      "subtitles": false
    },
    "effects": "sudden loud scream, flapping wings of startled birds"
  },
  "color_palette": "naturalistic with earthy greens and browns; bold red lettering on shirt provides contrast"
}
```

**中文提示词：**
```
{
"镜头": {
"构图": "中景，竖屏格式，手持相机",
"相机运动": "轻微自然摇晃",
"帧率": "30fps",
"胶片颗粒": "无"
},
"主体": {
"描述": "一只高大的雪白雪人，毛发蓬松，眼睛充满表现力，呈蓝色",
"服装": "略微过大的白色T恤，胸前用粗体血红色字母写着‘Emily’"
},
"场景": {
"位置": "郁郁葱葱的森林空地",
"时间": "白天",
"环境": "阳光透过树冠洒下，形成斑驳的光影模式在森林地面"
},
"视觉细节": {
"动作": "雪人拿着自拍杆上的智能手机，兴奋地对着镜头讲话，随后发出一声戏剧性的尖叫",
"道具": "安装在自拍杆上的智能手机"
},
"摄影": {
"照明": "自然阳光，柔和的阴影",
"基调": "轻松幽默"
},
"音频": {
"环境音": "沙沙的树叶声，远处的鸟鸣声",
"对白": {
"角色": "雪人",
"台词": "Veo3 Fast现在可以在Gemini应用中使用——每天三条视频！人们会疯狂地给我发提示！",
"字幕": false
},
"音效": "突然的大声尖叫，惊飞的鸟翼拍打声"
},
"色彩调色板": "自然主义风格，带有泥土般的绿色和棕色；T恤上的鲜艳红色字母提供了对比"
}
```

https://github.com/user-attachments/assets/b6fba2cb-c9de-4ed7-ad07-9c7576dafa2f

<a id="prompt-10"></a>
## 案例10 (来源 [@ZHO_ZHO_ZHO](https://x.com/ZHO_ZHO_ZHO/status/1925074523768115281))

**英文提示词：**
```
A dynamic camera glides through a miniature LEGO world, where an epic adventure unfolds. All sound effects—footsteps, explosions, cars, dragons—are created using mouth sounds by a single AI-generated voice artist. As each sound is made, the visuals instantly respond: LEGO characters jump into action, cars race, spaceships take off, volcanoes erupt. The journey moves through LEGO-built environments—city streets, underwater ruins, space stations, and lava lairs. The video is fast-paced, playful, and visually rich, like a blend between The LEGO Movie and next-gen AI storytelling. The sound-to-visual sync creates a magical, toy-driven universe where imagination controls reality.
```

**中文提示词：**
```
一个动态的摄像机穿梭于微型的乐高世界，在那里展开了一场史诗般的冒险。所有的音效——脚步声、爆炸声、汽车声、龙声——都是由一位 AI 生成的声音艺术家用口音制作的。每当一个声音被发出时，视觉效果就会立即响应：乐高角色跳入行动，汽车比赛，宇宙飞船起飞，火山爆发。旅程穿越乐高构建的环境——城市街道、水下废墟、太空站和熔岩洞穴。视频节奏快，充满趣味，视觉效果丰富，就像乐高电影和下一代AI故事讲述的结合。声音与视觉的同步创造了一个神奇的、玩具驱动的宇宙，在那里想象力控制着现实。
```
https://github.com/user-attachments/assets/88841eff-4d2c-4978-bf7d-8a06a8ec6bbe

<a id="prompt-9"></a>
## 案例9 (来源 [@azed_ai](https://x.com/azed_ai/status/1936778869362807140))

**英文提示词：**
```
Front-facing static shot, A woman enthusiastically bites into a hyper-realistic glass fried chicken leg. As it cracks delicately in her mouth, she smiles and says,  "Zero calories, zero cruelty, 100% crunch.... vegan life, baby!" Subtle ASMR crunching sounds. soft lighting, mukbang video style, playful and bizarre tone.
```

**中文提示词：**
```
正面静态画面，一位女士热情地咬下一块超逼真的玻璃炸鸡腿。当它在她的嘴里轻轻裂开时，她微笑着说："零卡路里，零残忍，100%酥脆....纯素生活，宝贝！"带有微妙的 ASMR 咀嚼声。柔和的灯光，吃播视频风格，俏皮又怪异。
```

https://github.com/user-attachments/assets/0d1c0aa4-e091-4b71-bfca-4c2749b426da

<a id="prompt-8"></a>
## 案例8 (来源 [@azed_ai](https://x.com/azed_ai/status/1936778804615373077))

**英文提示词：**
```
Static shot, A man delicately slices a hyper-realistic glass dragon fruit on a pristine cutting board. The whisper-thin blade glides through the transparent fruit, scattering soft-glimmering shards. Surgical, serene lighting. Hyper-clean, ASMR video
```

**中文提示词：**
```
静态镜头，一个男人在干净的砧板上精致地切一块超逼真的玻璃龙珠果。薄如蝉翼的刀刃划过透明的果实，散落着柔和闪烁的碎片。手术般宁静的灯光。超干净，ASMR 视频
```

https://github.com/user-attachments/assets/e72ad1b5-5b48-4093-bccd-3feb21219d8a

<a id="prompt-7"></a>
## 案例7 (来源 [@azed_ai](https://x.com/azed_ai/status/1936778740618662284))

**英文提示词：**
```
Top-down static shot, A thick slice of marbled steak sizzles on a hot black pan, juices bubbling as the surface caramelizes. Steam rises in soft curls, catching warm, directional kitchen light. Rich textures and ASMR sounds evoke savory satisfaction. Hyper-real, food-commercial style.
```

**中文提示词：**
```
俯视静态拍摄，厚切大理石纹牛排正在热黑的平底锅中滋滋作响，表面焦糖化时汁液冒泡。蒸汽以柔软的卷曲上升，捕捉到温暖、定向的厨房光线。丰富的质感和 ASMR 声音唤起咸香的满足感。超写实，食品广告风格。
```

https://github.com/user-attachments/assets/e738ecd9-086c-4000-84a8-4e44372a1361

<a id="prompt-6"></a>
## 案例6 (来源 [@azed_ai](https://x.com/azed_ai/status/1936778675225305293))

**英文提示词：**
Close-up shot: A mouth bites into a brightly colored LEGO hot dog, plastic bricks snapping with a satisfying crunch. Each chew produces sharp, toy-like ASMR sounds. Vibrant colors, playful lighting. Surreal, absurd tone with a focus on texture and sound.

**中文提示词：**
```
特写镜头：一张嘴咬住色彩鲜艳的乐高热狗，塑料积木发出令人满足的咔嚓声。每一次咀嚼都产生尖锐的玩具般 ASMR 声音。鲜艳的色彩，活泼的灯光。超现实、荒诞的基调，聚焦于质感和声音。
```

https://github.com/user-attachments/assets/fa905d8c-9e97-4d7e-ad39-537171a0b21e

<a id="prompt-5"></a>
## 案例5 (来源 [@azed_ai](https://x.com/azed_ai/status/1936778610402332714))

**英文提示词：**
Close-up static shot: A hand slowly squishes a glossy, pastel slime donut on a clean surface. The soft, jelly-like texture deforms and oozes between fingers, glistening under soft ambient lighting. Vibrant colors ripple through the translucent slime. Playful, ASMR, satisfying feel.

**中文提示词：**
```
特写静态画面：一只手在干净表面上缓慢挤压一个闪亮、粉嫩的果冻甜甜圈。柔软的果冻状质地在手指间变形、渗出，在柔和的环境光下闪闪发光。鲜艳的色彩在半透明的果冻中波纹荡漾。充满趣味，ASMR，令人满足的感觉。
```

https://github.com/user-attachments/assets/2f0e7fe4-bf87-46d1-bb37-992ffa7a1838

<a id="prompt-4"></a>
## 案例4 (来源 [@azed_ai](https://x.com/azed_ai/status/1936778545034088455))

**英文提示词：**
```
Front static shot, A man casually eats molten lava from a bowl with a metal spoon. Each scoop sizzles and pops, the bowl glowing with heat. He slurps it like soup, unfazed, as lava crackles beneath. Dramatic lighting, surreal textures, playful and absurd tone, ASMR
```

**中文提示词：**
```
一个正面静态镜头，一个男人用金属勺子从碗里随意吃融化的岩浆。每次舀起都会滋滋作响并冒泡，碗因热量而发光。他像喝汤一样吸溜着，面不改色，而岩浆在下面发出噼啪声。戏剧性灯光，超现实质感，俏皮且荒诞的基调，ASMR
```

https://github.com/user-attachments/assets/6fff13e7-c640-49e5-bafc-c812a371ac64

<a id="prompt-3"></a>
## 案例3 (来源 [@azed_ai](https://x.com/azed_ai/status/1936778481012269354))

**英文提示词：**
```
A dynamic tracking shot, a rooster launches off a gymnastics vault, flipping mid-air with feathers flying in slow motion. It sticks the landing perfectly, wings spread in a proud pose. Judges flash “10.0” scorecards. Bright stadium lights, roaring crowd. Playful, surreal Olympic parody.
```

**中文提示词：**
```
一个动态的跟拍镜头，一只公鸡从体操跳板上腾空而起，在空中翻转，羽毛在慢动作中飞舞。它完美地落地，展开翅膀，摆出骄傲的姿态。裁判们亮出“10.0”的评分牌。明亮的体育场灯光，欢呼的人群。充满趣味、超现实的奥运讽刺。
```

https://github.com/user-attachments/assets/a8043d8b-33a3-440c-ba32-261d6ddecff1

<a id="prompt-2"></a>
## 案例2 (来源 [@azed_ai](https://x.com/azed_ai/status/1936778414855487677))

**英文提示词：**
```
Front static shot, a woman hosts a podcast at a desk, speaking softly into a mic with low tones, whispering. Wearing headphones, she grins and says: “Confidence? Oh, honey, I don’t walk into a room—I glide in like I own the Wi-Fi.” Soft studio lighting, cozy, playful, and empowering podcast energy. podcast vibe. no subtitle
```

**中文提示词：**
```
正面静态镜头，一名女性在书桌前主持播客，用低沉的语调轻声对着麦克风说话，低语。她戴着耳机，微笑着说：“自信？哦，亲爱的，我不走进房间——我像拥有 Wi-Fi 一样滑进去。”柔和的影棚灯光，温馨、俏皮，充满赋权的播客能量。播客氛围。无字幕
```

https://github.com/user-attachments/assets/7fd695d4-058a-4d08-8e80-2d92bf77e4cb

<a id="prompt-1"></a>
## 案例1 (来源 [@azed_ai](https://x.com/azed_ai/status/1936778350191841385))

**英文提示词：**
```
Static shot: A chef delicately slices a hyper-realistic kiwi on a spotless cutting board. The green flesh and glistening black seeds fracture cleanly under a whisper-thin blade. Each slice emits a soft, crystalline shimmer, ASMR. The atmosphere is surgical, serene, and visually pristine.
```

**中文提示词：**
```
静态画面：一位厨师在一块光洁如新的砧板上精心切下一颗超写实的猕猴桃。翠绿的果肉和闪亮的黑色种子在薄如蝉翼的刀刃下整齐断裂。每一片都散发出柔和的结晶般的光泽，ASMR。氛围手术般精准、宁静，视觉上纯净无瑕。
```

https://github.com/user-attachments/assets/90d83006-0a27-483a-991e-7d79f18823aa

---

### awesome-meme-video

> 原始仓库：[xianyu110/awesome-meme-video](https://github.com/xianyu110/awesome-meme-video) · 本总库已去除装饰性徽章并统一排版，提示词内容保留原样。

> 公开 AI 迷因 / 病毒视频模板与提示词清单（MakeViral · Remake Your Meme · Media.io · Kavel）。
>
> Public inventory of AI meme / viral video templates and prompts.

## Stats

- **Total**: 693 templates
- **MakeViral**: 542 templates · 1613 prompt blocks · 784 demo videos
- **Remake Your Meme**: 34 templates · public prompts: **none** (one-tap remake only) · demos/posters archived
- **Media.io**: 18 templates · 12 prompt blocks · 12 demo videos
- **Kavel**: 99 templates · 321 prompt blocks · 377 demo videos
- Scraped: 2026-11-17 (Asia/Shanghai)
- Sort: **newest first** by `published || updated (newest first); undated=unknown; never scraped_at`
- Gallery: https://xianyu110.github.io/awesome-meme-video/

## Sources

| Site | Listing | Notes |
| --- | --- | --- |
| [MakeViral](https://www.makeviral.ai/templates) | `/templates` + per-page `.md` | Full prompts published; demos under `/media/templates/...` |
| [Remake Your Meme](https://remakeyourmeme.com/templates/) | `/templates/` | No copyable prompts on public pages; CDN demos kept |
| [Media.io](https://www.media.io/ai/explore/zone/ai-video-trend-generator) | AI Video Trend Generator zone | Prompts from public `aigc_config` when present |
| [Kavel](https://www.kavel.ai/ai-video-trends) | `/ai-video-trends` · `/video/<slug>` | Prompts from public RSC payloads when present |

## Layout

```
awesome-meme-video/
  index.html          # GitHub Pages gallery (newest first)
  README.md
  PROMPTS.md          # all MakeViral prompts concatenated
  inventory.json      # machine-readable index
  makeviral/<slug>/
  remakeyourmeme/<slug>/
  mediaio/<slug>/
  kavel/<slug>/
```

Demo MP4s are stored via Git LFS when present. Each template folder also lists original CDN URLs in `MEDIA.md` / `PROMPTS.md`.

## Contents

### MakeViral

| Template | Slug | Date | Prompts | Demo | Page |
| --- | --- | --- | ---: | --- | --- |
| [Whoville Character AI: The ChatGPT Whoville Trend From One Selfie](makeviral/whoville-ai-trend/PROMPTS.md) | `whoville-ai-trend` | 2026-11-16 | 8 | ✅ | [link](https://www.makeviral.ai/templates/whoville-ai-trend) |
| [What If You Fly Meme: Fall, Then Fly Above the Clouds](makeviral/what-if-you-fly-ai-trend/PROMPTS.md) | `what-if-you-fly-ai-trend` | 2026-11-16 | 2 | ✅ | [link](https://www.makeviral.ai/templates/what-if-you-fly-ai-trend) |
| [Tom Hardy Legend Edit: You as the 1960s London Gangster](makeviral/tom-hardy-legend-edit-ai/PROMPTS.md) | `tom-hardy-legend-edit-ai` | 2026-11-16 | 3 | ✅ | [link](https://www.makeviral.ai/templates/tom-hardy-legend-edit-ai) |
| [Put The Rollie On My Wrist Trend, Starring You Two](makeviral/rollie-on-my-wrist-ai-trend/PROMPTS.md) | `rollie-on-my-wrist-ai-trend` | 2026-11-16 | 3 | ✅ | [link](https://www.makeviral.ai/templates/rollie-on-my-wrist-ai-trend) |
| [Olly Olly Dance AI: Do the TikTok Dance From One Photo](makeviral/olly-olly-dance-ai-trend/PROMPTS.md) | `olly-olly-dance-ai-trend` | 2026-11-16 | 2 | ✅ | [link](https://www.makeviral.ai/templates/olly-olly-dance-ai-trend) |
| [My Moon My Man Trend: The AI Jesus Painting With You In It](makeviral/my-moon-my-man-ai-trend/PROMPTS.md) | `my-moon-my-man-ai-trend` | 2026-11-16 | 5 | ✅ | [link](https://www.makeviral.ai/templates/my-moon-my-man-ai-trend) |
| [King Jin AI Trend: Stand Still While the Whole Street Bows](makeviral/king-jin-ai-trend/PROMPTS.md) | `king-jin-ai-trend` | 2026-11-16 | 2 | ✅ | [link](https://www.makeviral.ai/templates/king-jin-ai-trend) |
| [Joaquin Buckley Kick AI: Land the Spinning Back Kick Knockout](makeviral/joaquin-buckley-knockout-ai-trend/PROMPTS.md) | `joaquin-buckley-knockout-ai-trend` | 2026-11-16 | 3 | ✅ | [link](https://www.makeviral.ai/templates/joaquin-buckley-knockout-ai-trend) |
| [Dog Cake Smash: Your Dog Pushes the Cake Into Your Face](makeviral/dog-cake-smash-ai-trend/PROMPTS.md) | `dog-cake-smash-ai-trend` | 2026-11-16 | 3 | ✅ | [link](https://www.makeviral.ai/templates/dog-cake-smash-ai-trend) |
| [You Rock My World Trend: Make the Couple Glow-Up Transition From 2 Photos](makeviral/you-rock-my-world-ai-trend/PROMPTS.md) | `you-rock-my-world-ai-trend` | 2026-11-15 | 4 | ✅ | [link](https://www.makeviral.ai/templates/you-rock-my-world-ai-trend) |
| [Tiger Transition: Your AI Glow-Up on "You Cannot Reason With a Tiger"](makeviral/tiger-transition-ai-trend/PROMPTS.md) | `tiger-transition-ai-trend` | 2026-11-15 | 4 | ✅ | [link](https://www.makeviral.ai/templates/tiger-transition-ai-trend) |
| [Ronaldo Header AI: The Soccer Header Leap, Starring You](makeviral/ronaldo-header-ai-trend/PROMPTS.md) | `ronaldo-header-ai-trend` | 2026-11-15 | 3 | ✅ | [link](https://www.makeviral.ai/templates/ronaldo-header-ai-trend) |
| [Reaching Out Cat Trend: Put Your Pet in the Viral Clip](makeviral/reaching-out-cat-ai/PROMPTS.md) | `reaching-out-cat-ai` | 2026-11-15 | 3 | ✅ | [link](https://www.makeviral.ai/templates/reaching-out-cat-ai) |
| [Nadie Ta Frío Trend AI: Do the Hand Dance From One Photo](makeviral/nadie-ta-frio-ai-trend/PROMPTS.md) | `nadie-ta-frio-ai-trend` | 2026-11-15 | 2 | ✅ | [link](https://www.makeviral.ai/templates/nadie-ta-frio-ai-trend) |
| [Jingle Bell Brazil Dance AI: Your Crew in the Viral Christmas Line Dance](makeviral/jingle-bell-brazil-dance-ai/PROMPTS.md) | `jingle-bell-brazil-dance-ai` | 2026-11-15 | 4 | ✅ | [link](https://www.makeviral.ai/templates/jingle-bell-brazil-dance-ai) |
| [GTA 6 Loading Screen AI: Turn Your Photo Into a GTA Poster](makeviral/gta-6-loading-screen-ai/PROMPTS.md) | `gta-6-loading-screen-ai` | 2026-11-15 | 8 | ✅ | [link](https://www.makeviral.ai/templates/gta-6-loading-screen-ai) |
| [Dog Washing Dishes AI: Your Pet Opens the Sponge Box](makeviral/dog-washing-dishes-ai-trend/PROMPTS.md) | `dog-washing-dishes-ai-trend` | 2026-11-15 | 5 | ✅ | [link](https://www.makeviral.ai/templates/dog-washing-dishes-ai-trend) |
| [Dancing With Santa: Dance With Santa Claus From One Photo](makeviral/dance-with-santa-ai/PROMPTS.md) | `dance-with-santa-ai` | 2026-11-15 | 3 | ✅ | [link](https://www.makeviral.ai/templates/dance-with-santa-ai) |
| [Airport Transition AI: From the Gate to a Neon City in One Cut](makeviral/airport-transition-ai-trend/PROMPTS.md) | `airport-transition-ai-trend` | 2026-11-15 | 3 | ✅ | [link](https://www.makeviral.ai/templates/airport-transition-ai-trend) |
| [AI Tidal Wave Video: The Giant Wave Hits You and Your Friends](makeviral/ai-tidal-wave-video/PROMPTS.md) | `ai-tidal-wave-video` | 2026-11-15 | 4 | ✅ | [link](https://www.makeviral.ai/templates/ai-tidal-wave-video) |
| [We Don't Talk Anymore Dance: Do the Viral Freestyle From One Photo](makeviral/we-dont-talk-anymore-dance-ai-trend/PROMPTS.md) | `we-dont-talk-anymore-dance-ai-trend` | 2026-11-14 | 3 | ✅ | [link](https://www.makeviral.ai/templates/we-dont-talk-anymore-dance-ai-trend) |
| [Tweenslop AI: Turn One Photo Into a Tweenslop Animation](makeviral/tweenslop-ai-trend/PROMPTS.md) | `tweenslop-ai-trend` | 2026-11-14 | 3 | ✅ | [link](https://www.makeviral.ai/templates/tweenslop-ai-trend) |
| [Snowman Dance AI: Do the Viral Sia Couple Dance From Two Photos](makeviral/snowman-dance-ai-trend/PROMPTS.md) | `snowman-dance-ai-trend` | 2026-11-14 | 2 | ✅ | [link](https://www.makeviral.ai/templates/snowman-dance-ai-trend) |
| [Self Hug Sketch: A Giant Pencil Drawing of You Hugs You](makeviral/self-hug-sketch-ai-trend/PROMPTS.md) | `self-hug-sketch-ai-trend` | 2026-11-14 | 5 | ✅ | [link](https://www.makeviral.ai/templates/self-hug-sketch-ai-trend) |
| [Baby Boom Trend: Pop the Party Popper and Lip Sync in the Confetti](makeviral/party-popper-ai-trend/PROMPTS.md) | `party-popper-ai-trend` | 2026-11-14 | 2 | ✅ | [link](https://www.makeviral.ai/templates/party-popper-ai-trend) |
| [Never Let Her Pay: Pay for Dinner With a Sponge](makeviral/never-let-her-pay-ai-trend/PROMPTS.md) | `never-let-her-pay-ai-trend` | 2026-11-14 | 3 | ✅ | [link](https://www.makeviral.ai/templates/never-let-her-pay-ai-trend) |
| [Need for Speed AI Trend: Your Car in the Movie Scene](makeviral/need-for-speed-ai-trend/PROMPTS.md) | `need-for-speed-ai-trend` | 2026-11-14 | 2 | ✅ | [link](https://www.makeviral.ai/templates/need-for-speed-ai-trend) |
| [Mr and Mrs Smith Edit: Your Couple Fight, Then Your Best Memories](makeviral/mr-and-mrs-smith-ai-trend/PROMPTS.md) | `mr-and-mrs-smith-ai-trend` | 2026-11-14 | 2 | ✅ | [link](https://www.makeviral.ai/templates/mr-and-mrs-smith-ai-trend) |
| [Mourinho Pressure AI Trend: "I'm Not Feeling the Pressure"](makeviral/mourinho-pressure-ai-trend/PROMPTS.md) | `mourinho-pressure-ai-trend` | 2026-11-14 | 3 | ✅ | [link](https://www.makeviral.ai/templates/mourinho-pressure-ai-trend) |
| [LISA Crab Dance AI Trend: Do the Thai Crab Dance From One Photo](makeviral/lisa-crab-dance-ai-trend/PROMPTS.md) | `lisa-crab-dance-ai-trend` | 2026-11-14 | 2 | ✅ | [link](https://www.makeviral.ai/templates/lisa-crab-dance-ai-trend) |
| [Mean Girls Jingle Bell Rock AI: Do the Christmas Dance With Your Friends](makeviral/jingle-bell-rock-mean-girls-ai-trend/PROMPTS.md) | `jingle-bell-rock-mean-girls-ai-trend` | 2026-11-14 | 5 | ✅ | [link](https://www.makeviral.ai/templates/jingle-bell-rock-mean-girls-ai-trend) |
| [BigXthaPlug Give It All AI Trend: Rap at the Hanging Mic](makeviral/bigxthaplug-give-it-all-ai-trend/PROMPTS.md) | `bigxthaplug-give-it-all-ai-trend` | 2026-11-14 | 2 | ✅ | [link](https://www.makeviral.ai/templates/bigxthaplug-give-it-all-ai-trend) |
| [Baba Akü Yok Yapay Zeka: Star in the Vizontele Battery Scene](makeviral/baba-aku-yok-ai-trend/PROMPTS.md) | `baba-aku-yok-ai-trend` | 2026-11-14 | 2 | ✅ | [link](https://www.makeviral.ai/templates/baba-aku-yok-ai-trend) |
| [Tying My Shoes Meme: Put Yourself Behind the Tip Cup](makeviral/tying-shoes-money-ai-trend/PROMPTS.md) | `tying-shoes-money-ai-trend` | 2026-11-13 | 2 | ✅ | [link](https://www.makeviral.ai/templates/tying-shoes-money-ai-trend) |
| [Talk to Me Doja AI Trend: The Anime Girl Sway From One Photo](makeviral/talk-to-me-doja-ai-trend/PROMPTS.md) | `talk-to-me-doja-ai-trend` | 2026-11-13 | 3 | ✅ | [link](https://www.makeviral.ai/templates/talk-to-me-doja-ai-trend) |
| [Cat Taxi AI: Your Giant Pet Picks You Up After Work](makeviral/pet-taxi-ai-trend/PROMPTS.md) | `pet-taxi-ai-trend` | 2026-11-13 | 2 | ✅ | [link](https://www.makeviral.ai/templates/pet-taxi-ai-trend) |
| [MobLand Dance AI: Do Paul's Dance From One Photo](makeviral/mobland-paul-dance-ai/PROMPTS.md) | `mobland-paul-dance-ai` | 2026-11-13 | 2 | ✅ | [link](https://www.makeviral.ai/templates/mobland-paul-dance-ai) |
| [Jensen Huang AI Video: Take the Wheel Next to the Nvidia CEO](makeviral/jensen-huang-ai-video/PROMPTS.md) | `jensen-huang-ai-video` | 2026-11-13 | 5 | ✅ | [link](https://www.makeviral.ai/templates/jensen-huang-ai-video) |
| [Flashlight Trend: Your Couple Photo on Pure Black With a Warm Rim Light](makeviral/flash-couple-silhouette-ai-photo/PROMPTS.md) | `flash-couple-silhouette-ai-photo` | 2026-11-13 | 3 | ✅ | [link](https://www.makeviral.ai/templates/flash-couple-silhouette-ai-photo) |
| [Favorite Rumors About Us AI: Do the Couple Rumors Trend From Two Photos](makeviral/favorite-rumors-about-us-ai-trend/PROMPTS.md) | `favorite-rumors-about-us-ai-trend` | 2026-11-13 | 4 | ✅ | [link](https://www.makeviral.ai/templates/favorite-rumors-about-us-ai-trend) |
| [Jake Gyllenhaal Headphones Walk AI: Your Own Demolition Scene](makeviral/demolition-walk-ai-trend/PROMPTS.md) | `demolition-walk-ai-trend` | 2026-11-13 | 2 | ✅ | [link](https://www.makeviral.ai/templates/demolition-walk-ai-trend) |
| [Christmas Photobooth Trend AI: Put Your Faces on the Last Christmas Strip](makeviral/christmas-photobooth-ai-trend/PROMPTS.md) | `christmas-photobooth-ai-trend` | 2026-11-13 | 3 | ✅ | [link](https://www.makeviral.ai/templates/christmas-photobooth-ai-trend) |
| [Christian Dior Dance AI: Do the Viral TikTok Duo From Your Photos](makeviral/christian-dior-dance-ai-trend/PROMPTS.md) | `christian-dior-dance-ai-trend` | 2026-11-13 | 3 | ✅ | [link](https://www.makeviral.ai/templates/christian-dior-dance-ai-trend) |
| [Cat Shower AI: Dodge the Water, Dive Under the Blanket](makeviral/cat-shower-ai-trend/PROMPTS.md) | `cat-shower-ai-trend` | 2026-11-13 | 2 | ✅ | [link](https://www.makeviral.ai/templates/cat-shower-ai-trend) |
| [Balmain Earkid Trend: The Couple Yacht Selfie, Made From Your Photos](makeviral/balmain-couple-yacht-ai-trend/PROMPTS.md) | `balmain-couple-yacht-ai-trend` | 2026-11-13 | 3 | ✅ | [link](https://www.makeviral.ai/templates/balmain-couple-yacht-ai-trend) |
| [Bad Aim Edit AI Trend: Miss the Target, Then Own the Office](makeviral/bad-aim-edit-ai-trend/PROMPTS.md) | `bad-aim-edit-ai-trend` | 2026-11-13 | 2 | ✅ | [link](https://www.makeviral.ai/templates/bad-aim-edit-ai-trend) |
| [All I Want for Christmas Dance: Join the TikTok Trend With Your Photos](makeviral/all-i-want-for-christmas-ai-trend/PROMPTS.md) | `all-i-want-for-christmas-ai-trend` | 2026-11-13 | 4 | ✅ | [link](https://www.makeviral.ai/templates/all-i-want-for-christmas-ai-trend) |
| [Ain't You My Gangsta B: Make the "Yes!" Trend With AI](makeviral/aint-you-my-gangsta-ai-trend/PROMPTS.md) | `aint-you-my-gangsta-ai-trend` | 2026-11-13 | 2 | ✅ | [link](https://www.makeviral.ai/templates/aint-you-my-gangsta-ai-trend) |
| [AI Cat Gym Video: Put Your Pet on the Air Walker](makeviral/ai-cat-gym-video/PROMPTS.md) | `ai-cat-gym-video` | 2026-11-13 | 2 | ✅ | [link](https://www.makeviral.ai/templates/ai-cat-gym-video) |
| [Zoolander Meme AI: The "Who Is She" Stare, With Your Face](makeviral/zoolander-who-is-she-ai-trend/PROMPTS.md) | `zoolander-who-is-she-ai-trend` | 2026-11-12 | 3 | ✅ | [link](https://www.makeviral.ai/templates/zoolander-who-is-she-ai-trend) |
| [St Tropez DJ AI Trend: St Tropez Knows How to Party](makeviral/st-tropez-dj-ai-trend/PROMPTS.md) | `st-tropez-dj-ai-trend` | 2026-11-12 | 2 | ✅ | [link](https://www.makeviral.ai/templates/st-tropez-dj-ai-trend) |
| [POV Outfit Transition AI: Six Items, Six Matching Looks](makeviral/pov-outfit-transition-ai-trend/PROMPTS.md) | `pov-outfit-transition-ai-trend` | 2026-11-12 | 2 | ✅ | [link](https://www.makeviral.ai/templates/pov-outfit-transition-ai-trend) |
| [Old Town Road AI Video: Ride the Red Convertible With a Friend](makeviral/old-town-road-ai-video/PROMPTS.md) | `old-town-road-ai-video` | 2026-11-12 | 3 | ✅ | [link](https://www.makeviral.ai/templates/old-town-road-ai-video) |
| [NYC Rats AI: Never Take the Shortcut in NYC](makeviral/nyc-rats-ai-trend/PROMPTS.md) | `nyc-rats-ai-trend` | 2026-11-12 | 2 | ✅ | [link](https://www.makeviral.ai/templates/nyc-rats-ai-trend) |
| [Misanthropy Meme AI: You as the Horned Anime Side-Eye](makeviral/misanthropy-meme-ai-trend/PROMPTS.md) | `misanthropy-meme-ai-trend` | 2026-11-12 | 4 | ✅ | [link](https://www.makeviral.ai/templates/misanthropy-meme-ai-trend) |
| [Island Boy Meme AI: Put Your Friends in the Pool](makeviral/island-boy-ai-trend/PROMPTS.md) | `island-boy-ai-trend` | 2026-11-12 | 4 | ✅ | [link](https://www.makeviral.ai/templates/island-boy-ai-trend) |
| [If I Was ChatGPT Trend: Your Observe, Just Observe Mood Board](makeviral/if-i-was-chatgpt-trend/PROMPTS.md) | `if-i-was-chatgpt-trend` | 2026-11-12 | 2 | ✅ | [link](https://www.makeviral.ai/templates/if-i-was-chatgpt-trend) |
| [I Thought It Was a Mountain AI: You Climb a Hill, and It Is a Dinosaur](makeviral/i-thought-it-was-a-mountain-ai-trend/PROMPTS.md) | `i-thought-it-was-a-mountain-ai-trend` | 2026-11-12 | 2 | ✅ | [link](https://www.makeviral.ai/templates/i-thought-it-was-a-mountain-ai-trend) |
| [Fitting Room Outfit Change AI: A New Look Behind Every Curtain](makeviral/fitting-room-outfit-change-ai-trend/PROMPTS.md) | `fitting-room-outfit-change-ai-trend` | 2026-11-12 | 2 | ✅ | [link](https://www.makeviral.ai/templates/fitting-room-outfit-change-ai-trend) |
| [Davul Zurna Yapay Zeka: Dance and Sing in the Viral Warehouse Clip](makeviral/davul-zurna-ai-trend/PROMPTS.md) | `davul-zurna-ai-trend` | 2026-11-12 | 5 | ✅ | [link](https://www.makeviral.ai/templates/davul-zurna-ai-trend) |
| [ChatGPT Sweater Trend: Black and White Portrait, Colored Sweater](makeviral/chatgpt-sweater-portrait-trend/PROMPTS.md) | `chatgpt-sweater-portrait-trend` | 2026-11-12 | 3 | ✅ | [link](https://www.makeviral.ai/templates/chatgpt-sweater-portrait-trend) |
| [Come On Barbie Let's Go Party AI: Do the Barbie Girl Dance Trend From Two Photos](makeviral/barbie-girl-dance-ai-trend/PROMPTS.md) | `barbie-girl-dance-ai-trend` | 2026-11-12 | 3 | ✅ | [link](https://www.makeviral.ai/templates/barbie-girl-dance-ai-trend) |
| [Ahh Almost Almost: Train Hard, Miss by an Inch, From One Photo](makeviral/almost-almost-ai-trend/PROMPTS.md) | `almost-almost-ai-trend` | 2026-11-12 | 4 | ✅ | [link](https://www.makeviral.ai/templates/almost-almost-ai-trend) |
| [Kara Sevda AI Trend: Your AI Video with Celebrity Stars Kemal and Emir](makeviral/ai-video-with-celebrity/PROMPTS.md) | `ai-video-with-celebrity` | 2026-11-12 | 7 | ✅ | [link](https://www.makeviral.ai/templates/ai-video-with-celebrity) |
| [Wizard Cat Meme: Put Your Pet or You at the Keyboard](makeviral/wizard-cat-keyboard-smash-ai-trend/PROMPTS.md) | `wizard-cat-keyboard-smash-ai-trend` | 2026-11-11 | 2 | ✅ | [link](https://www.makeviral.ai/templates/wizard-cat-keyboard-smash-ai-trend) |
| [Waist Heart Trend AI: Make the Waist Heart Pose From One Photo](makeviral/waist-heart-ai-trend/PROMPTS.md) | `waist-heart-ai-trend` | 2026-11-11 | 3 | ✅ | [link](https://www.makeviral.ai/templates/waist-heart-ai-trend) |
| [Truck Driver AI Trend: Back the Big Truck Into the Yard](makeviral/truck-driver-ai-trend/PROMPTS.md) | `truck-driver-ai-trend` | 2026-11-11 | 2 | ✅ | [link](https://www.makeviral.ai/templates/truck-driver-ai-trend) |
| [Tricycle Crash AI Trend: Race a Tiny Tricycle Into a Tree](makeviral/tricycle-crash-ai-trend/PROMPTS.md) | `tricycle-crash-ai-trend` | 2026-11-11 | 2 | ✅ | [link](https://www.makeviral.ai/templates/tricycle-crash-ai-trend) |
| [The Office Parkour AI Trend: You Shout "Parkour!" in the Office](makeviral/the-office-parkour-ai-trend/PROMPTS.md) | `the-office-parkour-ai-trend` | 2026-11-11 | 3 | ✅ | [link](https://www.makeviral.ai/templates/the-office-parkour-ai-trend) |
| [Steer Wrestling AI Trend: Dive Onto the Steer in Slow Motion](makeviral/steer-wrestling-ai-trend/PROMPTS.md) | `steer-wrestling-ai-trend` | 2026-11-11 | 2 | ✅ | [link](https://www.makeviral.ai/templates/steer-wrestling-ai-trend) |
| [Rush Hour Fantasy AI: Sing Along in the Back Seat While the Bodyguards Stare](makeviral/rush-hour-fantasy-ai-trend/PROMPTS.md) | `rush-hour-fantasy-ai-trend` | 2026-11-11 | 3 | ✅ | [link](https://www.makeviral.ai/templates/rush-hour-fantasy-ai-trend) |
| [Perfume Transition AI Trend: Spray, Flame, Gangster Look](makeviral/perfume-transition-ai-trend/PROMPTS.md) | `perfume-transition-ai-trend` | 2026-11-11 | 2 | ✅ | [link](https://www.makeviral.ai/templates/perfume-transition-ai-trend) |
| [Peaky Blinders Explosion Scene, Starring You](makeviral/peaky-blinders-explosion-ai-trend/PROMPTS.md) | `peaky-blinders-explosion-ai-trend` | 2026-11-11 | 3 | ✅ | [link](https://www.makeviral.ai/templates/peaky-blinders-explosion-ai-trend) |
| [Not Like Us Halftime Show AI: Headline the Stadium Stage With a Friend](makeviral/not-like-us-halftime-ai-trend/PROMPTS.md) | `not-like-us-halftime-ai-trend` | 2026-11-11 | 4 | ✅ | [link](https://www.makeviral.ai/templates/not-like-us-halftime-ai-trend) |
| [Tsundere Trend AI: The Natsuki Hmph Stomp From One Photo](makeviral/natsuki-stomp-ai-trend/PROMPTS.md) | `natsuki-stomp-ai-trend` | 2026-11-11 | 2 | ✅ | [link](https://www.makeviral.ai/templates/natsuki-stomp-ai-trend) |
| [Mbappe Run vs Argentina AI: The Mbappe Sprint, Starring You](makeviral/mbappe-sprint-ai-trend/PROMPTS.md) | `mbappe-sprint-ai-trend` | 2026-11-11 | 2 | ✅ | [link](https://www.makeviral.ai/templates/mbappe-sprint-ai-trend) |
| [Kakalika Dance AI: Do the Kakalika Trend From One Photo](makeviral/kakalika-dance-ai-trend/PROMPTS.md) | `kakalika-dance-ai-trend` | 2026-11-11 | 2 | ✅ | [link](https://www.makeviral.ai/templates/kakalika-dance-ai-trend) |
| [Huell Money AI: The Breaking Bad Money Pile Scene, Starring You](makeviral/huell-money-ai-trend/PROMPTS.md) | `huell-money-ai-trend` | 2026-11-11 | 3 | ✅ | [link](https://www.makeviral.ai/templates/huell-money-ai-trend) |
| [My Dog When It's Grooming Time: the AI Groomer vs Dog Video](makeviral/dog-grooming-time-ai-trend/PROMPTS.md) | `dog-grooming-time-ai-trend` | 2026-11-11 | 2 | ✅ | [link](https://www.makeviral.ai/templates/dog-grooming-time-ai-trend) |
| [Tiger Fight AI: Beat the Tiger on CCTV](makeviral/cctv-tiger-fight-ai-trend/PROMPTS.md) | `cctv-tiger-fight-ai-trend` | 2026-11-11 | 2 | ✅ | [link](https://www.makeviral.ai/templates/cctv-tiger-fight-ai-trend) |
| [AI Pregnancy Announcement: The Pregnancy Test Reveal From Your Photo](makeviral/ai-pregnancy-reveal-trend/PROMPTS.md) | `ai-pregnancy-reveal-trend` | 2026-11-11 | 4 | ✅ | [link](https://www.makeviral.ai/templates/ai-pregnancy-reveal-trend) |
| [Sign of the Times AI Video: Hold Your Person at the End of the World](makeviral/sign-of-the-times-ai-video/PROMPTS.md) | `sign-of-the-times-ai-video` | 2026-11-10 | 3 | ✅ | [link](https://www.makeviral.ai/templates/sign-of-the-times-ai-video) |
| [Rubber Band Prank AI: Make the Backfire Video](makeviral/rubber-band-prank-ai-trend/PROMPTS.md) | `rubber-band-prank-ai-trend` | 2026-11-10 | 4 | ✅ | [link](https://www.makeviral.ai/templates/rubber-band-prank-ai-trend) |
| [Polska Jumpstyle AI: Do the Wild Golf Swing Yourself](makeviral/polska-jumpstyle-ai/PROMPTS.md) | `polska-jumpstyle-ai` | 2026-11-10 | 2 | ✅ | [link](https://www.makeviral.ai/templates/polska-jumpstyle-ai) |
| [La Mujer del Pelotero Dance: Do the Trend From One Photo](makeviral/la-mujer-del-pelotero-ai-dance/PROMPTS.md) | `la-mujer-del-pelotero-ai-dance` | 2026-11-10 | 3 | ✅ | [link](https://www.makeviral.ai/templates/la-mujer-del-pelotero-ai-dance) |
| [La La Land Dance AI: Tap Dance on the Hilltop at Sunset With Your Partner](makeviral/la-la-land-ai-dance/PROMPTS.md) | `la-la-land-ai-dance` | 2026-11-10 | 3 | ✅ | [link](https://www.makeviral.ai/templates/la-la-land-ai-dance) |
| [Kiat Jud Dai Cat: Turn Your Pet Into the Kitten Parade](makeviral/kiat-jud-dai-kitten-parade-ai/PROMPTS.md) | `kiat-jud-dai-kitten-parade-ai` | 2026-11-10 | 1 | ✅ | [link](https://www.makeviral.ai/templates/kiat-jud-dai-kitten-parade-ai) |
| [Mariah Carey It's Time: Go From Halloween to Christmas at Midnight](makeviral/its-time-christmas-ai-trend/PROMPTS.md) | `its-time-christmas-ai-trend` | 2026-11-10 | 4 | ✅ | [link](https://www.makeviral.ai/templates/its-time-christmas-ai-trend) |
| [Iconic By Mistake Dance AI: Do the Viral Challenge With a Friend](makeviral/iconic-by-mistake-ai-dance/PROMPTS.md) | `iconic-by-mistake-ai-dance` | 2026-11-10 | 3 | ✅ | [link](https://www.makeviral.ai/templates/iconic-by-mistake-ai-dance) |
| [Husband Emporium: Put Your Partner on Display in the Retro Ad](makeviral/husband-emporium-ai-trend/PROMPTS.md) | `husband-emporium-ai-trend` | 2026-11-10 | 4 | ✅ | [link](https://www.makeviral.ai/templates/husband-emporium-ai-trend) |
| [Hotline Bling Dance AI: Your Own Color Room Video From One Photo](makeviral/hotline-bling-ai-trend/PROMPTS.md) | `hotline-bling-ai-trend` | 2026-11-10 | 3 | ✅ | [link](https://www.makeviral.ai/templates/hotline-bling-ai-trend) |
| [Hey Boo Come Slide With Me AI: Slide With Your Boo From Two Photos](makeviral/hey-boo-come-slide-with-me-ai/PROMPTS.md) | `hey-boo-come-slide-with-me-ai` | 2026-11-10 | 3 | ✅ | [link](https://www.makeviral.ai/templates/hey-boo-come-slide-with-me-ai) |
| [Gangsta's Paradise AI: Rap in a Sci-Fi Hangar With a Trooper Choir](makeviral/gangstas-paradise-ai-trend/PROMPTS.md) | `gangstas-paradise-ai-trend` | 2026-11-10 | 4 | ✅ | [link](https://www.makeviral.ai/templates/gangstas-paradise-ai-trend) |
| [Dog Pool Party AI Dance: Your Pet Owns the Pool Party](makeviral/dog-pool-party-ai-dance/PROMPTS.md) | `dog-pool-party-ai-dance` | 2026-11-10 | 2 | ✅ | [link](https://www.makeviral.ai/templates/dog-pool-party-ai-dance) |
| [Car Chips Prank: Star in the Accidental Touch Car Meme with Your Friends](makeviral/car-chips-prank-ai-trend/PROMPTS.md) | `car-chips-prank-ai-trend` | 2026-11-10 | 3 | ✅ | [link](https://www.makeviral.ai/templates/car-chips-prank-ai-trend) |
| [Pixie Cut Filter: See Yourself With a Short, Layered Pixie Haircut](makeviral/ai-pixie-haircut-filter/PROMPTS.md) | `ai-pixie-haircut-filter` | 2026-11-10 | 3 | ✅ | [link](https://www.makeviral.ai/templates/ai-pixie-haircut-filter) |
| [AI Fight Video Generator: Make Any Two Characters Fight](makeviral/ai-fight-video-generator/PROMPTS.md) | `ai-fight-video-generator` | 2026-11-10 | 6 | ✅ | [link](https://www.makeviral.ai/templates/ai-fight-video-generator) |
| [Turning My Mom Into Me: Put Your Mom in Your Outfit With AI](makeviral/turning-my-mom-into-me-ai-trend/PROMPTS.md) | `turning-my-mom-into-me-ai-trend` | 2026-11-09 | 2 | ✅ | [link](https://www.makeviral.ai/templates/turning-my-mom-into-me-ai-trend) |
| [Beans Greens Potatoes Tomatoes Dance: Your Thanksgiving Bend](makeviral/thanksgiving-dance-ai-trend/PROMPTS.md) | `thanksgiving-dance-ai-trend` | 2026-11-09 | 2 | ✅ | [link](https://www.makeviral.ai/templates/thanksgiving-dance-ai-trend) |
| [Stuffed Animal UFC AI Video: Your Plush Wins the Fight](makeviral/stuffed-animal-ufc-ai-video/PROMPTS.md) | `stuffed-animal-ufc-ai-video` | 2026-11-09 | 2 | ✅ | [link](https://www.makeviral.ai/templates/stuffed-animal-ufc-ai-video) |
| [Santa Nice List AI Video: Santa Checks His List and Finds You](makeviral/santa-nice-list-ai-video/PROMPTS.md) | `santa-nice-list-ai-video` | 2026-11-09 | 3 | ✅ | [link](https://www.makeviral.ai/templates/santa-nice-list-ai-video) |
| [Hippo Pathway What If: Become the 541 ft Giant Pop Star](makeviral/hippo-pathway-giant-pop-star-ai-trend/PROMPTS.md) | `hippo-pathway-giant-pop-star-ai-trend` | 2026-11-09 | 3 | ✅ | [link](https://www.makeviral.ai/templates/hippo-pathway-giant-pop-star-ai-trend) |
| [Grinch Dog and Cat AI Filter: Your Pet as a Green Christmas Grump](makeviral/grinch-pet-ai-trend/PROMPTS.md) | `grinch-pet-ai-trend` | 2026-11-09 | 6 | ✅ | [link](https://www.makeviral.ai/templates/grinch-pet-ai-trend) |
| [Giant Cat AI Video: Make Your Pet a Giant in New York](makeviral/giant-cat-ai-video/PROMPTS.md) | `giant-cat-ai-video` | 2026-11-09 | 2 | ✅ | [link](https://www.makeviral.ai/templates/giant-cat-ai-video) |
| [Düğün Dansı AI: Put Your Friends in the Wild Turkish Wedding Dance](makeviral/dugun-oyunu-ai-trend/PROMPTS.md) | `dugun-oyunu-ai-trend` | 2026-11-09 | 3 | ✅ | [link](https://www.makeviral.ai/templates/dugun-oyunu-ai-trend) |
| [Cilvelim AI Trend: Sing Baran Mengüç's Song in the Back Seat](makeviral/cilvelim-ai-trend/PROMPTS.md) | `cilvelim-ai-trend` | 2026-11-09 | 2 | ✅ | [link](https://www.makeviral.ai/templates/cilvelim-ai-trend) |
| [Christmas Princess AI: Step Out of the Carriage in a Red Gown](makeviral/christmas-princess-carriage-ai-trend/PROMPTS.md) | `christmas-princess-carriage-ai-trend` | 2026-11-09 | 3 | ✅ | [link](https://www.makeviral.ai/templates/christmas-princess-carriage-ai-trend) |
| [Black and White Cinematic Video: You in the Classic Suit Stroll](makeviral/black-and-white-cinematic-ai-video/PROMPTS.md) | `black-and-white-cinematic-ai-video` | 2026-11-09 | 2 | ✅ | [link](https://www.makeviral.ai/templates/black-and-white-cinematic-ai-video) |
| [90s Movie AI: Star in a 90s Rom-Com](makeviral/90s-rom-com-ai-trend/PROMPTS.md) | `90s-rom-com-ai-trend` | 2026-11-09 | 4 | ✅ | [link](https://www.makeviral.ai/templates/90s-rom-com-ai-trend) |
| [Vossi Bop Dance AI: Rap on an Empty London Bridge at Dawn](makeviral/vossi-bop-ai-trend/PROMPTS.md) | `vossi-bop-ai-trend` | 2026-11-08 | 2 | ✅ | [link](https://www.makeviral.ai/templates/vossi-bop-ai-trend) |
| [Valet Shoe Drop AI: Step Out of the Convertible Into the Hotel](makeviral/valet-shoe-drop-ai-trend/PROMPTS.md) | `valet-shoe-drop-ai-trend` | 2026-11-08 | 5 | ✅ | [link](https://www.makeviral.ai/templates/valet-shoe-drop-ai-trend) |
| [Ukwu Template: Color, Then Slow-Motion Black and White From One Photo](makeviral/ukwu-ai-trend/PROMPTS.md) | `ukwu-ai-trend` | 2026-11-08 | 2 | ✅ | [link](https://www.makeviral.ai/templates/ukwu-ai-trend) |
| [Tus Ojos Me Reflejan el Sentimiento: The Cafuné Eye Close-Up Trend](makeviral/tus-ojos-me-reflejan-ai-trend/PROMPTS.md) | `tus-ojos-me-reflejan-ai-trend` | 2026-11-08 | 3 | ✅ | [link](https://www.makeviral.ai/templates/tus-ojos-me-reflejan-ai-trend) |
| [Spiderman Pointing Meme AI: You and Your Friend, Pointing](makeviral/spiderman-pointing-meme-ai/PROMPTS.md) | `spiderman-pointing-meme-ai` | 2026-11-08 | 4 | ✅ | [link](https://www.makeviral.ai/templates/spiderman-pointing-meme-ai) |
| [Save Yourself Trend: Pull Yourself Up From the Cliff](makeviral/save-yourself-ai-trend/PROMPTS.md) | `save-yourself-ai-trend` | 2026-11-08 | 3 | ✅ | [link](https://www.makeviral.ai/templates/save-yourself-ai-trend) |
| [Manhattan FPV Drone AI: The Skyline Dive That Lands on You](makeviral/manhattan-fpv-drone-ai/PROMPTS.md) | `manhattan-fpv-drone-ai` | 2026-11-08 | 2 | ✅ | [link](https://www.makeviral.ai/templates/manhattan-fpv-drone-ai) |
| [Let's Break Up Trend AI: From Tired Selfie to Glow Up](makeviral/lets-break-up-ai-trend/PROMPTS.md) | `lets-break-up-ai-trend` | 2026-11-08 | 3 | ✅ | [link](https://www.makeviral.ai/templates/lets-break-up-ai-trend) |
| [İnşallah Maşallah AI Trend: Sing Neşe Karaböcek's Song on the Couch](makeviral/insallah-masallah-ai-trend/PROMPTS.md) | `insallah-masallah-ai-trend` | 2026-11-08 | 2 | ✅ | [link](https://www.makeviral.ai/templates/insallah-masallah-ai-trend) |
| [Ice Ice Baby Dance AI: Do the Viral Duo Dance With a Friend](makeviral/ice-ice-baby-dance-ai/PROMPTS.md) | `ice-ice-baby-dance-ai` | 2026-11-08 | 3 | ✅ | [link](https://www.makeviral.ai/templates/ice-ice-baby-dance-ai) |
| [I Need a Girl Dance AI: Do the Viral TikTok Duo From Two Photos](makeviral/i-need-a-girl-dance-ai-trend/PROMPTS.md) | `i-need-a-girl-dance-ai-trend` | 2026-11-08 | 4 | ✅ | [link](https://www.makeviral.ai/templates/i-need-a-girl-dance-ai-trend) |
| [Grandpa Said He'd Handle Dinner: Chop the Giant Fish Yourself](makeviral/grandpa-handle-dinner-ai-trend/PROMPTS.md) | `grandpa-handle-dinner-ai-trend` | 2026-11-08 | 2 | ✅ | [link](https://www.makeviral.ai/templates/grandpa-handle-dinner-ai-trend) |
| [Dog Drummer AI: Your Dog Playing Drums in the Water Drum Trend](makeviral/dog-drummer-ai/PROMPTS.md) | `dog-drummer-ai` | 2026-11-08 | 2 | ✅ | [link](https://www.makeviral.ai/templates/dog-drummer-ai) |
| [DJ Cat AI: Put Your Cat, Dog or Yourself Behind the Decks](makeviral/dj-cat-ai/PROMPTS.md) | `dj-cat-ai` | 2026-11-08 | 2 | ✅ | [link](https://www.makeviral.ai/templates/dj-cat-ai) |
| [Come and Get It Trend AI: The Rose Petal Edit From One Photo](makeviral/come-and-get-it-ai-trend/PROMPTS.md) | `come-and-get-it-ai-trend` | 2026-11-08 | 4 | ✅ | [link](https://www.makeviral.ai/templates/come-and-get-it-ai-trend) |
| [Christmas Dance AI: Do the New TikTok Christmas Dance From Your Photos](makeviral/christmas-dance-ai-trend/PROMPTS.md) | `christmas-dance-ai-trend` | 2026-11-08 | 4 | ✅ | [link](https://www.makeviral.ai/templates/christmas-dance-ai-trend) |
| [Chiikawa Dancing Nokia: Turn Yourself Into a Tiny Chibi That Dances to the Ringtone](makeviral/chiikawa-dancing-nokia-ai/PROMPTS.md) | `chiikawa-dancing-nokia-ai` | 2026-11-08 | 4 | ✅ | [link](https://www.makeviral.ai/templates/chiikawa-dancing-nokia-ai) |
| [Cat on Ultra Bee AI: Put Your Pet on the Wheelie](makeviral/cat-on-ultra-bee-ai-trend/PROMPTS.md) | `cat-on-ultra-bee-ai-trend` | 2026-11-08 | 2 | ✅ | [link](https://www.makeviral.ai/templates/cat-on-ultra-bee-ai-trend) |
| [Careless Whisper Car Meme: Star in the Deadpan Car Ride with Your Friends](makeviral/careless-whisper-car-meme/PROMPTS.md) | `careless-whisper-car-meme` | 2026-11-08 | 3 | ✅ | [link](https://www.makeviral.ai/templates/careless-whisper-car-meme) |
| [Bruno Fernandes Singing AI Trend: Sing the Window Serenade With a Friend](makeviral/bruno-window-serenade-ai-trend/PROMPTS.md) | `bruno-window-serenade-ai-trend` | 2026-11-08 | 4 | ✅ | [link](https://www.makeviral.ai/templates/bruno-window-serenade-ai-trend) |
| [Suave Cat Dance: Put Your Own Cats in the Three Kittens Meme](makeviral/suave-cat-dance-ai/PROMPTS.md) | `suave-cat-dance-ai` | 2026-11-07 | 5 | ✅ | [link](https://www.makeviral.ai/templates/suave-cat-dance-ai) |
| [Single Camel AI Video: Be the Lonely Camel](makeviral/single-camel-ai-trend/PROMPTS.md) | `single-camel-ai-trend` | 2026-11-07 | 3 | ✅ | [link](https://www.makeviral.ai/templates/single-camel-ai-trend) |
| [Santa Sleigh AI: Point at the Sky, the Reindeer Sleigh Lands](makeviral/santa-sleigh-ai-trend/PROMPTS.md) | `santa-sleigh-ai-trend` | 2026-11-07 | 2 | ✅ | [link](https://www.makeviral.ai/templates/santa-sleigh-ai-trend) |
| [Pet Rock Dance: Your Pet Headbangs Like a Metal Fan](makeviral/pet-rock-dance-ai-trend/PROMPTS.md) | `pet-rock-dance-ai-trend` | 2026-11-07 | 3 | ✅ | [link](https://www.makeviral.ai/templates/pet-rock-dance-ai-trend) |
| [I Thought We Were Having a Nice Date: You in the Obsession Scene](makeviral/i-thought-we-were-having-a-nice-date-ai-trend/PROMPTS.md) | `i-thought-we-were-having-a-nice-date-ai-trend` | 2026-11-07 | 3 | ✅ | [link](https://www.makeviral.ai/templates/i-thought-we-were-having-a-nice-date-ai-trend) |
| [Counting Money Meme: You as the Boss Flipping Stacks of Cash](makeviral/counting-money-meme-ai/PROMPTS.md) | `counting-money-meme-ai` | 2026-11-07 | 3 | ✅ | [link](https://www.makeviral.ai/templates/counting-money-meme-ai) |
| [Chased by Hyenas AI: Sprint Across the Savanna With the Pack at Your Heels](makeviral/chased-by-hyenas-ai-trend/PROMPTS.md) | `chased-by-hyenas-ai-trend` | 2026-11-07 | 3 | ✅ | [link](https://www.makeviral.ai/templates/chased-by-hyenas-ai-trend) |
| [Thanksgiving PFP: Turn Your Selfie Into a Thanksgiving Profile Picture](makeviral/thanksgiving-pfp-ai-trend/PROMPTS.md) | `thanksgiving-pfp-ai-trend` | 2026-11-06 | 6 | ✅ | [link](https://www.makeviral.ai/templates/thanksgiving-pfp-ai-trend) |
| [Teletubbies AI Video: the Mud Hole Fall With Your Face](makeviral/teletubbies-ai-video/PROMPTS.md) | `teletubbies-ai-video` | 2026-11-06 | 6 | ✅ | [link](https://www.makeviral.ai/templates/teletubbies-ai-video) |
| [Spider Filter Prank: A Big Hairy Spider Lands on Their Face](makeviral/spider-filter-prank-ai-trend/PROMPTS.md) | `spider-filter-prank-ai-trend` | 2026-11-06 | 4 | ✅ | [link](https://www.makeviral.ai/templates/spider-filter-prank-ai-trend) |
| [Snatch Back Splash AI: Steal It Back and Splash a Three](makeviral/snatch-back-splash-ai-trend/PROMPTS.md) | `snatch-back-splash-ai-trend` | 2026-11-06 | 3 | ✅ | [link](https://www.makeviral.ai/templates/snatch-back-splash-ai-trend) |
| [Rick Roll Meme: Put Yourself in the Never Gonna Give You Up Video](makeviral/rick-roll-ai-trend/PROMPTS.md) | `rick-roll-ai-trend` | 2026-11-06 | 4 | ✅ | [link](https://www.makeviral.ai/templates/rick-roll-ai-trend) |
| [Permission to Cry Sir: Salute, Shed One Tear and Ask the Line](makeviral/permission-to-cry-sir-ai-trend/PROMPTS.md) | `permission-to-cry-sir-ai-trend` | 2026-11-06 | 4 | ✅ | [link](https://www.makeviral.ai/templates/permission-to-cry-sir-ai-trend) |
| [Lorenzo Zurzolo AI Trend: Your Face in a Moody Rome Drama Scene](makeviral/lorenzo-zurzolo-ai-trend/PROMPTS.md) | `lorenzo-zurzolo-ai-trend` | 2026-11-06 | 3 | ✅ | [link](https://www.makeviral.ai/templates/lorenzo-zurzolo-ai-trend) |
| [Leo Cheers Meme: Raise Your Glass at a 1920s Gala](makeviral/leo-cheers-ai-trend/PROMPTS.md) | `leo-cheers-ai-trend` | 2026-11-06 | 4 | ✅ | [link](https://www.makeviral.ai/templates/leo-cheers-ai-trend) |
| [I Want Wings Trend: Your AI Glow Up After Shot From One Photo](makeviral/i-want-wings-ai-trend/PROMPTS.md) | `i-want-wings-ai-trend` | 2026-11-06 | 4 | ✅ | [link](https://www.makeviral.ai/templates/i-want-wings-ai-trend) |
| [I Love The Smiths AI: You in the Elevator Scene](makeviral/i-love-the-smiths-ai-trend/PROMPTS.md) | `i-love-the-smiths-ai-trend` | 2026-11-06 | 4 | ✅ | [link](https://www.makeviral.ai/templates/i-love-the-smiths-ai-trend) |
| [Housewife Dance AI: Do the Viral Routine From One Photo](makeviral/housewife-dance-ai-trend/PROMPTS.md) | `housewife-dance-ai-trend` | 2026-11-06 | 2 | ✅ | [link](https://www.makeviral.ai/templates/housewife-dance-ai-trend) |
| [Hangover Alan AI Trend: Dance at the Window With a Baby Carrier](makeviral/hangover-alan-ai-trend/PROMPTS.md) | `hangover-alan-ai-trend` | 2026-11-06 | 2 | ✅ | [link](https://www.makeviral.ai/templates/hangover-alan-ai-trend) |
| [Face Bouquet: Make a Flower Bouquet of Me From Your Selfies](makeviral/flower-bouquet-of-me-ai-trend/PROMPTS.md) | `flower-bouquet-of-me-ai-trend` | 2026-11-06 | 4 | ✅ | [link](https://www.makeviral.ai/templates/flower-bouquet-of-me-ai-trend) |
| [Dog Elevator Prank AI: Your Pet Pushes You Into the Lift](makeviral/dog-elevator-prank-ai-trend/PROMPTS.md) | `dog-elevator-prank-ai-trend` | 2026-11-06 | 3 | ✅ | [link](https://www.makeviral.ai/templates/dog-elevator-prank-ai-trend) |
| [Dog Couple Dance AI: The "With My Husband Before We Sleep" Pet Video](makeviral/dog-couple-dance-ai-trend/PROMPTS.md) | `dog-couple-dance-ai-trend` | 2026-11-06 | 4 | ✅ | [link](https://www.makeviral.ai/templates/dog-couple-dance-ai-trend) |
| [Dog Bohemian Rhapsody: Your Pet Sings at the Stadium Piano](makeviral/dog-bohemian-rhapsody-ai-trend/PROMPTS.md) | `dog-bohemian-rhapsody-ai-trend` | 2026-11-06 | 2 | ✅ | [link](https://www.makeviral.ai/templates/dog-bohemian-rhapsody-ai-trend) |
| [Diwali Transition AI: Your Dupatta Twirl Into a Sky of Fireworks](makeviral/diwali-fireworks-ai-transition/PROMPTS.md) | `diwali-fireworks-ai-transition` | 2026-11-06 | 3 | ✅ | [link](https://www.makeviral.ai/templates/diwali-fireworks-ai-transition) |
| [My Wife on November 1st: The Christmas Lights Run, With Your Faces](makeviral/christmas-lights-wife-ai-trend/PROMPTS.md) | `christmas-lights-wife-ai-trend` | 2026-11-06 | 2 | ✅ | [link](https://www.makeviral.ai/templates/christmas-lights-wife-ai-trend) |
| [Christmas Lights on Car AI: Light Up Your Own Car](makeviral/christmas-lights-car-ai-trend/PROMPTS.md) | `christmas-lights-car-ai-trend` | 2026-11-06 | 9 | ✅ | [link](https://www.makeviral.ai/templates/christmas-lights-car-ai-trend) |
| [Can I Ride Dance AI: Do the Viral TikTok Dance From One Photo](makeviral/can-i-ride-dance-ai-trend/PROMPTS.md) | `can-i-ride-dance-ai-trend` | 2026-11-06 | 3 | ✅ | [link](https://www.makeviral.ai/templates/can-i-ride-dance-ai-trend) |
| [Buggin Dance AI: Do the She Bugging Dance From One Photo](makeviral/buggin-dance-ai-trend/PROMPTS.md) | `buggin-dance-ai-trend` | 2026-11-06 | 2 | ✅ | [link](https://www.makeviral.ai/templates/buggin-dance-ai-trend) |
| [Beni Hatırlayınız: 10 Kasım Atatürk Yapay Zeka Videosu](makeviral/beni-hatirlayiniz-ai-trend/PROMPTS.md) | `beni-hatirlayiniz-ai-trend` | 2026-11-06 | 1 | ✅ | [link](https://www.makeviral.ai/templates/beni-hatirlayiniz-ai-trend) |
| [AI Baby Gangster: Turn Yourself Into a Cartoon Toddler Gangster](makeviral/ai-baby-gangster/PROMPTS.md) | `ai-baby-gangster` | 2026-11-06 | 3 | ✅ | [link](https://www.makeviral.ai/templates/ai-baby-gangster) |
| [Teach Me How to Dougie Dance: Your Clones Dance While You Eat](makeviral/teach-me-how-to-dougie-ai-trend/PROMPTS.md) | `teach-me-how-to-dougie-ai-trend` | 2026-11-05 | 2 | ✅ | [link](https://www.makeviral.ai/templates/teach-me-how-to-dougie-ai-trend) |
| [Somebody That I Used To Know AI: Sing the Painted Wall Duet With a Friend](makeviral/somebody-that-i-used-to-know-ai-trend/PROMPTS.md) | `somebody-that-i-used-to-know-ai-trend` | 2026-11-05 | 3 | ✅ | [link](https://www.makeviral.ai/templates/somebody-that-i-used-to-know-ai-trend) |
| [Lil Yachty Walkout AI: Do the Hardest Walk Out Ever](makeviral/lil-yachty-walkout-ai-trend/PROMPTS.md) | `lil-yachty-walkout-ai-trend` | 2026-11-05 | 2 | ✅ | [link](https://www.makeviral.ai/templates/lil-yachty-walkout-ai-trend) |
| [It's My Life Dog AI: Your Dog Sings in the Car](makeviral/its-my-life-dog-ai/PROMPTS.md) | `its-my-life-dog-ai` | 2026-11-05 | 3 | ✅ | [link](https://www.makeviral.ai/templates/its-my-life-dog-ai) |
| [Fish Cutting Meme: Chop the Giant Fish With Your Face](makeviral/fish-cutting-meme/PROMPTS.md) | `fish-cutting-meme` | 2026-11-05 | 2 | ✅ | [link](https://www.makeviral.ai/templates/fish-cutting-meme) |
| [Did Torobo Just Jump? Do the Leaf Costume AI Dance](makeviral/did-torobo-just-jump-allahwalai-ai-trend/PROMPTS.md) | `did-torobo-just-jump-allahwalai-ai-trend` | 2026-11-05 | 2 | ✅ | [link](https://www.makeviral.ai/templates/did-torobo-just-jump-allahwalai-ai-trend) |
| [Cutting the Branch You're Sitting On: Chop It and Fall in the River](makeviral/cutting-the-branch-ai-trend/PROMPTS.md) | `cutting-the-branch-ai-trend` | 2026-11-05 | 2 | ✅ | [link](https://www.makeviral.ai/templates/cutting-the-branch-ai-trend) |
| [Catel Madatorricelli AI Dance: The Courtyard Dance From One Photo](makeviral/catel-madatorricelli-ai-dance/PROMPTS.md) | `catel-madatorricelli-ai-dance` | 2026-11-05 | 2 | ✅ | [link](https://www.makeviral.ai/templates/catel-madatorricelli-ai-dance) |
| [Ba Ba Ba Dance AI: Do the Don't You Worry Bout a Thing Duo From Your Photos](makeviral/ba-ba-ba-dance-ai-trend/PROMPTS.md) | `ba-ba-ba-dance-ai-trend` | 2026-11-05 | 4 | ✅ | [link](https://www.makeviral.ai/templates/ba-ba-ba-dance-ai-trend) |
| [Angel Of My Dreams Trend: Your Angel Wings Reveal from One Photo](makeviral/angel-of-my-dreams-ai-trend/PROMPTS.md) | `angel-of-my-dreams-ai-trend` | 2026-11-05 | 3 | ✅ | [link](https://www.makeviral.ai/templates/angel-of-my-dreams-ai-trend) |
| [Santa Caught on Camera: Santa Visits Your Home and Says a Name](makeviral/ai-santa-caught-on-camera/PROMPTS.md) | `ai-santa-caught-on-camera` | 2026-11-05 | 5 | ✅ | [link](https://www.makeviral.ai/templates/ai-santa-caught-on-camera) |
| [AI Christmas Photo: A Christmas Photoshoot From One Selfie](makeviral/ai-christmas-photoshoot/PROMPTS.md) | `ai-christmas-photoshoot` | 2026-11-05 | 9 | ✅ | [link](https://www.makeviral.ai/templates/ai-christmas-photoshoot) |
| [Yes Yes I Love You Trend: Run Into the Night in a Black Dress](makeviral/yes-yes-i-love-you-ai-trend/PROMPTS.md) | `yes-yes-i-love-you-ai-trend` | 2026-11-04 | 2 | ✅ | [link](https://www.makeviral.ai/templates/yes-yes-i-love-you-ai-trend) |
| [Turn the Lights Off AI: Lose Yourself in the Club From One Photo](makeviral/turn-the-lights-off-ai-trend/PROMPTS.md) | `turn-the-lights-off-ai-trend` | 2026-11-04 | 2 | ✅ | [link](https://www.makeviral.ai/templates/turn-the-lights-off-ai-trend) |
| [I Am the One Who Knocks: Say the Famous Line With Your Own Face](makeviral/the-one-who-knocks-ai-trend/PROMPTS.md) | `the-one-who-knocks-ai-trend` | 2026-11-04 | 3 | ✅ | [link](https://www.makeviral.ai/templates/the-one-who-knocks-ai-trend) |
| [You Say Take Me Home, I Say Dom Perignon: Star in the Car Trend](makeviral/take-me-home-dom-perignon-ai-trend/PROMPTS.md) | `take-me-home-dom-perignon-ai-trend` | 2026-11-04 | 2 | ✅ | [link](https://www.makeviral.ai/templates/take-me-home-dom-perignon-ai-trend) |
| [Stadium Calm Down: Turn Your Back on a Roaring Crowd](makeviral/stadium-calm-down-ai-trend/PROMPTS.md) | `stadium-calm-down-ai-trend` | 2026-11-04 | 3 | ✅ | [link](https://www.makeviral.ai/templates/stadium-calm-down-ai-trend) |
| [AI Sofa Outfit Change Trend: Four Looks, One Spinning Camera](makeviral/sofa-outfit-change-ai-trend/PROMPTS.md) | `sofa-outfit-change-ai-trend` | 2026-11-04 | 4 | ✅ | [link](https://www.makeviral.ai/templates/sofa-outfit-change-ai-trend) |
| [Me Sitting and Doing Nothing Because I Have Too Many Things to Do: AI Pink Spa Cat](makeviral/me-sitting-and-doing-nothing-ai-trend/PROMPTS.md) | `me-sitting-and-doing-nothing-ai-trend` | 2026-11-04 | 2 | ✅ | [link](https://www.makeviral.ai/templates/me-sitting-and-doing-nothing-ai-trend) |
| [Lonyo Dance AI Trend: Lead the Dance Crew, You or Your Pet](makeviral/lonyo-ai-trend/PROMPTS.md) | `lonyo-ai-trend` | 2026-11-04 | 2 | ✅ | [link](https://www.makeviral.ai/templates/lonyo-ai-trend) |
| [Like JENNIE Dance AI: Lead 30 Backup Dancers From One Photo](makeviral/like-jennie-ai-trend/PROMPTS.md) | `like-jennie-ai-trend` | 2026-11-04 | 3 | ✅ | [link](https://www.makeviral.ai/templates/like-jennie-ai-trend) |
| [The Last Dance Trend: Spin Hand in Hand With Your Partner, Friend or Pet](makeviral/last-dance-ai-trend/PROMPTS.md) | `last-dance-ai-trend` | 2026-11-04 | 3 | ✅ | [link](https://www.makeviral.ai/templates/last-dance-ai-trend) |
| [I Just Beat The Case: Walk Out of the Courthouse in the Meme](makeviral/i-just-beat-the-case-ai-trend/PROMPTS.md) | `i-just-beat-the-case-ai-trend` | 2026-11-04 | 2 | ✅ | [link](https://www.makeviral.ai/templates/i-just-beat-the-case-ai-trend) |
| [Helicopter Skydive AI Video: Hang From the Skid, Then Let Go](makeviral/helicopter-skydive-ai-trend/PROMPTS.md) | `helicopter-skydive-ai-trend` | 2026-11-04 | 2 | ✅ | [link](https://www.makeviral.ai/templates/helicopter-skydive-ai-trend) |
| [Grau de Moto AI Video: You Pull the Wheelie](makeviral/grau-de-moto-ai-trend/PROMPTS.md) | `grau-de-moto-ai-trend` | 2026-11-04 | 4 | ✅ | [link](https://www.makeviral.ai/templates/grau-de-moto-ai-trend) |
| [Gimme Purr Gimme Meow: Your AI Outfit Check](makeviral/gimme-purr-gimme-meow-ai-trend/PROMPTS.md) | `gimme-purr-gimme-meow-ai-trend` | 2026-11-04 | 2 | ✅ | [link](https://www.makeviral.ai/templates/gimme-purr-gimme-meow-ai-trend) |
| [Giant Hands Dress Up: Get Ready at Doll Size](makeviral/giant-hands-dress-up-ai-trend/PROMPTS.md) | `giant-hands-dress-up-ai-trend` | 2026-11-04 | 4 | ✅ | [link](https://www.makeviral.ai/templates/giant-hands-dress-up-ai-trend) |
| [Eşref Tek Yapay Zeka: Become the Lead of a Black and White Crime Drama](makeviral/esref-tek-ai-trend/PROMPTS.md) | `esref-tek-ai-trend` | 2026-11-04 | 4 | ✅ | [link](https://www.makeviral.ai/templates/esref-tek-ai-trend) |
| [Dancing Crocodiles: Join the Viral Alligator Dance](makeviral/dancing-crocodiles-ai/PROMPTS.md) | `dancing-crocodiles-ai` | 2026-11-04 | 4 | ✅ | [link](https://www.makeviral.ai/templates/dancing-crocodiles-ai) |
| [Convertible Coffee Drive AI: Coffee, Top Down, You at the Wheel](makeviral/convertible-coffee-drive-ai-trend/PROMPTS.md) | `convertible-coffee-drive-ai-trend` | 2026-11-04 | 3 | ✅ | [link](https://www.makeviral.ai/templates/convertible-coffee-drive-ai-trend) |
| [Christmas PFP: Turn Your Photo Into a Christmas Profile Picture](makeviral/christmas-pfp-ai-trend/PROMPTS.md) | `christmas-pfp-ai-trend` | 2026-11-04 | 4 | ✅ | [link](https://www.makeviral.ai/templates/christmas-pfp-ai-trend) |
| [Car Falling From Sky AI Trend: Your Car Drops Out of the Clouds](makeviral/car-falling-from-sky-ai-trend/PROMPTS.md) | `car-falling-from-sky-ai-trend` | 2026-11-04 | 2 | ✅ | [link](https://www.makeviral.ai/templates/car-falling-from-sky-ai-trend) |
| [Capybara Couple AI Video: Turn You Two Into the Capybaras](makeviral/capybara-couple-ai-video/PROMPTS.md) | `capybara-couple-ai-video` | 2026-11-04 | 4 | ✅ | [link](https://www.makeviral.ai/templates/capybara-couple-ai-video) |
| [Boyfriend Picks You Up Every Day AI: The POV Car Trend With Your Face](makeviral/boyfriend-picks-you-up-every-day-ai-trend/PROMPTS.md) | `boyfriend-picks-you-up-every-day-ai-trend` | 2026-11-04 | 2 | ✅ | [link](https://www.makeviral.ai/templates/boyfriend-picks-you-up-every-day-ai-trend) |
| [Baby Justin Bieber Trend: Pass the Song Around With Your Friends](makeviral/baby-lip-sync-ai-trend/PROMPTS.md) | `baby-lip-sync-ai-trend` | 2026-11-04 | 3 | ✅ | [link](https://www.makeviral.ai/templates/baby-lip-sync-ai-trend) |
| [Asereje Trend: Lip-Sync The Ketchup Song With Your Photo](makeviral/asereje-ketchup-song-ai-trend/PROMPTS.md) | `asereje-ketchup-song-ai-trend` | 2026-11-04 | 2 | ✅ | [link](https://www.makeviral.ai/templates/asereje-ketchup-song-ai-trend) |
| [AI Walking Effect: Your Photo Walks Toward the Camera Like a Model](makeviral/ai-walking-effect/PROMPTS.md) | `ai-walking-effect` | 2026-11-04 | 5 | ✅ | [link](https://www.makeviral.ai/templates/ai-walking-effect) |
| [AI Car Edit: Your Car in a Cinematic Night Edit, From One Photo](makeviral/ai-car-edit/PROMPTS.md) | `ai-car-edit` | 2026-11-04 | 1 | ✅ | [link](https://www.makeviral.ai/templates/ai-car-edit) |
| [Trouble Maker Dance AI: Do the K-pop Duet With Your Partner](makeviral/trouble-maker-ai-dance/PROMPTS.md) | `trouble-maker-ai-dance` | 2026-11-03 | 3 | ✅ | [link](https://www.makeviral.ai/templates/trouble-maker-ai-dance) |
| [Stateside Dance AI: Do the Viral Stateside Trend From One Photo](makeviral/stateside-dance-ai-trend/PROMPTS.md) | `stateside-dance-ai-trend` | 2026-11-03 | 2 | ✅ | [link](https://www.makeviral.ai/templates/stateside-dance-ai-trend) |
| [I'm the One Trend: The Shoulder Carry Flip, Starring You Two](makeviral/shoulder-carry-im-the-one-ai-trend/PROMPTS.md) | `shoulder-carry-im-the-one-ai-trend` | 2026-11-03 | 3 | ✅ | [link](https://www.makeviral.ai/templates/shoulder-carry-im-the-one-ai-trend) |
| [Police Chase AI Video: You Outrun the Police Over a Bus Roof](makeviral/police-chase-ai-trend/PROMPTS.md) | `police-chase-ai-trend` | 2026-11-03 | 3 | ✅ | [link](https://www.makeviral.ai/templates/police-chase-ai-trend) |
| [Pimp Walk Entrance: Walk In Like You Own the Place](makeviral/pimpwalk-entrance-ai-trend/PROMPTS.md) | `pimpwalk-entrance-ai-trend` | 2026-11-03 | 7 | ✅ | [link](https://www.makeviral.ai/templates/pimpwalk-entrance-ai-trend) |
| [Mr and Mrs Stretchy AI Trend: Become the Clay Couple Who Wreck the Kitchen](makeviral/mr-and-mrs-stretchy-ai-trend/PROMPTS.md) | `mr-and-mrs-stretchy-ai-trend` | 2026-11-03 | 4 | ✅ | [link](https://www.makeviral.ai/templates/mr-and-mrs-stretchy-ai-trend) |
| [Mafia Boss Filter: You as the Black and White Mafia Boss](makeviral/mafia-boss-ai-filter/PROMPTS.md) | `mafia-boss-ai-filter` | 2026-11-03 | 3 | ✅ | [link](https://www.makeviral.ai/templates/mafia-boss-ai-filter) |
| [Kids Drawing to Life AI: Your Child's Drawing as a Real Video](makeviral/kids-drawing-to-life-ai/PROMPTS.md) | `kids-drawing-to-life-ai` | 2026-11-03 | 6 | ✅ | [link](https://www.makeviral.ai/templates/kids-drawing-to-life-ai) |
| [Flamingo Float AI Trend: Saved at the Edge of the Infinity Pool](makeviral/flamingo-float-ai-trend/PROMPTS.md) | `flamingo-float-ai-trend` | 2026-11-03 | 3 | ✅ | [link](https://www.makeviral.ai/templates/flamingo-float-ai-trend) |
| [Drink Fly Bump: Your Sunglasses and Drink Fly Into the Lens](makeviral/drink-fly-bump-ai-trend/PROMPTS.md) | `drink-fly-bump-ai-trend` | 2026-11-03 | 3 | ✅ | [link](https://www.makeviral.ai/templates/drink-fly-bump-ai-trend) |
| [Darts 170 Filter: Hit the Big Fish on Live TV With One Photo](makeviral/darts-170-ai-prank/PROMPTS.md) | `darts-170-ai-prank` | 2026-11-03 | 2 | ✅ | [link](https://www.makeviral.ai/templates/darts-170-ai-prank) |
| [58th Floor Anderson .Paak AI Trend: Rap the Duet in the Teal Studio](makeviral/58th-floor-ai-trend/PROMPTS.md) | `58th-floor-ai-trend` | 2026-11-03 | 4 | ✅ | [link](https://www.makeviral.ai/templates/58th-floor-ai-trend) |
| [Your Next Opponent Is You: Face Your Younger Self](makeviral/your-next-opponent-is-you-ai-trend/PROMPTS.md) | `your-next-opponent-is-you-ai-trend` | 2026-11-02 | 3 | ✅ | [link](https://www.makeviral.ai/templates/your-next-opponent-is-you-ai-trend) |
| [Strike A Pole: Two Cats Dancing at the Lamp Post, Starring Your Pets](makeviral/strike-a-pole-ai-trend/PROMPTS.md) | `strike-a-pole-ai-trend` | 2026-11-02 | 3 | ✅ | [link](https://www.makeviral.ai/templates/strike-a-pole-ai-trend) |
| [Quiet on the Creek Dance AI: Do the Shush and the Bounce From One Photo](makeviral/quiet-on-the-creek-ai-trend/PROMPTS.md) | `quiet-on-the-creek-ai-trend` | 2026-11-02 | 3 | ✅ | [link](https://www.makeviral.ai/templates/quiet-on-the-creek-ai-trend) |
| [Monkey Eating Apple AI: A Macaque Steals Your Apple](makeviral/monkey-eating-apple-ai-trend/PROMPTS.md) | `monkey-eating-apple-ai-trend` | 2026-11-02 | 3 | ✅ | [link](https://www.makeviral.ai/templates/monkey-eating-apple-ai-trend) |
| [I Don't Listen to Opinions Baby Dance: Your Baby Claps, Pats Its Chest and Shakes Off the Haters](makeviral/i-dont-listen-to-opinions-baby-dance/PROMPTS.md) | `i-dont-listen-to-opinions-baby-dance` | 2026-11-02 | 3 | ✅ | [link](https://www.makeviral.ai/templates/i-dont-listen-to-opinions-baby-dance) |
| [Your First Time in a Fancy Cafe: Star in the Viral Clip](makeviral/first-time-in-a-fancy-cafe-ai-trend/PROMPTS.md) | `first-time-in-a-fancy-cafe-ai-trend` | 2026-11-02 | 5 | ✅ | [link](https://www.makeviral.ai/templates/first-time-in-a-fancy-cafe-ai-trend) |
| [End of Watch Locker Scene AI: Show Your Gear to the Camera](makeviral/end-of-watch-locker-scene-ai-trend/PROMPTS.md) | `end-of-watch-locker-scene-ai-trend` | 2026-11-02 | 7 | ✅ | [link](https://www.makeviral.ai/templates/end-of-watch-locker-scene-ai-trend) |
| [Closing Door Prank: Sprint at the Door Before It Shuts](makeviral/closing-door-prank-ai-trend/PROMPTS.md) | `closing-door-prank-ai-trend` | 2026-11-02 | 3 | ✅ | [link](https://www.makeviral.ai/templates/closing-door-prank-ai-trend) |
| [Chipmunks Dance AI: Put Your Trio in the You Spin Me Round Trend](makeviral/chipmunks-dance-ai-trend/PROMPTS.md) | `chipmunks-dance-ai-trend` | 2026-11-02 | 4 | ✅ | [link](https://www.makeviral.ai/templates/chipmunks-dance-ai-trend) |
| [Bicep Heart Trend AI: Flex a Heart on Your Arm From One Photo](makeviral/bicep-heart-ai-trend/PROMPTS.md) | `bicep-heart-ai-trend` | 2026-11-02 | 2 | ✅ | [link](https://www.makeviral.ai/templates/bicep-heart-ai-trend) |
| [Baby Riding Reindeer With Santa AI Video: Your Little One's Christmas Ride](makeviral/baby-reindeer-santa-ai-video/PROMPTS.md) | `baby-reindeer-santa-ai-video` | 2026-11-02 | 4 | ✅ | [link](https://www.makeviral.ai/templates/baby-reindeer-santa-ai-video) |
| [3D Letters AI Photo: You and the Giant Letters of the Month](makeviral/3d-month-letters-ai-photo/PROMPTS.md) | `3d-month-letters-ai-photo` | 2026-11-02 | 5 | ✅ | [link](https://www.makeviral.ai/templates/3d-month-letters-ai-photo) |
| [24K Magic AI: Dance on the Cruise Ship Deck Like Dracula](makeviral/24k-magic-ai-trend/PROMPTS.md) | `24k-magic-ai-trend` | 2026-11-02 | 3 | ✅ | [link](https://www.makeviral.ai/templates/24k-magic-ai-trend) |
| [Paws At You: Make Your Pet the Big-Eyed Snow Leopard](makeviral/snow-leopard-paws-at-you-ai/PROMPTS.md) | `snow-leopard-paws-at-you-ai` | 2026-11-01 | 7 | ✅ | [link](https://www.makeviral.ai/templates/snow-leopard-paws-at-you-ai) |
| [Smooth Criminal Dance AI: The Viral Routine From One Photo](makeviral/smooth-criminal-dance-ai-trend/PROMPTS.md) | `smooth-criminal-dance-ai-trend` | 2026-11-01 | 3 | ✅ | [link](https://www.makeviral.ai/templates/smooth-criminal-dance-ai-trend) |
| [Rugrats Filter: Your Group Photo as a 90s Cartoon](makeviral/rugrats-cartoon-ai-filter/PROMPTS.md) | `rugrats-cartoon-ai-filter` | 2026-11-01 | 3 | ✅ | [link](https://www.makeviral.ai/templates/rugrats-cartoon-ai-filter) |
| [Mabel Matiz Umrumdışı AI Trend: You, Your Pet or Any Character Sings at the Piano](makeviral/mabel-matiz-umrumdisi/PROMPTS.md) | `mabel-matiz-umrumdisi` | 2026-11-01 | 3 | ✅ | [link](https://www.makeviral.ai/templates/mabel-matiz-umrumdisi) |
| [Jisoo Addicted Dance: Dance With Jisoo and Rosé From One Photo](makeviral/jisoo-addicted-ai-dance/PROMPTS.md) | `jisoo-addicted-ai-dance` | 2026-11-01 | 4 | ✅ | [link](https://www.makeviral.ai/templates/jisoo-addicted-ai-dance) |
| [Giant Ramp Climbing: Sprint Up the Dam Wall and Backflip Off the Top](makeviral/giant-ramp-climbing-ai-trend/PROMPTS.md) | `giant-ramp-climbing-ai-trend` | 2026-11-01 | 2 | ✅ | [link](https://www.makeviral.ai/templates/giant-ramp-climbing-ai-trend) |
| [AI Dog Video: You, Your Dog and the Snack It Fetches](makeviral/cutedog-ai-trend/PROMPTS.md) | `cutedog-ai-trend` | 2026-11-01 | 3 | ✅ | [link](https://www.makeviral.ai/templates/cutedog-ai-trend) |
| [AI Text Prank: The Fake House Photo You Text Your Dad](makeviral/ai-text-prank/PROMPTS.md) | `ai-text-prank` | 2026-11-01 | 4 | ✅ | [link](https://www.makeviral.ai/templates/ai-text-prank) |
| [Pick It Up Dance AI: Do the Pick It Up Make It Jump Dance From One Photo](makeviral/pick-it-up-dance-ai-trend/PROMPTS.md) | `pick-it-up-dance-ai-trend` | 2026-10-31 | 3 | ✅ | [link](https://www.makeviral.ai/templates/pick-it-up-dance-ai-trend) |
| [Mickey Mickey D's Dance AI: Do the Viral Two-Person Dance From Your Photos](makeviral/mickey-ds-dance-ai-trend/PROMPTS.md) | `mickey-ds-dance-ai-trend` | 2026-10-31 | 4 | ✅ | [link](https://www.makeviral.ai/templates/mickey-ds-dance-ai-trend) |
| [LISA Tarantino Dance: Do the Tarantino Challenge From One Photo](makeviral/lisa-tarantino-ai-dance/PROMPTS.md) | `lisa-tarantino-ai-dance` | 2026-10-31 | 3 | ✅ | [link](https://www.makeviral.ai/templates/lisa-tarantino-ai-dance) |
| [Si Tú Eres la Que Resuelve: the Black Panther Mirror Photo](makeviral/dark-mirror-reflection-ai-trend/PROMPTS.md) | `dark-mirror-reflection-ai-trend` | 2026-10-31 | 3 | ✅ | [link](https://www.makeviral.ai/templates/dark-mirror-reflection-ai-trend) |
| [Cardo, Your Dinner Is Ready: Make the Meme With Your Friend](makeviral/cardo-dinner-ai-trend/PROMPTS.md) | `cardo-dinner-ai-trend` | 2026-10-31 | 2 | ✅ | [link](https://www.makeviral.ai/templates/cardo-dinner-ai-trend) |
| [Car Alarm Dance AI: Dance by the Red Car When the Alarm Goes Off](makeviral/car-alarm-dance-ai-trend/PROMPTS.md) | `car-alarm-dance-ai-trend` | 2026-10-31 | 2 | ✅ | [link](https://www.makeviral.ai/templates/car-alarm-dance-ai-trend) |
| [Birds of a Feather Trend: Take the Chair in the Music Video Scene](makeviral/birds-of-a-feather-ai-trend/PROMPTS.md) | `birds-of-a-feather-ai-trend` | 2026-10-31 | 6 | ✅ | [link](https://www.makeviral.ai/templates/birds-of-a-feather-ai-trend) |
| [Baby Born With Mustache: Make the Viral AI Meme From One Photo](makeviral/baby-mustache-ai-trend/PROMPTS.md) | `baby-mustache-ai-trend` | 2026-10-31 | 4 | ✅ | [link](https://www.makeviral.ai/templates/baby-mustache-ai-trend) |
| [Anıtkabir Yapay Zeka: You in Front of the Colonnade, for 29 Ekim and 10 Kasım](makeviral/anitkabir-ai-trend/PROMPTS.md) | `anitkabir-ai-trend` | 2026-10-31 | 7 | ✅ | [link](https://www.makeviral.ai/templates/anitkabir-ai-trend) |
| [Pumpkin Kick AI Trend: Spin, Kick, Freeze, "Halloween"](makeviral/pumpkin-kick-ai-trend/PROMPTS.md) | `pumpkin-kick-ai-trend` | 2026-10-30 | 2 | ✅ | [link](https://www.makeviral.ai/templates/pumpkin-kick-ai-trend) |
| [Seal Filter: Turn Your Dog or Cat Into a Chubby Seal](makeviral/pet-seal-filter-ai/PROMPTS.md) | `pet-seal-filter-ai` | 2026-10-30 | 2 | ✅ | [link](https://www.makeviral.ai/templates/pet-seal-filter-ai) |
| [Passenger Princess AI: Your Couple in the Off Duty Car Clip](makeviral/passenger-princess-ai-trend/PROMPTS.md) | `passenger-princess-ai-trend` | 2026-10-30 | 4 | ✅ | [link](https://www.makeviral.ai/templates/passenger-princess-ai-trend) |
| [Lil T Jones Dance AI: Make Your Baby, You or Your Pet Do the Lil T Jones](makeviral/lil-t-jones-ai-dance/PROMPTS.md) | `lil-t-jones-ai-dance` | 2026-10-30 | 3 | ✅ | [link](https://www.makeviral.ai/templates/lil-t-jones-ai-dance) |
| [Hop Hop Hop AI Dance: Do the Viral Duo Swap From Your Photos](makeviral/hop-hop-hop-ai-dance/PROMPTS.md) | `hop-hop-hop-ai-dance` | 2026-10-30 | 3 | ✅ | [link](https://www.makeviral.ai/templates/hop-hop-hop-ai-dance) |
| [I Just Woke Up From a Fuzzy Dream: Do the Skeur Dance From One Photo](makeviral/fuzzy-dream-dance-ai-trend/PROMPTS.md) | `fuzzy-dream-dance-ai-trend` | 2026-10-30 | 3 | ✅ | [link](https://www.makeviral.ai/templates/fuzzy-dream-dance-ai-trend) |
| [I Hope He Buys You Flowers Trend: Pull a Flower Out of Your Nose](makeviral/flower-nose-ai-trend/PROMPTS.md) | `flower-nose-ai-trend` | 2026-10-30 | 2 | ✅ | [link](https://www.makeviral.ai/templates/flower-nose-ai-trend) |
| [Outfits of the Week AI: Seven Days, One Door, a New Look Every Day](makeviral/fashion-week-outfit-ai-trend/PROMPTS.md) | `fashion-week-outfit-ai-trend` | 2026-10-30 | 3 | ✅ | [link](https://www.makeviral.ai/templates/fashion-week-outfit-ai-trend) |
| [Dog Bartender AI: Your Pet Makes the $1 vs $5 vs $50 Drink](makeviral/dog-bartender-ai-trend/PROMPTS.md) | `dog-bartender-ai-trend` | 2026-10-30 | 3 | ✅ | [link](https://www.makeviral.ai/templates/dog-bartender-ai-trend) |
| [Couple Eye Trend: Your Initials Drawn in Red Eye Veins](makeviral/couple-eye-initials-ai-trend/PROMPTS.md) | `couple-eye-initials-ai-trend` | 2026-10-30 | 3 | ✅ | [link](https://www.makeviral.ai/templates/couple-eye-initials-ai-trend) |
| [Closed Door AI Trend: The Door Stays Shut, Every Wall Opens](makeviral/closed-door-ai-trend/PROMPTS.md) | `closed-door-ai-trend` | 2026-10-30 | 2 | ✅ | [link](https://www.makeviral.ai/templates/closed-door-ai-trend) |
| [Charlie Brown Christmas Trend: Turn Your Photo Into the Snoopy Christmas Cartoon](makeviral/charlie-brown-christmas-ai-trend/PROMPTS.md) | `charlie-brown-christmas-ai-trend` | 2026-10-30 | 7 | ✅ | [link](https://www.makeviral.ai/templates/charlie-brown-christmas-ai-trend) |
| [Cat Middle Finger: Make Your Pet Flip Off the Camera](makeviral/cat-middle-finger-ai-trend/PROMPTS.md) | `cat-middle-finger-ai-trend` | 2026-10-30 | 2 | ✅ | [link](https://www.makeviral.ai/templates/cat-middle-finger-ai-trend) |
| [Bye Bye Trend AI: Laugh, Wave Bye Bye, Come Back Changed](makeviral/bye-bye-outfit-change-ai-trend/PROMPTS.md) | `bye-bye-outfit-change-ai-trend` | 2026-10-30 | 3 | ✅ | [link](https://www.makeviral.ai/templates/bye-bye-outfit-change-ai-trend) |
| [BABYMONSTER DESERVE AI Video: You in the Rain at Night](makeviral/babymonster-deserve-ai-video/PROMPTS.md) | `babymonster-deserve-ai-video` | 2026-10-30 | 2 | ✅ | [link](https://www.makeviral.ai/templates/babymonster-deserve-ai-video) |
| [AI Red Riding Hood: Walk Out of the Snow With the Wolves](makeviral/ai-red-riding-hood/PROMPTS.md) | `ai-red-riding-hood` | 2026-10-30 | 2 | ✅ | [link](https://www.makeviral.ai/templates/ai-red-riding-hood) |
| [Witch Flying on Broom Video: Fly Beside the Metro Train](makeviral/witch-flying-on-broom-video/PROMPTS.md) | `witch-flying-on-broom-video` | 2026-10-29 | 2 | ✅ | [link](https://www.makeviral.ai/templates/witch-flying-on-broom-video) |
| [Tung Tung Tung Sahur Dance: Dance Side by Side With the Log](makeviral/tung-tung-tung-sahur-ai-dance/PROMPTS.md) | `tung-tung-tung-sahur-ai-dance` | 2026-10-29 | 3 | ✅ | [link](https://www.makeviral.ai/templates/tung-tung-tung-sahur-ai-dance) |
| [Transmission 5 Dance AI: Join the Parking Lot Electro Duo From One Photo](makeviral/transmission-5-dance-ai-trend/PROMPTS.md) | `transmission-5-dance-ai-trend` | 2026-10-29 | 2 | ✅ | [link](https://www.makeviral.ai/templates/transmission-5-dance-ai-trend) |
| [Then I Walk In Meme: Make It With Your Own Walk-In](makeviral/then-i-walk-in-ai-trend/PROMPTS.md) | `then-i-walk-in-ai-trend` | 2026-10-29 | 4 | ✅ | [link](https://www.makeviral.ai/templates/then-i-walk-in-ai-trend) |
| [Run Fast AI Effect: Your Chairs, Car or House Grow Legs and Run Away](makeviral/run-fast-ai-effect/PROMPTS.md) | `run-fast-ai-effect` | 2026-10-29 | 2 | ✅ | [link](https://www.makeviral.ai/templates/run-fast-ai-effect) |
| [Photogenic Filter: Your Photo Shoot in Slow Motion and Freeze Frames](makeviral/photogenic-filter/PROMPTS.md) | `photogenic-filter` | 2026-10-29 | 4 | ✅ | [link](https://www.makeviral.ai/templates/photogenic-filter) |
| [Meri Nas Nas Mein Bahe Hai: Glowing Veins That End on Your Letter](makeviral/meri-nas-nas-mein-ai-trend/PROMPTS.md) | `meri-nas-nas-mein-ai-trend` | 2026-10-29 | 2 | ✅ | [link](https://www.makeviral.ai/templates/meri-nas-nas-mein-ai-trend) |
| [Le Dije a ChatGPT Que Me Pusiera Esto: Your AI Look Change](makeviral/le-dije-a-chatgpt-ai-trend/PROMPTS.md) | `le-dije-a-chatgpt-ai-trend` | 2026-10-29 | 4 | ✅ | [link](https://www.makeviral.ai/templates/le-dije-a-chatgpt-ai-trend) |
| [Just a Lil Bit Dance AI: Do the Viral Trio Groove From Your Photos](makeviral/just-a-lil-bit-ai-dance/PROMPTS.md) | `just-a-lil-bit-ai-dance` | 2026-10-29 | 5 | ✅ | [link](https://www.makeviral.ai/templates/just-a-lil-bit-ai-dance) |
| [Halloween Makeup Filter: Flip Your Hair, Reveal a Pro SFX Look](makeviral/halloween-makeup-filter/PROMPTS.md) | `halloween-makeup-filter` | 2026-10-29 | 2 | ✅ | [link](https://www.makeviral.ai/templates/halloween-makeup-filter) |
| [Halloween Ceiling Fan Trend: A New Costume on Every Blade Pass](makeviral/halloween-ceiling-fan-trend/PROMPTS.md) | `halloween-ceiling-fan-trend` | 2026-10-29 | 2 | ✅ | [link](https://www.makeviral.ai/templates/halloween-ceiling-fan-trend) |
| [Coffee Making AI Video: Put Anyone, Any Pet or Any Character in the Kitchen](makeviral/coffee-making-ai-video/PROMPTS.md) | `coffee-making-ai-video` | 2026-10-29 | 7 | ✅ | [link](https://www.makeviral.ai/templates/coffee-making-ai-video) |
| [Boyfriend Makeup Prank: Give Him Full Glam From One Photo](makeviral/boyfriend-makeup-prank-filter/PROMPTS.md) | `boyfriend-makeup-prank-filter` | 2026-10-29 | 1 | ✅ | [link](https://www.makeviral.ai/templates/boyfriend-makeup-prank-filter) |
| [Birthday Car Trend: Drift In, Lean Out, Blow Out the Candles](makeviral/birthday-car-ai-trend/PROMPTS.md) | `birthday-car-ai-trend` | 2026-10-29 | 4 | ✅ | [link](https://www.makeviral.ai/templates/birthday-car-ai-trend) |
| [Atatürk ile Fotoğraf: Your Photo Next to the Portrait, for 29 Ekim and 10 Kasım](makeviral/ataturk-ile-fotograf-ai-trend/PROMPTS.md) | `ataturk-ile-fotograf-ai-trend` | 2026-10-29 | 5 | ✅ | [link](https://www.makeviral.ai/templates/ataturk-ile-fotograf-ai-trend) |
| [Atam İzindeyiz Prompt: Walk Beside the Atatürk Silhouette (Yapay Zeka Video)](makeviral/atam-izindeyiz-ai-trend/PROMPTS.md) | `atam-izindeyiz-ai-trend` | 2026-10-29 | 5 | ✅ | [link](https://www.makeviral.ai/templates/atam-izindeyiz-ai-trend) |
| [AI Witch Video: You in the '60s Witchcore Reel](makeviral/ai-witch-video/PROMPTS.md) | `ai-witch-video` | 2026-10-29 | 8 | ✅ | [link](https://www.makeviral.ai/templates/ai-witch-video) |
| [Mini Me AI: Make the Tiny You That Eats Ice Cream](makeviral/ai-mini-me-trend/PROMPTS.md) | `ai-mini-me-trend` | 2026-10-29 | 1 | ✅ | [link](https://www.makeviral.ai/templates/ai-mini-me-trend) |
| [Mentalist AI Trend: Put Your Face on Patrick Jane in the Black-and-White Montage](makeviral/ai-mentalist-trend/PROMPTS.md) | `ai-mentalist-trend` | 2026-10-29 | 2 | ✅ | [link](https://www.makeviral.ai/templates/ai-mentalist-trend) |
| [2027 New Year AI Trend: You Climb the Giant 2027 Letters](makeviral/2027-new-year-ai-trend/PROMPTS.md) | `2027-new-year-ai-trend` | 2026-10-29 | 10 | ✅ | [link](https://www.makeviral.ai/templates/2027-new-year-ai-trend) |
| [Street Light Trend: Slide Into the Close-Up Under the Lamp](makeviral/street-light-slide-ai-effect/PROMPTS.md) | `street-light-slide-ai-effect` | 2026-10-28 | 1 | ✅ | [link](https://www.makeviral.ai/templates/street-light-slide-ai-effect) |
| [Skull Cap Trend AI: Put On the Skull Cap, Become the Chad](makeviral/skull-cap-ai-trend/PROMPTS.md) | `skull-cap-ai-trend` | 2026-10-28 | 2 | ✅ | [link](https://www.makeviral.ai/templates/skull-cap-ai-trend) |
| [She Kisses My Boo Boos Trend: Your Boyfriend, Tiny, on Your Hip](makeviral/she-kisses-my-boo-boos-ai-trend/PROMPTS.md) | `she-kisses-my-boo-boos-ai-trend` | 2026-10-28 | 1 | ✅ | [link](https://www.makeviral.ai/templates/she-kisses-my-boo-boos-ai-trend) |
| [Shaving Cream Trend: Wipe Your Chin, Reveal the Foam](makeviral/shaving-cream-trend/PROMPTS.md) | `shaving-cream-trend` | 2026-10-28 | 3 | ✅ | [link](https://www.makeviral.ai/templates/shaving-cream-trend) |
| [Parrot Dance AI: Your Pet Leads the Dancing Parrots](makeviral/parrot-dance-ai-trend/PROMPTS.md) | `parrot-dance-ai-trend` | 2026-10-28 | 3 | ✅ | [link](https://www.makeviral.ai/templates/parrot-dance-ai-trend) |
| [Grease Trend AI: Dance the Carnival Finale as Sandy and Danny](makeviral/grease-dance-ai-trend/PROMPTS.md) | `grease-dance-ai-trend` | 2026-10-28 | 2 | ✅ | [link](https://www.makeviral.ai/templates/grease-dance-ai-trend) |
| [Dog Dance Crew AI: Your Dog Leads the Crew](makeviral/dog-dance-crew-ai-trend/PROMPTS.md) | `dog-dance-crew-ai-trend` | 2026-10-28 | 2 | ✅ | [link](https://www.makeviral.ai/templates/dog-dance-crew-ai-trend) |
| [Dayımın Çocukları Mermiye Kafa Atıyor AI: You and a Friend in the Kolpaçino Car Scene](makeviral/dayimin-cocuklari-ai-trend/PROMPTS.md) | `dayimin-cocuklari-ai-trend` | 2026-10-28 | 1 | ✅ | [link](https://www.makeviral.ai/templates/dayimin-cocuklari-ai-trend) |
| [Bécane Yamê AI Trend: Sing Bécane in the Orange Studio](makeviral/becane-ai-trend/PROMPTS.md) | `becane-ai-trend` | 2026-10-28 | 2 | ✅ | [link](https://www.makeviral.ai/templates/becane-ai-trend) |
| [AI Couple Prank: Drop Them Off the Cliff Plank](makeviral/ai-couple-prank-cliff/PROMPTS.md) | `ai-couple-prank-cliff` | 2026-10-28 | 1 | ✅ | [link](https://www.makeviral.ai/templates/ai-couple-prank-cliff) |
| [AI Cat Story: Put Your Own Cat in a 3D Cat Soap Opera](makeviral/ai-cat-story/PROMPTS.md) | `ai-cat-story` | 2026-10-28 | 3 | ✅ | [link](https://www.makeviral.ai/templates/ai-cat-story) |
| [Nestle Crunch Trend: Star in the 1980s Crunch Commercial](makeviral/nestle-crunch-ai-ad/PROMPTS.md) | `nestle-crunch-ai-ad` | 2026-10-27 | 2 | ✅ | [link](https://www.makeviral.ai/templates/nestle-crunch-ai-ad) |
| [Rich Masha: Masha and the Bear AI Trend](makeviral/masha-and-the-bear-ai-trend/PROMPTS.md) | `masha-and-the-bear-ai-trend` | 2026-10-27 | 4 | ✅ | [link](https://www.makeviral.ai/templates/masha-and-the-bear-ai-trend) |
| [iPhone Kupi Dance AI: Do the Win William Trend From One Photo](makeviral/iphone-kupi-dance-ai-trend/PROMPTS.md) | `iphone-kupi-dance-ai-trend` | 2026-10-27 | 1 | ✅ | [link](https://www.makeviral.ai/templates/iphone-kupi-dance-ai-trend) |
| [I'm So In Love With You Dance: Do the TikTok Meme From Your Photo](makeviral/im-so-in-love-with-you-ai-dance/PROMPTS.md) | `im-so-in-love-with-you-ai-dance` | 2026-10-27 | 1 | ✅ | [link](https://www.makeviral.ai/templates/im-so-in-love-with-you-ai-dance) |
| [I'm Not Yo B No More Dance: Do the Steve Glover Dance From Your Photo](makeviral/im-not-yo-b-no-more-ai-dance/PROMPTS.md) | `im-not-yo-b-no-more-ai-dance` | 2026-10-27 | 2 | ✅ | [link](https://www.makeviral.ai/templates/im-not-yo-b-no-more-ai-dance) |
| [Hideaway Trend: Do the Viral Kiesza Dance From Your Photo](makeviral/hideaway-dance-ai-trend/PROMPTS.md) | `hideaway-dance-ai-trend` | 2026-10-27 | 3 | ✅ | [link](https://www.makeviral.ai/templates/hideaway-dance-ai-trend) |
| [Hearts2Hearts Next Chapter Dance: Do the Challenge From a Photo](makeviral/hearts2hearts-next-chapter-ai-dance/PROMPTS.md) | `hearts2hearts-next-chapter-ai-dance` | 2026-10-27 | 2 | ✅ | [link](https://www.makeviral.ai/templates/hearts2hearts-next-chapter-ai-dance) |
| [Deep Down In My Heart, I Still Love You: The Crying Meme Starring You and a Friend](makeviral/deep-down-in-my-heart-ai-trend/PROMPTS.md) | `deep-down-in-my-heart-ai-trend` | 2026-10-27 | 1 | ✅ | [link](https://www.makeviral.ai/templates/deep-down-in-my-heart-ai-trend) |
| [Bonito Bonito AI Baby Dance: Your Baby Sips, Hugs and Sways to Un Cafecito Riquito](makeviral/bonito-bonito-ai-baby-dance/PROMPTS.md) | `bonito-bonito-ai-baby-dance` | 2026-10-27 | 1 | ✅ | [link](https://www.makeviral.ai/templates/bonito-bonito-ai-baby-dance) |
| [Window Dance Trend: Get Caught Dancing at the Lit Window](makeviral/window-dance-ai-trend/PROMPTS.md) | `window-dance-ai-trend` | 2026-10-26 | 2 | ✅ | [link](https://www.makeviral.ai/templates/window-dance-ai-trend) |
| [Wassup in a Minute Trend: The Field Dance With 2 Friends, or Anime](makeviral/wassup-in-a-minute-ai-trend/PROMPTS.md) | `wassup-in-a-minute-ai-trend` | 2026-10-26 | 10 | ✅ | [link](https://www.makeviral.ai/templates/wassup-in-a-minute-ai-trend) |
| [Robot Girl AI: Become the Android at the Tech Expo and Get Your First Hug](makeviral/robot-girl-ai-trend/PROMPTS.md) | `robot-girl-ai-trend` | 2026-10-26 | 3 | ✅ | [link](https://www.makeviral.ai/templates/robot-girl-ai-trend) |
| [Is That What You Tell Your Little Puerto Rican Mami? Do the Dance From Your Photo](makeviral/puerto-rican-mami-ai-dance/PROMPTS.md) | `puerto-rican-mami-ai-dance` | 2026-10-26 | 2 | ✅ | [link](https://www.makeviral.ai/templates/puerto-rican-mami-ai-dance) |
| [Mandem in Disguise AI Trend: Turn Your Friends Into the Mandem](makeviral/mandem-in-disguise-ai-trend/PROMPTS.md) | `mandem-in-disguise-ai-trend` | 2026-10-26 | 2 | ✅ | [link](https://www.makeviral.ai/templates/mandem-in-disguise-ai-trend) |
| [Choosin' Texas Emo Version AI: Sing the Viral Rooftop Cover From One Photo](makeviral/choosin-texas-emo-ai-trend/PROMPTS.md) | `choosin-texas-emo-ai-trend` | 2026-10-26 | 1 | ✅ | [link](https://www.makeviral.ai/templates/choosin-texas-emo-ai-trend) |
| [Cat Human AI Video: Your Pet's Real Head on a Greedy Party Guest](makeviral/cat-human-ai-video/PROMPTS.md) | `cat-human-ai-video` | 2026-10-26 | 2 | ✅ | [link](https://www.makeviral.ai/templates/cat-human-ai-video) |
| [Bing Bing Bing Kicking AI: The Kicking Meme With a Friend or Two Pets](makeviral/bing-bing-bing-kicking-ai-trend/PROMPTS.md) | `bing-bing-bing-kicking-ai-trend` | 2026-10-26 | 3 | ✅ | [link](https://www.makeviral.ai/templates/bing-bing-bing-kicking-ai-trend) |
| [AI Elf Dance: You and Your Friends as Dancing Christmas Elves](makeviral/ai-elf-dance-video/PROMPTS.md) | `ai-elf-dance-video` | 2026-10-26 | 4 | ✅ | [link](https://www.makeviral.ai/templates/ai-elf-dance-video) |
| [AI Drama Short Film: You Two as the Loyal Husband and His Wife](makeviral/ai-drama-short-film/PROMPTS.md) | `ai-drama-short-film` | 2026-10-26 | 1 | ✅ | [link](https://www.makeviral.ai/templates/ai-drama-short-film) |
| [AI Concert Video: Sing and Rap on a Huge Concert Stage From One Photo](makeviral/ai-concert-singing-video/PROMPTS.md) | `ai-concert-singing-video` | 2026-10-26 | 2 | ✅ | [link](https://www.makeviral.ai/templates/ai-concert-singing-video) |
| [AI Aging Filter: See Yourself Get Older, Age by Age, From One Photo](makeviral/ai-aging-filter/PROMPTS.md) | `ai-aging-filter` | 2026-10-26 | 1 | ✅ | [link](https://www.makeviral.ai/templates/ai-aging-filter) |
| [Tiny Desk AI: Sing Lead at Your Own Office-Desk Concert](makeviral/tiny-desk-ai-trend/PROMPTS.md) | `tiny-desk-ai-trend` | 2026-10-25 | 5 | ✅ | [link](https://www.makeviral.ai/templates/tiny-desk-ai-trend) |
| [Three Bogatyrs AI Trend: The Back to Back Lip Sync With Your Photo](makeviral/three-bogatyrs-ai-trend/PROMPTS.md) | `three-bogatyrs-ai-trend` | 2026-10-25 | 2 | ✅ | [link](https://www.makeviral.ai/templates/three-bogatyrs-ai-trend) |
| [Talk Dirty Dance AI: Lead the Concert Dance Break From One Photo](makeviral/talk-dirty-dance-ai-trend/PROMPTS.md) | `talk-dirty-dance-ai-trend` | 2026-10-25 | 2 | ✅ | [link](https://www.makeviral.ai/templates/talk-dirty-dance-ai-trend) |
| [Skyfall AI Trend: Fall From Heaven Through the Clouds](makeviral/skyfall-ai-trend/PROMPTS.md) | `skyfall-ai-trend` | 2026-10-25 | 3 | ✅ | [link](https://www.makeviral.ai/templates/skyfall-ai-trend) |
| [Shaking Head Trend: Your Pet's Smug, Slow Head Shake From One Photo](makeviral/shaking-head-ai-trend/PROMPTS.md) | `shaking-head-ai-trend` | 2026-10-25 | 3 | ✅ | [link](https://www.makeviral.ai/templates/shaking-head-ai-trend) |
| [Pray For Me Trend AI: The Slow Mo Dance and Run, From Your Photos](makeviral/pray-for-me-slow-mo-ai-trend/PROMPTS.md) | `pray-for-me-slow-mo-ai-trend` | 2026-10-25 | 3 | ✅ | [link](https://www.makeviral.ai/templates/pray-for-me-slow-mo-ai-trend) |
| [Missed Train Dance: Miss the Train, Then Dance It Off, From One Photo](makeviral/missed-train-dance-ai-trend/PROMPTS.md) | `missed-train-dance-ai-trend` | 2026-10-25 | 1 | ✅ | [link](https://www.makeviral.ai/templates/missed-train-dance-ai-trend) |
| [Love Me Trend: Your Own LOVE Letters Edit, From One Photo](makeviral/love-me-ai-trend/PROMPTS.md) | `love-me-ai-trend` | 2026-10-25 | 2 | ✅ | [link](https://www.makeviral.ai/templates/love-me-ai-trend) |
| [Gender Swap Filter: Meet Your Opposite Gender Self](makeviral/gender-swap-ai-filter/PROMPTS.md) | `gender-swap-ai-filter` | 2026-10-25 | 2 | ✅ | [link](https://www.makeviral.ai/templates/gender-swap-ai-filter) |
| [Ballon d'Or AI Prank: Your Name Is Called, You Lift the Golden Ball](makeviral/ballon-dor-ai-prank/PROMPTS.md) | `ballon-dor-ai-prank` | 2026-10-25 | 2 | ✅ | [link](https://www.makeviral.ai/templates/ballon-dor-ai-prank) |
| [Wyw My Sweetie Dance AI: Do the Come Back and Back Trend](makeviral/wyw-my-sweetie-ai-dance/PROMPTS.md) | `wyw-my-sweetie-ai-dance` | 2026-10-24 | 2 | ✅ | [link](https://www.makeviral.ai/templates/wyw-my-sweetie-ai-dance) |
| [Toosie Slide AI: Do the Toosie Slide Dance by the Grand Piano](makeviral/toosie-slide-ai-trend/PROMPTS.md) | `toosie-slide-ai-trend` | 2026-10-24 | 2 | ✅ | [link](https://www.makeviral.ai/templates/toosie-slide-ai-trend) |
| [Rasputin Dance AI: Do the Viral Routine, or the Big Lift, From Your Photo](makeviral/patrick-swayze-dance-ai-trend/PROMPTS.md) | `patrick-swayze-dance-ai-trend` | 2026-10-24 | 2 | ✅ | [link](https://www.makeviral.ai/templates/patrick-swayze-dance-ai-trend) |
| [Middle Finger Dunk AI Trend: Fly Over Your Friend and Dunk](makeviral/middle-finger-dunk-ai-trend/PROMPTS.md) | `middle-finger-dunk-ai-trend` | 2026-10-24 | 2 | ✅ | [link](https://www.makeviral.ai/templates/middle-finger-dunk-ai-trend) |
| [Kung Fu Cat AI: Your Cat Chops the Tissue Like the Viral Reel](makeviral/kung-fu-cat-ai-trend/PROMPTS.md) | `kung-fu-cat-ai-trend` | 2026-10-24 | 3 | ✅ | [link](https://www.makeviral.ai/templates/kung-fu-cat-ai-trend) |
| [Couple Back Tattoo Trend: Your Face as a Tattoo on His Back](makeviral/couple-back-tattoo-ai-trend/PROMPTS.md) | `couple-back-tattoo-ai-trend` | 2026-10-24 | 3 | ✅ | [link](https://www.makeviral.ai/templates/couple-back-tattoo-ai-trend) |
| [Button Eye Doll AI: The Coraline Filter Trend From One Photo](makeviral/coraline-ai-trend/PROMPTS.md) | `coraline-ai-trend` | 2026-10-24 | 2 | ✅ | [link](https://www.makeviral.ai/templates/coraline-ai-trend) |
| [Bottle Kick Challenge AI: Karate-Kick the Bottles From One Photo](makeviral/bottle-kick-challenge-ai/PROMPTS.md) | `bottle-kick-challenge-ai` | 2026-10-24 | 2 | ✅ | [link](https://www.makeviral.ai/templates/bottle-kick-challenge-ai) |
| [Angel or Devil Filter: Let the Meter Over Your Head Decide](makeviral/angel-or-devil-ai-filter/PROMPTS.md) | `angel-or-devil-ai-filter` | 2026-10-24 | 4 | ✅ | [link](https://www.makeviral.ai/templates/angel-or-devil-ai-filter) |
| [AI Chicken Dance: You as the Viral Dancing Hen](makeviral/ai-chicken-dance-trend/PROMPTS.md) | `ai-chicken-dance-trend` | 2026-10-24 | 3 | ✅ | [link](https://www.makeviral.ai/templates/ai-chicken-dance-trend) |
| [AI Caricature: Turn Your Photo Into a Funny 3D Caricature That Comes Alive](makeviral/ai-caricature-trend/PROMPTS.md) | `ai-caricature-trend` | 2026-10-24 | 7 | ✅ | [link](https://www.makeviral.ai/templates/ai-caricature-trend) |
| [Oh He Tweakin: The You Tweaking AI Trend With Your Faces](makeviral/you-tweaking-ai-trend/PROMPTS.md) | `you-tweaking-ai-trend` | 2026-10-23 | 2 | ✅ | [link](https://www.makeviral.ai/templates/you-tweaking-ai-trend) |
| [Uptown Funk AI: Lead the Funk Crew Down the Street](makeviral/uptown-funk-ai-trend/PROMPTS.md) | `uptown-funk-ai-trend` | 2026-10-23 | 3 | ✅ | [link](https://www.makeviral.ai/templates/uptown-funk-ai-trend) |
| [Symmetry Filter AI: Your Face Mirrored From the Left and the Right](makeviral/symmetry-filter-ai/PROMPTS.md) | `symmetry-filter-ai` | 2026-10-23 | 2 | ✅ | [link](https://www.makeviral.ai/templates/symmetry-filter-ai) |
| [Pull Out of the TV AI Trend: Someone Steps Out of Your TV and Hugs You](makeviral/pull-out-of-tv-ai-trend/PROMPTS.md) | `pull-out-of-tv-ai-trend` | 2026-10-23 | 2 | ✅ | [link](https://www.makeviral.ai/templates/pull-out-of-tv-ai-trend) |
| [Party Viral Dance AI: Be the Smooth Dancer at the Viral Party](makeviral/party-viral-dance-ai-trend/PROMPTS.md) | `party-viral-dance-ai-trend` | 2026-10-23 | 1 | ✅ | [link](https://www.makeviral.ai/templates/party-viral-dance-ai-trend) |
| [My Girl Couple Trend: A Giant Hand Pinches You Two, Then the Reveal](makeviral/my-girl-couple-pinch-ai-trend/PROMPTS.md) | `my-girl-couple-pinch-ai-trend` | 2026-10-23 | 2 | ✅ | [link](https://www.makeviral.ai/templates/my-girl-couple-pinch-ai-trend) |
| [Mom Dad Sister Brother Trend: Flick a Heart to Each Name](makeviral/mom-dad-sister-brother-ai-trend/PROMPTS.md) | `mom-dad-sister-brother-ai-trend` | 2026-10-23 | 1 | ✅ | [link](https://www.makeviral.ai/templates/mom-dad-sister-brother-ai-trend) |
| [Marigold Bridge AI: Their First Walk on the Puente de Cempasúchil](makeviral/marigold-bridge-ai-trend/PROMPTS.md) | `marigold-bridge-ai-trend` | 2026-10-23 | 2 | ✅ | [link](https://www.makeviral.ai/templates/marigold-bridge-ai-trend) |
| [90s Christmas AI: The Don't You Dare Snowball Romance](makeviral/dont-you-dare-christmas-ai-trend/PROMPTS.md) | `dont-you-dare-christmas-ai-trend` | 2026-10-23 | 2 | ✅ | [link](https://www.makeviral.ai/templates/dont-you-dare-christmas-ai-trend) |
| [Can Can Dance AI: The Comic High-Kick Trend, Solo, Trio or Pet](makeviral/can-can-dance-ai-trend/PROMPTS.md) | `can-can-dance-ai-trend` | 2026-10-23 | 3 | ✅ | [link](https://www.makeviral.ai/templates/can-can-dance-ai-trend) |
| [ATEEZ BAD Challenge AI: Do the BAD Dance From One Photo](makeviral/ateez-bad-dance-challenge-ai/PROMPTS.md) | `ateez-bad-dance-challenge-ai` | 2026-10-23 | 2 | ✅ | [link](https://www.makeviral.ai/templates/ateez-bad-dance-challenge-ai) |
| [Window Peeper Filter: Get Caught Eating a Burger at the Window](makeviral/window-peeper-ai-filter/PROMPTS.md) | `window-peeper-ai-filter` | 2026-10-22 | 2 | ✅ | [link](https://www.makeviral.ai/templates/window-peeper-ai-filter) |
| [Venom Makeup AI: Black Goo Takes Over Half Your Face](makeviral/venom-makeup-ai-trend/PROMPTS.md) | `venom-makeup-ai-trend` | 2026-10-22 | 2 | ✅ | [link](https://www.makeviral.ai/templates/venom-makeup-ai-trend) |
| [Training Season Dance AI: Your Face in the Paris Outfit Reel](makeviral/training-season-dance-ai-trend/PROMPTS.md) | `training-season-dance-ai-trend` | 2026-10-22 | 1 | ✅ | [link](https://www.makeviral.ai/templates/training-season-dance-ai-trend) |
| [Stones to Castle AI Trend: They Threw Stones, You Built a Castle](makeviral/stones-to-castle-ai-trend/PROMPTS.md) | `stones-to-castle-ai-trend` | 2026-10-22 | 2 | ✅ | [link](https://www.makeviral.ai/templates/stones-to-castle-ai-trend) |
| [No Scrubs AI Dance: You and Two Friends in a 1999-Style Music Video](makeviral/no-scrubs-ai-trend/PROMPTS.md) | `no-scrubs-ai-trend` | 2026-10-22 | 6 | ✅ | [link](https://www.makeviral.ai/templates/no-scrubs-ai-trend) |
| [No Guidance Dance: Do the Train Dance or a Duo From Your Photos](makeviral/no-guidance-dance-ai-trend/PROMPTS.md) | `no-guidance-dance-ai-trend` | 2026-10-22 | 2 | ✅ | [link](https://www.makeviral.ai/templates/no-guidance-dance-ai-trend) |
| [Laughing Fairy Meme AI: Turn You and Your Bestie Into Gossiping Fairies](makeviral/laughing-fairy-ai-trend/PROMPTS.md) | `laughing-fairy-ai-trend` | 2026-10-22 | 5 | ✅ | [link](https://www.makeviral.ai/templates/laughing-fairy-ai-trend) |
| [Hot Tea Prank AI: Put Yourself or Your Dog in the Cafe Prank](makeviral/hot-tea-prank-ai/PROMPTS.md) | `hot-tea-prank-ai` | 2026-10-22 | 7 | ✅ | [link](https://www.makeviral.ai/templates/hot-tea-prank-ai) |
| [Gangnam Style Dance AI: Put Your Face in the Viral Trio Reel](makeviral/gangnam-style-ai-dance/PROMPTS.md) | `gangnam-style-ai-dance` | 2026-10-22 | 7 | ✅ | [link](https://www.makeviral.ai/templates/gangnam-style-ai-dance) |
| [Firestarter Dance AI: The KDA Chorus, in Your Own Place](makeviral/firestarter-dance-ai-trend/PROMPTS.md) | `firestarter-dance-ai-trend` | 2026-10-22 | 1 | ✅ | [link](https://www.makeviral.ai/templates/firestarter-dance-ai-trend) |
| [Diamond Miner Meme AI: Quit One Swing Before the Diamonds](makeviral/diamond-miner-meme-ai/PROMPTS.md) | `diamond-miner-meme-ai` | 2026-10-22 | 1 | ✅ | [link](https://www.makeviral.ai/templates/diamond-miner-meme-ai) |
| [Check One Check Two Filter: Rap the JME Grime Verse in the Night Crowd](makeviral/check-one-check-two-ai-filter/PROMPTS.md) | `check-one-check-two-ai-filter` | 2026-10-22 | 2 | ✅ | [link](https://www.makeviral.ai/templates/check-one-check-two-ai-filter) |
| [Bulin 47 Dance AI: Do the Dame Hombro Dance From One Photo](makeviral/bulin-47-dance-ai-trend/PROMPTS.md) | `bulin-47-dance-ai-trend` | 2026-10-22 | 3 | ✅ | [link](https://www.makeviral.ai/templates/bulin-47-dance-ai-trend) |
| [Biker Birthday Cake Trend: Ride In, Blow the Candles, Freeze in Black and White](makeviral/biker-birthday-cake-ai-trend/PROMPTS.md) | `biker-birthday-cake-ai-trend` | 2026-10-22 | 1 | ✅ | [link](https://www.makeviral.ai/templates/biker-birthday-cake-ai-trend) |
| [Wedding Money Rain AI: You Dance While the Notes Rain Down](makeviral/ai-money-rain-party/PROMPTS.md) | `ai-money-rain-party` | 2026-10-22 | 3 | ✅ | [link](https://www.makeviral.ai/templates/ai-money-rain-party) |
| [AI Makeup Filter: Watch Your Full Glam Happen on Video](makeviral/ai-makeup-filter/PROMPTS.md) | `ai-makeup-filter` | 2026-10-22 | 2 | ✅ | [link](https://www.makeviral.ai/templates/ai-makeup-filter) |
| [AI Explosion Walk Trend: Walking Away From Explosion, Starring You](makeviral/ai-explosion-walk-trend/PROMPTS.md) | `ai-explosion-walk-trend` | 2026-10-22 | 2 | ✅ | [link](https://www.makeviral.ai/templates/ai-explosion-walk-trend) |
| [AI Doodle Dance Partner: Your Sketch Twin Dances With You](makeviral/ai-doodle-dance-partner/PROMPTS.md) | `ai-doodle-dance-partner` | 2026-10-22 | 2 | ✅ | [link](https://www.makeviral.ai/templates/ai-doodle-dance-partner) |
| [AI Danger Video: Your Normal Moment, With Danger Right Behind You](makeviral/ai-danger-scene-trend/PROMPTS.md) | `ai-danger-scene-trend` | 2026-10-22 | 10 | ✅ | [link](https://www.makeviral.ai/templates/ai-danger-scene-trend) |
| [Beer Jacket AI: You Came Prepared for the Away End](makeviral/ai-beer-jacket-trend/PROMPTS.md) | `ai-beer-jacket-trend` | 2026-10-22 | 1 | ✅ | [link](https://www.makeviral.ai/templates/ai-beer-jacket-trend) |
| [White Chicks Car Scene AI: Sing A Thousand Miles With a Friend](makeviral/white-chicks-ai-trend/PROMPTS.md) | `white-chicks-ai-trend` | 2026-10-21 | 2 | ✅ | [link](https://www.makeviral.ai/templates/white-chicks-ai-trend) |
| [Stop Sign? What Stop Sign? AI: Put Yourself or Your Pet in the Bodycam Meme](makeviral/what-stop-sign-ai-trend/PROMPTS.md) | `what-stop-sign-ai-trend` | 2026-10-21 | 2 | ✅ | [link](https://www.makeviral.ai/templates/what-stop-sign-ai-trend) |
| [Toy Car to Real Car AI Trend: Your Car Drives Off the Train Window](makeviral/toy-car-to-real-car-ai-trend/PROMPTS.md) | `toy-car-to-real-car-ai-trend` | 2026-10-21 | 1 | ✅ | [link](https://www.makeviral.ai/templates/toy-car-to-real-car-ai-trend) |
| [Times Square Billboard AI Video: Your Face on the Giant Screen](makeviral/times-square-billboard-ai-trend/PROMPTS.md) | `times-square-billboard-ai-trend` | 2026-10-21 | 3 | ✅ | [link](https://www.makeviral.ai/templates/times-square-billboard-ai-trend) |
| [Thank You Baby Meme: Turn One Baby Photo Into the Thank You Babeh Dance](makeviral/thank-you-baby-ai-trend/PROMPTS.md) | `thank-you-baby-ai-trend` | 2026-10-21 | 2 | ✅ | [link](https://www.makeviral.ai/templates/thank-you-baby-ai-trend) |
| [Nightwing Trend AI: Lift the Blue Mask, Then Dance in Costume](makeviral/nightwing-costume-ai-trend/PROMPTS.md) | `nightwing-costume-ai-trend` | 2026-10-21 | 5 | ✅ | [link](https://www.makeviral.ai/templates/nightwing-costume-ai-trend) |
| [Malfoid AI Trend: Turn Yourself Into Female Draco Malfoy](makeviral/malfoid-ai-trend/PROMPTS.md) | `malfoid-ai-trend` | 2026-10-21 | 2 | ✅ | [link](https://www.makeviral.ai/templates/malfoid-ai-trend) |
| [Knocked Out Shadow Boxing: Get Knocked Out by Your Own Shadow](makeviral/knocked-out-shadow-boxing-ai-trend/PROMPTS.md) | `knocked-out-shadow-boxing-ai-trend` | 2026-10-21 | 1 | ✅ | [link](https://www.makeviral.ai/templates/knocked-out-shadow-boxing-ai-trend) |
| [I Put My Heart in This: Take the Mic in the Viral Meme](makeviral/i-put-my-heart-in-this-ai-trend/PROMPTS.md) | `i-put-my-heart-in-this-ai-trend` | 2026-10-21 | 1 | ✅ | [link](https://www.makeviral.ai/templates/i-put-my-heart-in-this-ai-trend) |
| [Hole in Shirt Effect: A Mini You Waves From Inside Your Shirt](makeviral/hole-in-shirt-ai-effect/PROMPTS.md) | `hole-in-shirt-ai-effect` | 2026-10-21 | 3 | ✅ | [link](https://www.makeviral.ai/templates/hole-in-shirt-ai-effect) |
| [Enchantress Filter AI: From Your Photo to a Dark Moon Witch](makeviral/enchantress-filter-ai/PROMPTS.md) | `enchantress-filter-ai` | 2026-10-21 | 3 | ✅ | [link](https://www.makeviral.ai/templates/enchantress-filter-ai) |
| [Corpse Bride AI Trend: Turn Into a Ghost Bride From One Photo](makeviral/corpse-bride-ai-trend/PROMPTS.md) | `corpse-bride-ai-trend` | 2026-10-21 | 2 | ✅ | [link](https://www.makeviral.ai/templates/corpse-bride-ai-trend) |
| [ATM Glitch AI Trend: The Money Explosion on CCTV, Starring You](makeviral/atm-glitch-ai-trend/PROMPTS.md) | `atm-glitch-ai-trend` | 2026-10-21 | 4 | ✅ | [link](https://www.makeviral.ai/templates/atm-glitch-ai-trend) |
| [Ain't No Mountain High Enough Trend: Sing on the Subway With AI](makeviral/aint-no-mountain-subway-ai-trend/PROMPTS.md) | `aint-no-mountain-subway-ai-trend` | 2026-10-21 | 3 | ✅ | [link](https://www.makeviral.ai/templates/aint-no-mountain-subway-ai-trend) |
| [AI Cupid Trend: Cupid Dives at You, Your Handbag Says Not Today](makeviral/ai-cupid-trend/PROMPTS.md) | `ai-cupid-trend` | 2026-10-21 | 2 | ✅ | [link](https://www.makeviral.ai/templates/ai-cupid-trend) |
| [Victoria Secret AI Runway Video: Your Angel Walk in Giant Wings](makeviral/victoria-secret-runway-ai-trend/PROMPTS.md) | `victoria-secret-runway-ai-trend` | 2026-10-20 | 6 | ✅ | [link](https://www.makeviral.ai/templates/victoria-secret-runway-ai-trend) |
| [Nunca Ando Sola AI: You and the Holy Shadows](makeviral/nunca-ando-sola-ai-trend/PROMPTS.md) | `nunca-ando-sola-ai-trend` | 2026-10-20 | 2 | ✅ | [link](https://www.makeviral.ai/templates/nunca-ando-sola-ai-trend) |
| [Money Flex AI Trend: You or Your Pet Flex a Pile of Cash](makeviral/money-flex-ai-trend/PROMPTS.md) | `money-flex-ai-trend` | 2026-10-20 | 2 | ✅ | [link](https://www.makeviral.ai/templates/money-flex-ai-trend) |
| [Hand Pinch Filter AI: Close Your Eyes and a Hand Pinches Your Cheek](makeviral/hand-pinch-filter-ai/PROMPTS.md) | `hand-pinch-filter-ai` | 2026-10-20 | 3 | ✅ | [link](https://www.makeviral.ai/templates/hand-pinch-filter-ai) |
| [Facebook Marketplace Husband Meme: How Ima Look in a Couple Years](makeviral/facebook-marketplace-husband-ai-trend/PROMPTS.md) | `facebook-marketplace-husband-ai-trend` | 2026-10-20 | 2 | ✅ | [link](https://www.makeviral.ai/templates/facebook-marketplace-husband-ai-trend) |
| [Champagne Car Window Trend: Pop the Bottle Out of a Moving SUV](makeviral/champagne-car-window-ai-trend/PROMPTS.md) | `champagne-car-window-ai-trend` | 2026-10-20 | 2 | ✅ | [link](https://www.makeviral.ai/templates/champagne-car-window-ai-trend) |
| [C-Walk AI: Do the C-Walk From One Photo](makeviral/c-walk-ai-dance/PROMPTS.md) | `c-walk-ai-dance` | 2026-10-20 | 2 | ✅ | [link](https://www.makeviral.ai/templates/c-walk-ai-dance) |
| [AI Running on Banana Trees: Leap Across Giant Banana Leaves](makeviral/banana-tree-run-ai-trend/PROMPTS.md) | `banana-tree-run-ai-trend` | 2026-10-20 | 3 | ✅ | [link](https://www.makeviral.ai/templates/banana-tree-run-ai-trend) |
| [Anime Face Trend: Your Own Anime Twin in the Star Eye Photo](makeviral/anime-eye-ai-trend/PROMPTS.md) | `anime-eye-ai-trend` | 2026-10-20 | 3 | ✅ | [link](https://www.makeviral.ai/templates/anime-eye-ai-trend) |
| [Ali G Driving Scene AI: Grip the Blue Wheel and Head-Bang to the Drop](makeviral/ali-g-driving-scene-ai/PROMPTS.md) | `ali-g-driving-scene-ai` | 2026-10-20 | 5 | ✅ | [link](https://www.makeviral.ai/templates/ali-g-driving-scene-ai) |
| [AI Fruit Story: Make a Talking 3D Fruit Soap Opera](makeviral/ai-fruit-story/PROMPTS.md) | `ai-fruit-story` | 2026-10-20 | 2 | ✅ | [link](https://www.makeviral.ai/templates/ai-fruit-story) |
| [AI Cartoon Couple Video: You Two as a 3D Comedy Skit](makeviral/ai-cartoon-couple-video/PROMPTS.md) | `ai-cartoon-couple-video` | 2026-10-20 | 3 | ✅ | [link](https://www.makeviral.ai/templates/ai-cartoon-couple-video) |
| [ABCDEFG I Need Money AI Trend: Your Pet (or You) Sings the Money Line](makeviral/abcdefg-i-need-money-ai-trend/PROMPTS.md) | `abcdefg-i-need-money-ai-trend` | 2026-10-20 | 2 | ✅ | [link](https://www.makeviral.ai/templates/abcdefg-i-need-money-ai-trend) |
| [You Talking Bout Me AI Trend: Star in the "I Be Thinking About My Bills" Meme](makeviral/you-talking-bout-me-ai-trend/PROMPTS.md) | `you-talking-bout-me-ai-trend` | 2026-10-19 | 3 | ✅ | [link](https://www.makeviral.ai/templates/you-talking-bout-me-ai-trend) |
| [I'm Gonna TOESA AI: Your 퇴사할게여 Stage Debut or Office Exit](makeviral/toesa-quit-job-ai-trend/PROMPTS.md) | `toesa-quit-job-ai-trend` | 2026-10-19 | 5 | ✅ | [link](https://www.makeviral.ai/templates/toesa-quit-job-ai-trend) |
| [多摩川で恋してみたい AI Dance: Do the Riverbank Hand Hearts](makeviral/tamagawa-koi-ai-dance/PROMPTS.md) | `tamagawa-koi-ai-dance` | 2026-10-19 | 4 | ✅ | [link](https://www.makeviral.ai/templates/tamagawa-koi-ai-dance) |
| [Ryuk AI: Put the Grinning Death God in Your Photo](makeviral/ryuk-ai-trend/PROMPTS.md) | `ryuk-ai-trend` | 2026-10-19 | 3 | ✅ | [link](https://www.makeviral.ai/templates/ryuk-ai-trend) |
| [Plug Walk Filter: Take the Dollar, Then Do the Plug Walk](makeviral/plug-walk-ai-filter/PROMPTS.md) | `plug-walk-ai-filter` | 2026-10-19 | 3 | ✅ | [link](https://www.makeviral.ai/templates/plug-walk-ai-filter) |
| [Perdon Trend: The Perfect AI Photo of You, Then "Perdón"](makeviral/perdon-ai-photo-trend/PROMPTS.md) | `perdon-ai-photo-trend` | 2026-10-19 | 6 | ✅ | [link](https://www.makeviral.ai/templates/perdon-ai-photo-trend) |
| [On The Radar AI: Rap Side by Side in the Green Booth](makeviral/on-the-radar-ai-trend/PROMPTS.md) | `on-the-radar-ai-trend` | 2026-10-19 | 2 | ✅ | [link](https://www.makeviral.ai/templates/on-the-radar-ai-trend) |
| [Love Options Dance: Do the 연애의 조건 Hand Gestures With AI](makeviral/love-options-ai-dance/PROMPTS.md) | `love-options-ai-dance` | 2026-10-19 | 3 | ✅ | [link](https://www.makeviral.ai/templates/love-options-ai-dance) |
| [IVE Looks Can Kill Dance: Be the Action Hero From Your Photo](makeviral/ive-looks-can-kill-ai-dance/PROMPTS.md) | `ive-looks-can-kill-ai-dance` | 2026-10-19 | 5 | ✅ | [link](https://www.makeviral.ai/templates/ive-looks-can-kill-ai-dance) |
| [ILLIT You're Under Arrest Dance: Do the 체포하겠어 Challenge From a Photo](makeviral/illit-youre-under-arrest-ai-dance/PROMPTS.md) | `illit-youre-under-arrest-ai-dance` | 2026-10-19 | 5 | ✅ | [link](https://www.makeviral.ai/templates/illit-youre-under-arrest-ai-dance) |
| [Fridge POV AI Trend: Put You and a Friend in the Tiramisu Fridge Meme](makeviral/fridge-pov-ai-trend/PROMPTS.md) | `fridge-pov-ai-trend` | 2026-10-19 | 3 | ✅ | [link](https://www.makeviral.ai/templates/fridge-pov-ai-trend) |
| [Charme Dance AI: Dance in a Rio Street Party From One Photo](makeviral/charme-dance-ai-trend/PROMPTS.md) | `charme-dance-ai-trend` | 2026-10-19 | 6 | ✅ | [link](https://www.makeviral.ai/templates/charme-dance-ai-trend) |
| [Cat in the Hat Trend: Make the AI Doorbell Cam Halloween Prank](makeviral/cat-in-the-hat-ai-trend/PROMPTS.md) | `cat-in-the-hat-ai-trend` | 2026-10-19 | 6 | ✅ | [link](https://www.makeviral.ai/templates/cat-in-the-hat-ai-trend) |
| [Bama Bound Meme: Hold the I'M BAMA BOUND Banner With AI](makeviral/bama-bound-ai-trend/PROMPTS.md) | `bama-bound-ai-trend` | 2026-10-19 | 5 | ✅ | [link](https://www.makeviral.ai/templates/bama-bound-ai-trend) |
| [Twilight Baseball Scene AI: Play the Vampire Baseball Game in the Storm](makeviral/twilight-baseball-scene-ai/PROMPTS.md) | `twilight-baseball-scene-ai` | 2026-10-18 | 3 | ✅ | [link](https://www.makeviral.ai/templates/twilight-baseball-scene-ai) |
| [Elevator Outfit Change AI: The Doors Close, a New Outfit Steps Out](makeviral/elevator-outfit-change-ai-trend/PROMPTS.md) | `elevator-outfit-change-ai-trend` | 2026-10-18 | 3 | ✅ | [link](https://www.makeviral.ai/templates/elevator-outfit-change-ai-trend) |
| [Devil Wears Prada Trend AI: From Your Room to a Night Street in Leather](makeviral/devil-wears-prada-ai-trend/PROMPTS.md) | `devil-wears-prada-ai-trend` | 2026-10-18 | 2 | ✅ | [link](https://www.makeviral.ai/templates/devil-wears-prada-ai-trend) |
| [Coldplay Kiss Cam Meme: You and a Friend on the Big Screen](makeviral/coldplay-affair-ai-trend/PROMPTS.md) | `coldplay-affair-ai-trend` | 2026-10-18 | 2 | ✅ | [link](https://www.makeviral.ai/templates/coldplay-affair-ai-trend) |
| [Bby Wow Guy AI: Put Your Face in the Guy Dancing at a Quince Meme](makeviral/bby-wow-guy-ai-trend/PROMPTS.md) | `bby-wow-guy-ai-trend` | 2026-10-18 | 6 | ✅ | [link](https://www.makeviral.ai/templates/bby-wow-guy-ai-trend) |
| [Abra Kadabra Trend AI: Snap, and Your Friend Appears](makeviral/abra-kadabra-ai-trend/PROMPTS.md) | `abra-kadabra-ai-trend` | 2026-10-18 | 3 | ✅ | [link](https://www.makeviral.ai/templates/abra-kadabra-ai-trend) |
| [You Look Lonely, I Can Fix That: The AI Hologram Video](makeviral/you-look-lonely-ai-trend/PROMPTS.md) | `you-look-lonely-ai-trend` | 2026-10-17 | 3 | ✅ | [link](https://www.makeviral.ai/templates/you-look-lonely-ai-trend) |
| [Susan Dell Dance AI: Do the Lord Farquaad Dance From One Photo](makeviral/susan-dell-dance-ai/PROMPTS.md) | `susan-dell-dance-ai` | 2026-10-17 | 1 | ✅ | [link](https://www.makeviral.ai/templates/susan-dell-dance-ai) |
| [Singing Dog AI Trend: Your Dog Blow-Dries Its Fur and Sings](makeviral/singing-dog-ai-trend/PROMPTS.md) | `singing-dog-ai-trend` | 2026-10-17 | 3 | ✅ | [link](https://www.makeviral.ai/templates/singing-dog-ai-trend) |
| [Shan Shen Bu AI Dance: Do the Flash Step From One Photo](makeviral/shan-shen-bu-ai-dance/PROMPTS.md) | `shan-shen-bu-ai-dance` | 2026-10-17 | 2 | ✅ | [link](https://www.makeviral.ai/templates/shan-shen-bu-ai-dance) |
| [Mi Chico Dance: Do the Trend From Your Photo](makeviral/mi-chico-dance-ai-trend/PROMPTS.md) | `mi-chico-dance-ai-trend` | 2026-10-17 | 5 | ✅ | [link](https://www.makeviral.ai/templates/mi-chico-dance-ai-trend) |
| [La Calabaza Dance: Your Pet Times Three, From One Photo](makeviral/la-calabaza-ai-dance/PROMPTS.md) | `la-calabaza-ai-dance` | 2026-10-17 | 3 | ✅ | [link](https://www.makeviral.ai/templates/la-calabaza-ai-dance) |
| [Sen Sağ Bek, Sen Sol Bek AI: Be the Halı Saha Captain Who Says "Konum Gönderin"](makeviral/hali-saha-konum-gonderin-ai-trend/PROMPTS.md) | `hali-saha-konum-gonderin-ai-trend` | 2026-10-17 | 2 | ✅ | [link](https://www.makeviral.ai/templates/hali-saha-konum-gonderin-ai-trend) |
| [AI Grandma Parkour: Your Grandma (or Grandpa) Does the Stunts](makeviral/grandma-parkour-ai-trend/PROMPTS.md) | `grandma-parkour-ai-trend` | 2026-10-17 | 3 | ✅ | [link](https://www.makeviral.ai/templates/grandma-parkour-ai-trend) |
| [Gemini Rain AI Effect: Put Yourself, or the Two of You, in Cinematic Rain](makeviral/gemini-rain-ai-effect/PROMPTS.md) | `gemini-rain-ai-effect` | 2026-10-17 | 4 | ✅ | [link](https://www.makeviral.ai/templates/gemini-rain-ai-effect) |
| [Flying Tesla Roadster AI Video: Rocket Out of the Traffic Jam](makeviral/flying-roadster-ai-trend/PROMPTS.md) | `flying-roadster-ai-trend` | 2026-10-17 | 8 | ✅ | [link](https://www.makeviral.ai/templates/flying-roadster-ai-trend) |
| [Damon Salvatore AI Trend: Walk Into the Church and Smirk as Damon](makeviral/damon-salvatore-ai-trend/PROMPTS.md) | `damon-salvatore-ai-trend` | 2026-10-17 | 2 | ✅ | [link](https://www.makeviral.ai/templates/damon-salvatore-ai-trend) |
| [Closer Dance AI: You and a Friend in the Original Reel](makeviral/closer-dance-ai-trend/PROMPTS.md) | `closer-dance-ai-trend` | 2026-10-17 | 1 | ✅ | [link](https://www.makeviral.ai/templates/closer-dance-ai-trend) |
| [Closed on Sunday AI Trend: Stand Still While the Choir Sings](makeviral/closed-on-sunday-ai-trend/PROMPTS.md) | `closed-on-sunday-ai-trend` | 2026-10-17 | 2 | ✅ | [link](https://www.makeviral.ai/templates/closed-on-sunday-ai-trend) |
| [Boombox Rap AI: Rap Down the Street While Your Friend Carries the Boombox](makeviral/boombox-rap-ai-trend/PROMPTS.md) | `boombox-rap-ai-trend` | 2026-10-17 | 3 | ✅ | [link](https://www.makeviral.ai/templates/boombox-rap-ai-trend) |
| [High Altitude Trampoline AI Video: Leap, Bounce, Fly Back Up](makeviral/ai-high-altitude-trampoline/PROMPTS.md) | `ai-high-altitude-trampoline` | 2026-10-17 | 3 | ✅ | [link](https://www.makeviral.ai/templates/ai-high-altitude-trampoline) |
| [Hair Dye Filter: AI Dyes Your Hair Burgundy From One Photo](makeviral/ai-hair-dye-filter/PROMPTS.md) | `ai-hair-dye-filter` | 2026-10-17 | 7 | ✅ | [link](https://www.makeviral.ai/templates/ai-hair-dye-filter) |
| [Electric Shock Meme AI: You, Your Dog, Two Wires and Sooty Hair](makeviral/ai-electric-shock-pet-prank/PROMPTS.md) | `ai-electric-shock-pet-prank` | 2026-10-17 | 2 | ✅ | [link](https://www.makeviral.ai/templates/ai-electric-shock-pet-prank) |
| [Crochet Filter: AI Turns Your Photo Into a Crochet Doll of You](makeviral/ai-crochet-doll-filter/PROMPTS.md) | `ai-crochet-doll-filter` | 2026-10-17 | 2 | ✅ | [link](https://www.makeviral.ai/templates/ai-crochet-doll-filter) |
| [Celebrity Signature Filter: Sign Autographs for Your Fans with AI](makeviral/ai-celebrity-autograph-signing/PROMPTS.md) | `ai-celebrity-autograph-signing` | 2026-10-17 | 2 | ✅ | [link](https://www.makeviral.ai/templates/ai-celebrity-autograph-signing) |
| [A2O LITE NEON Dance: Do the Duo Intro From Your Photos](makeviral/a2o-lite-neon-ai-dance/PROMPTS.md) | `a2o-lite-neon-ai-dance` | 2026-10-17 | 3 | ✅ | [link](https://www.makeviral.ai/templates/a2o-lite-neon-ai-dance) |
| [Yamal Rabona AI: Fake the Rabona and Leave the Defender on the Grass](makeviral/yamal-no-rabona-ai-trend/PROMPTS.md) | `yamal-no-rabona-ai-trend` | 2026-10-16 | 3 | ✅ | [link](https://www.makeviral.ai/templates/yamal-no-rabona-ai-trend) |
| [Topo Gigio Trend: Do the Enzo Fernandez Celebration With AI](makeviral/topo-gigio-celebration-ai-trend/PROMPTS.md) | `topo-gigio-celebration-ai-trend` | 2026-10-16 | 2 | ✅ | [link](https://www.makeviral.ai/templates/topo-gigio-celebration-ai-trend) |
| [The Jawn Dance: Wait for the Drop From One Photo](makeviral/the-jawn-ai-dance/PROMPTS.md) | `the-jawn-ai-dance` | 2026-10-16 | 2 | ✅ | [link](https://www.makeviral.ai/templates/the-jawn-ai-dance) |
| [La Tormenta de Arena AI Trend: Te He Perdido Entre la Gente](makeviral/te-he-perdido-entre-la-gente-ai-trend/PROMPTS.md) | `te-he-perdido-entre-la-gente-ai-trend` | 2026-10-16 | 2 | ✅ | [link](https://www.makeviral.ai/templates/te-he-perdido-entre-la-gente-ai-trend) |
| [Subway Outfit Change AI: Every Train Brings a New Outfit](makeviral/subway-outfit-change-ai-trend/PROMPTS.md) | `subway-outfit-change-ai-trend` | 2026-10-16 | 1 | ✅ | [link](https://www.makeviral.ai/templates/subway-outfit-change-ai-trend) |
| [Slap Everyone Meme: Slap the Whole Crowd in an AI Video](makeviral/slap-everyone-ai-trend/PROMPTS.md) | `slap-everyone-ai-trend` | 2026-10-16 | 1 | ✅ | [link](https://www.makeviral.ai/templates/slap-everyone-ai-trend) |
| [SaWaDiKa Dance: Do LISA's Trend From One Photo](makeviral/sawadika-dance-ai-trend/PROMPTS.md) | `sawadika-dance-ai-trend` | 2026-10-16 | 2 | ✅ | [link](https://www.makeviral.ai/templates/sawadika-dance-ai-trend) |
| [Backwards Hurdle AI: Do the Famous Reverse Hurdle From One Photo](makeviral/reverse-hurdle-ai-trend/PROMPTS.md) | `reverse-hurdle-ai-trend` | 2026-10-16 | 1 | ✅ | [link](https://www.makeviral.ai/templates/reverse-hurdle-ai-trend) |
| [No Renunciaré AI Trend: Sing the Bolero With a Giant Mustache](makeviral/no-renunciare-ai-trend/PROMPTS.md) | `no-renunciare-ai-trend` | 2026-10-16 | 2 | ✅ | [link](https://www.makeviral.ai/templates/no-renunciare-ai-trend) |
| [Glitch Makeup AI Transition: From Paint Swipe to Cyber Look](makeviral/glitch-makeup-ai-transition/PROMPTS.md) | `glitch-makeup-ai-transition` | 2026-10-16 | 1 | ✅ | [link](https://www.makeviral.ai/templates/glitch-makeup-ai-transition) |
| [Escalator Outfit Change AI: A New Look With Every Ride](makeviral/escalator-outfit-change-ai-trend/PROMPTS.md) | `escalator-outfit-change-ai-trend` | 2026-10-16 | 1 | ✅ | [link](https://www.makeviral.ai/templates/escalator-outfit-change-ai-trend) |
| [AI Couple Thriller: The Cliff Kiss With a Twist](makeviral/couple-thriller-ai-trend/PROMPTS.md) | `couple-thriller-ai-trend` | 2026-10-16 | 1 | ✅ | [link](https://www.makeviral.ai/templates/couple-thriller-ai-trend) |
| [Champagne Birthday Trend: Pop the Bottle, Freeze in Black and White](makeviral/champagne-birthday-ai-trend/PROMPTS.md) | `champagne-birthday-ai-trend` | 2026-10-16 | 5 | ✅ | [link](https://www.makeviral.ai/templates/champagne-birthday-ai-trend) |
| [Blue Screen Glitch AI Trend: You, a Burning Sofa and a System Crash](makeviral/blue-screen-glitch-ai-trend/PROMPTS.md) | `blue-screen-glitch-ai-trend` | 2026-10-16 | 1 | ✅ | [link](https://www.makeviral.ai/templates/blue-screen-glitch-ai-trend) |
| [Barbie and Raquelle AI Trend: You as a 3D Doll Cartoon](makeviral/barbie-and-raquelle-ai-trend/PROMPTS.md) | `barbie-and-raquelle-ai-trend` | 2026-10-16 | 2 | ✅ | [link](https://www.makeviral.ai/templates/barbie-and-raquelle-ai-trend) |
| [AI Werewolf Transformation: Watch Yourself Turn Into a Wolf](makeviral/ai-werewolf-transformation/PROMPTS.md) | `ai-werewolf-transformation` | 2026-10-16 | 3 | ✅ | [link](https://www.makeviral.ai/templates/ai-werewolf-transformation) |
| [Venom Car Trend: Black Liquid Builds Your Car](makeviral/venom-car-ai-trend/PROMPTS.md) | `venom-car-ai-trend` | 2026-10-15 | 1 | ✅ | [link](https://www.makeviral.ai/templates/venom-car-ai-trend) |
| [The End AI Trend: Your Dog or Cat Waving Goodbye, Then It Runs Off](makeviral/the-end-ai-trend/PROMPTS.md) | `the-end-ai-trend` | 2026-10-15 | 3 | ✅ | [link](https://www.makeviral.ai/templates/the-end-ai-trend) |
| [Otsukare Summer Dance: Do the Daijoubu Trend From One Photo](makeviral/otsukare-summer-dance-ai-trend/PROMPTS.md) | `otsukare-summer-dance-ai-trend` | 2026-10-15 | 2 | ✅ | [link](https://www.makeviral.ai/templates/otsukare-summer-dance-ai-trend) |
| [Lego Car Wash AI: Tiny Toy Workers Wash Your Ride](makeviral/lego-car-wash-ai-trend/PROMPTS.md) | `lego-car-wash-ai-trend` | 2026-10-15 | 2 | ✅ | [link](https://www.makeviral.ai/templates/lego-car-wash-ai-trend) |
| [I'm With You Trend: Sing Avril Lavigne on the Roller Coaster](makeviral/im-with-you-ai-trend/PROMPTS.md) | `im-with-you-ai-trend` | 2026-10-15 | 1 | ✅ | [link](https://www.makeviral.ai/templates/im-with-you-ai-trend) |
| [Happy Friday I'm Onnat: Drive the Football Toy Car](makeviral/im-onnat-football-ai-trend/PROMPTS.md) | `im-onnat-football-ai-trend` | 2026-10-15 | 2 | ✅ | [link](https://www.makeviral.ai/templates/im-onnat-football-ai-trend) |
| [Fergie Baby Trend: Your AI Swagger Walk Out of the Park Gate](makeviral/fergie-baby-ai-trend/PROMPTS.md) | `fergie-baby-ai-trend` | 2026-10-15 | 1 | ✅ | [link](https://www.makeviral.ai/templates/fergie-baby-ai-trend) |
| [ChatGPT Millionaire Trend: “How I Become a Millionaire?” “Get a Job.”](makeviral/chatgpt-millionaire-ai-trend/PROMPTS.md) | `chatgpt-millionaire-ai-trend` | 2026-10-15 | 2 | ✅ | [link](https://www.makeviral.ai/templates/chatgpt-millionaire-ai-trend) |
| [Chat GTT Lookin' Ahh AI: You or Your Pet in the Card Declined Meme](makeviral/chat-gtt-lookin-ahh-ai/PROMPTS.md) | `chat-gtt-lookin-ahh-ai` | 2026-10-15 | 2 | ✅ | [link](https://www.makeviral.ai/templates/chat-gtt-lookin-ahh-ai) |
| [Caught at the Window: AI Commercial Generator for Your Brand](makeviral/caught-at-the-window-ai-ad/PROMPTS.md) | `caught-at-the-window-ai-ad` | 2026-10-15 | 1 | ✅ | [link](https://www.makeviral.ai/templates/caught-at-the-window-ai-ad) |
| [BbY WOW Dance AI Trend: Garage Dance, Quince Meme or Your Pet](makeviral/bby-wow-dance-ai-trend/PROMPTS.md) | `bby-wow-dance-ai-trend` | 2026-10-15 | 2 | ✅ | [link](https://www.makeviral.ai/templates/bby-wow-dance-ai-trend) |
| [Babydoll Dance AI: Do the Viral Jamie Miller Dance From One Photo](makeviral/babydoll-dance-ai-trend/PROMPTS.md) | `babydoll-dance-ai-trend` | 2026-10-15 | 4 | ✅ | [link](https://www.makeviral.ai/templates/babydoll-dance-ai-trend) |
| [APT AI Video: You and a Friend in the Pink APT. Studio](makeviral/apt-ai-trend/PROMPTS.md) | `apt-ai-trend` | 2026-10-15 | 2 | ✅ | [link](https://www.makeviral.ai/templates/apt-ai-trend) |
| [AI Muscle Generator: You, With a Huge Bodybuilder Body](makeviral/ai-steroids-filter/PROMPTS.md) | `ai-steroids-filter` | 2026-10-15 | 3 | ✅ | [link](https://www.makeviral.ai/templates/ai-steroids-filter) |
| [Split Face Trend: Half Your Face, Half Your Parent's](makeviral/ai-family-resemblance-photo/PROMPTS.md) | `ai-family-resemblance-photo` | 2026-10-15 | 1 | ✅ | [link](https://www.makeviral.ai/templates/ai-family-resemblance-photo) |
| [AI Dunk Trend: Dunk in a Pro Game From One Photo](makeviral/ai-dunk-trend/PROMPTS.md) | `ai-dunk-trend` | 2026-10-15 | 8 | ✅ | [link](https://www.makeviral.ai/templates/ai-dunk-trend) |
| [Car Crash Prank: The AI Airbag Filter From One Photo](makeviral/ai-car-crash-prank-filter/PROMPTS.md) | `ai-car-crash-prank-filter` | 2026-10-15 | 2 | ✅ | [link](https://www.makeviral.ai/templates/ai-car-crash-prank-filter) |
| [Wipe Me Down AI Dance: Do the Viral Dance From One Photo](makeviral/wipe-me-down-ai-dance/PROMPTS.md) | `wipe-me-down-ai-dance` | 2026-10-14 | 1 | ✅ | [link](https://www.makeviral.ai/templates/wipe-me-down-ai-dance) |
| [Walk It Like I Talk It AI: Your Squad in the Carpool Rap](makeviral/walk-it-like-i-talk-it-ai-trend/PROMPTS.md) | `walk-it-like-i-talk-it-ai-trend` | 2026-10-14 | 3 | ✅ | [link](https://www.makeviral.ai/templates/walk-it-like-i-talk-it-ai-trend) |
| [Toc Toc Dance AI: Do the Viral Jean Phil Dance From One Photo](makeviral/toc-toc-dance-ai-trend/PROMPTS.md) | `toc-toc-dance-ai-trend` | 2026-10-14 | 3 | ✅ | [link](https://www.makeviral.ai/templates/toc-toc-dance-ai-trend) |
| [Tim Burton Girls: Sit with the Gothic Dolls in One AI Photo](makeviral/tim-burton-girls-ai-trend/PROMPTS.md) | `tim-burton-girls-ai-trend` | 2026-10-14 | 2 | ✅ | [link](https://www.makeviral.ai/templates/tim-burton-girls-ai-trend) |
| [Spooky Scary Skeletons AI Dance: You as the Vampire Under the Orange Moon](makeviral/spooky-scary-skeletons-ai-dance/PROMPTS.md) | `spooky-scary-skeletons-ai-dance` | 2026-10-14 | 2 | ✅ | [link](https://www.makeviral.ai/templates/spooky-scary-skeletons-ai-dance) |
| [South Park Filter: You as a Paper Cut-Out Cartoon](makeviral/south-park-ai-filter/PROMPTS.md) | `south-park-ai-filter` | 2026-10-14 | 3 | ✅ | [link](https://www.makeviral.ai/templates/south-park-ai-filter) |
| [Sniffer Dog Meme AI: Put Yourself in the Viral “Bro Is So Cooked” Clip](makeviral/sniffer-dog-ai-trend/PROMPTS.md) | `sniffer-dog-ai-trend` | 2026-10-14 | 2 | ✅ | [link](https://www.makeviral.ai/templates/sniffer-dog-ai-trend) |
| [Smash and Grab AI Video: Spot It, Smash the Window, Run](makeviral/smash-and-grab-ai-trend/PROMPTS.md) | `smash-and-grab-ai-trend` | 2026-10-14 | 2 | ✅ | [link](https://www.makeviral.ai/templates/smash-and-grab-ai-trend) |
| [Polar Bear 2026 AI: Sing Remember November From One Photo](makeviral/polar-bear-ai-trend/PROMPTS.md) | `polar-bear-ai-trend` | 2026-10-14 | 3 | ✅ | [link](https://www.makeviral.ai/templates/polar-bear-ai-trend) |
| [Opa Opa Opa Trend AI: Bounce Your Hair to the Viral Sound](makeviral/opa-opa-bouncy-hair-ai/PROMPTS.md) | `opa-opa-bouncy-hair-ai` | 2026-10-14 | 3 | ✅ | [link](https://www.makeviral.ai/templates/opa-opa-bouncy-hair-ai) |
| [Mind Enterprises Balcony AI Video: You and a Friend as the Balcony DJ Duo](makeviral/mind-enterprises-balcony-ai-trend/PROMPTS.md) | `mind-enterprises-balcony-ai-trend` | 2026-10-14 | 1 | ✅ | [link](https://www.makeviral.ai/templates/mind-enterprises-balcony-ai-trend) |
| [I Wanna Love You Cat Trend: Your Pet Sings the Viral AI Selfie](makeviral/i-wanna-love-you-ai-pet/PROMPTS.md) | `i-wanna-love-you-ai-pet` | 2026-10-14 | 2 | ✅ | [link](https://www.makeviral.ai/templates/i-wanna-love-you-ai-pet) |
| [Hit the Road Dude: Be the Private Property Meme Driver](makeviral/hit-the-road-dude-ai-trend/PROMPTS.md) | `hit-the-road-dude-ai-trend` | 2026-10-14 | 2 | ✅ | [link](https://www.makeviral.ai/templates/hit-the-road-dude-ai-trend) |
| [Headbop Trend AI: Your Family's Heads Bop in a Row](makeviral/headbop-ai-trend/PROMPTS.md) | `headbop-ai-trend` | 2026-10-14 | 3 | ✅ | [link](https://www.makeviral.ai/templates/headbop-ai-trend) |
| [Ghost Filter Prank: A Creepy Ghost Rises Behind You](makeviral/ghost-filter-prank-ai-trend/PROMPTS.md) | `ghost-filter-prank-ai-trend` | 2026-10-14 | 2 | ✅ | [link](https://www.makeviral.ai/templates/ghost-filter-prank-ai-trend) |
| [Gang Gang Dance AI: Do the Viral Jean Phil Battle Dance From One Photo](makeviral/gang-gang-dance-ai-trend/PROMPTS.md) | `gang-gang-dance-ai-trend` | 2026-10-14 | 2 | ✅ | [link](https://www.makeviral.ai/templates/gang-gang-dance-ai-trend) |
| [Crazy Frog AI Trend: You on the Invisible Motorbike](makeviral/crazy-frog-ai-trend/PROMPTS.md) | `crazy-frog-ai-trend` | 2026-10-14 | 3 | ✅ | [link](https://www.makeviral.ai/templates/crazy-frog-ai-trend) |
| [Car Roof Backflip AI Video: You Flip From One Car to the Next](makeviral/car-roof-backflip-ai-trend/PROMPTS.md) | `car-roof-backflip-ai-trend` | 2026-10-14 | 1 | ✅ | [link](https://www.makeviral.ai/templates/car-roof-backflip-ai-trend) |
| [Bad Times AI Trend: Argue With the Camera From One Photo](makeviral/bad-times-ai-trend/PROMPTS.md) | `bad-times-ai-trend` | 2026-10-14 | 4 | ✅ | [link](https://www.makeviral.ai/templates/bad-times-ai-trend) |
| [Dimitri Meme AI: Amanhã é Feriado, Starring You](makeviral/amanha-e-feriado-ai-trend/PROMPTS.md) | `amanha-e-feriado-ai-trend` | 2026-10-14 | 1 | ✅ | [link](https://www.makeviral.ai/templates/amanha-e-feriado-ai-trend) |
| [Heaven Hug AI: Run Into Their Arms Above the Clouds](makeviral/ai-heaven-reunion-hug/PROMPTS.md) | `ai-heaven-reunion-hug` | 2026-10-14 | 2 | ✅ | [link](https://www.makeviral.ai/templates/ai-heaven-reunion-hug) |
| [Day of the Dead Pet AI: Your Pet's First Día de Muertos](makeviral/ai-day-of-the-dead-pet/PROMPTS.md) | `ai-day-of-the-dead-pet` | 2026-10-14 | 4 | ✅ | [link](https://www.makeviral.ai/templates/ai-day-of-the-dead-pet) |
| [Car Jump AI Video: A Truck Flies Over You, You Stay Calm](makeviral/ai-car-jump-trend/PROMPTS.md) | `ai-car-jump-trend` | 2026-10-14 | 4 | ✅ | [link](https://www.makeviral.ai/templates/ai-car-jump-trend) |
| [Bob Filter Prank: AI Cuts Your Long Hair Into a Bob](makeviral/ai-bob-haircut-filter/PROMPTS.md) | `ai-bob-haircut-filter` | 2026-10-14 | 2 | ✅ | [link](https://www.makeviral.ai/templates/ai-bob-haircut-filter) |
| [Barn Find AI Trend: What Your Kids Will Find in the Barn](makeviral/ai-barn-find-truck-trend/PROMPTS.md) | `ai-barn-find-truck-trend` | 2026-10-14 | 4 | ✅ | [link](https://www.makeviral.ai/templates/ai-barn-find-truck-trend) |
| [Whining Dog Meme: Make Your Dog Whine Like the Viral Doberman](makeviral/whiny-dog-ai-trend/PROMPTS.md) | `whiny-dog-ai-trend` | 2026-10-13 | 2 | ✅ | [link](https://www.makeviral.ai/templates/whiny-dog-ai-trend) |
| [Squishy Face AI Trend: Turn Your Face Into a Squishy Toy From One Photo](makeviral/squishy-ai-trend/PROMPTS.md) | `squishy-ai-trend` | 2026-10-13 | 4 | ✅ | [link](https://www.makeviral.ai/templates/squishy-ai-trend) |
| [Popstar AI: Star in the Popstar Music Video From One Photo](makeviral/popstar-ai-trend/PROMPTS.md) | `popstar-ai-trend` | 2026-10-13 | 1 | ✅ | [link](https://www.makeviral.ai/templates/popstar-ai-trend) |
| [Cale Brown Dance AI: Do the Viral Keep On Steppin Steps From One Photo](makeviral/keep-on-steppin-ai-dance/PROMPTS.md) | `keep-on-steppin-ai-dance` | 2026-10-13 | 1 | ✅ | [link](https://www.makeviral.ai/templates/keep-on-steppin-ai-dance) |
| [Hawak Mo Ang Beat Dance AI: Do the Viral Filipino Dance From One Photo](makeviral/hawak-mo-ang-beat-ai-dance/PROMPTS.md) | `hawak-mo-ang-beat-ai-dance` | 2026-10-13 | 1 | ✅ | [link](https://www.makeviral.ai/templates/hawak-mo-ang-beat-ai-dance) |
| [Airplane Flying Over Head AI Trend: A Jet Right Above You](makeviral/ai-plane-over-head-trend/PROMPTS.md) | `ai-plane-over-head-trend` | 2026-10-13 | 5 | ✅ | [link](https://www.makeviral.ai/templates/ai-plane-over-head-trend) |
| [AI Baby Dance: Turn One Baby Photo Into the Viral Dance](makeviral/ai-baby-dance/PROMPTS.md) | `ai-baby-dance` | 2026-10-13 | 2 | ✅ | [link](https://www.makeviral.ai/templates/ai-baby-dance) |
| [24 Unforgettable Car Trend AI: Flick the 2 and 4, Reveal Your Car](makeviral/unforgettable-car-trend-ai/PROMPTS.md) | `unforgettable-car-trend-ai` | 2026-10-12 | 4 | ✅ | [link](https://www.makeviral.ai/templates/unforgettable-car-trend-ai) |
| [Toz Pembe AI: Dance the Routine at the Giant Boombox](makeviral/toz-pembe-ai-trend/PROMPTS.md) | `toz-pembe-ai-trend` | 2026-10-12 | 3 | ✅ | [link](https://www.makeviral.ai/templates/toz-pembe-ai-trend) |
| [Thriller Dance AI: Do the Zombie Dance With a Friend or Your Pet](makeviral/thriller-dance-ai-trend/PROMPTS.md) | `thriller-dance-ai-trend` | 2026-10-12 | 4 | ✅ | [link](https://www.makeviral.ai/templates/thriller-dance-ai-trend) |
| [Tecktonik Dance AI: Your Turn on the String-Light Stage](makeviral/tecktonik-dance-ai-trend/PROMPTS.md) | `tecktonik-dance-ai-trend` | 2026-10-12 | 3 | ✅ | [link](https://www.makeviral.ai/templates/tecktonik-dance-ai-trend) |
| [Single Ladies Dog Dance: Your Pet Takes Center Stage](makeviral/single-ladies-dog-dance-ai/PROMPTS.md) | `single-ladies-dog-dance-ai` | 2026-10-12 | 2 | ✅ | [link](https://www.makeviral.ai/templates/single-ladies-dog-dance-ai) |
| [Phone on the Train Trend: Your Face in the Paris Metro Reel](makeviral/phone-on-train-trend/PROMPTS.md) | `phone-on-train-trend` | 2026-10-12 | 1 | ✅ | [link](https://www.makeviral.ai/templates/phone-on-train-trend) |
| [My Ride Is Here: Hop on the Broom and Fly Off Beside the Car](makeviral/my-ride-is-here-broom-trend/PROMPTS.md) | `my-ride-is-here-broom-trend` | 2026-10-12 | 4 | ✅ | [link](https://www.makeviral.ai/templates/my-ride-is-here-broom-trend) |
| [Halay AI Trend: Dance the TV Show Halay With Two Friends](makeviral/halay-ai-trend/PROMPTS.md) | `halay-ai-trend` | 2026-10-12 | 2 | ✅ | [link](https://www.makeviral.ai/templates/halay-ai-trend) |
| [Gömleği Cekete Dönüşen Adam AI: Dance the Viral Turkish Wedding Clip](makeviral/gomlegi-cekete-donusen-adam-ai/PROMPTS.md) | `gomlegi-cekete-donusen-adam-ai` | 2026-10-12 | 2 | ✅ | [link](https://www.makeviral.ai/templates/gomlegi-cekete-donusen-adam-ai) |
| [Gas Station Dance AI: Put You and Your Friends in the Viral Road Trip Reel](makeviral/gas-station-dance-ai-trend/PROMPTS.md) | `gas-station-dance-ai-trend` | 2026-10-12 | 3 | ✅ | [link](https://www.makeviral.ai/templates/gas-station-dance-ai-trend) |
| [Elsa AI Trend: Let It Go in the Ice Palace, Starring Your Kid](makeviral/elsa-ai-trend/PROMPTS.md) | `elsa-ai-trend` | 2026-10-12 | 2 | ✅ | [link](https://www.makeviral.ai/templates/elsa-ai-trend) |
| [Billie Jean Dance AI: Do the Famous Moves With One Photo](makeviral/billie-jean-dance-ai-trend/PROMPTS.md) | `billie-jean-dance-ai-trend` | 2026-10-12 | 4 | ✅ | [link](https://www.makeviral.ai/templates/billie-jean-dance-ai-trend) |
| [AI Lion Friend: A Lion Walks Up to You on a Night Road](makeviral/ai-lion-friend-video/PROMPTS.md) | `ai-lion-friend-video` | 2026-10-12 | 4 | ✅ | [link](https://www.makeviral.ai/templates/ai-lion-friend-video) |
| [Catrina Makeup AI: See Yourself in Day of the Dead Makeup](makeviral/ai-day-of-the-dead-makeup/PROMPTS.md) | `ai-day-of-the-dead-makeup` | 2026-10-12 | 4 | ✅ | [link](https://www.makeviral.ai/templates/ai-day-of-the-dead-makeup) |
| [Not Bro Getting Arrested Again AI Video: The AI Arrest Trend From One Photo](makeviral/ai-arrest-trend/PROMPTS.md) | `ai-arrest-trend` | 2026-10-12 | 4 | ✅ | [link](https://www.makeviral.ai/templates/ai-arrest-trend) |
| [AI Airport Celebrity Video: Walk Out of Arrivals Like a Star](makeviral/ai-airport-star-arrival/PROMPTS.md) | `ai-airport-star-arrival` | 2026-10-12 | 9 | ✅ | [link](https://www.makeviral.ai/templates/ai-airport-star-arrival) |
| [2016 vs 2026: Your 2016 Self Walks In and Meets You](makeviral/2016-me-meets-2026-me-ai/PROMPTS.md) | `2016-me-meets-2026-me-ai` | 2026-10-12 | 4 | ✅ | [link](https://www.makeviral.ai/templates/2016-me-meets-2026-me-ai) |
| [Ramalama Bang Bang Trend: Your Pet's Halloween Costume Walk](makeviral/ramalama-ai-trend/PROMPTS.md) | `ramalama-ai-trend` | 2026-10-11 | 3 | ✅ | [link](https://www.makeviral.ai/templates/ramalama-ai-trend) |
| [Ozil Goal AI Trend: Score the Famous Solo Goal Yourself](makeviral/ozil-goal-ai-trend/PROMPTS.md) | `ozil-goal-ai-trend` | 2026-10-11 | 1 | ✅ | [link](https://www.makeviral.ai/templates/ozil-goal-ai-trend) |
| [Fredo Bang Oouuh AI Trend: Put the Two of You in the Kitchen](makeviral/oouuh-ai-trend/PROMPTS.md) | `oouuh-ai-trend` | 2026-10-11 | 1 | ✅ | [link](https://www.makeviral.ai/templates/oouuh-ai-trend) |
| [Nicole Kidman Dance AI: Do the Viral Routine With One Photo](makeviral/nicole-kidman-dance-ai-trend/PROMPTS.md) | `nicole-kidman-dance-ai-trend` | 2026-10-11 | 2 | ✅ | [link](https://www.makeviral.ai/templates/nicole-kidman-dance-ai-trend) |
| [Clapping Cat: Make Your Pet Grin and Clap Like the Black Cat](makeviral/clapping-cat-ai-video/PROMPTS.md) | `clapping-cat-ai-video` | 2026-10-11 | 4 | ✅ | [link](https://www.makeviral.ai/templates/clapping-cat-ai-video) |
| [Smalltown Boy Cats: Put Your Two Pets in the Viral AI Dance](makeviral/smalltown-boy-ai-dance/PROMPTS.md) | `smalltown-boy-ai-dance` | 2026-10-10 | 2 | ✅ | [link](https://www.makeviral.ai/templates/smalltown-boy-ai-dance) |
| [Raindance AI Trend: Put the Two of You on the Pier](makeviral/raindance-ai-trend/PROMPTS.md) | `raindance-ai-trend` | 2026-10-10 | 2 | ✅ | [link](https://www.makeviral.ai/templates/raindance-ai-trend) |
| [Burning Bridges AI Trend: Put Yourself in the "Where She At?" Party](makeviral/burning-bridges-ai-trend/PROMPTS.md) | `burning-bridges-ai-trend` | 2026-10-10 | 3 | ✅ | [link](https://www.makeviral.ai/templates/burning-bridges-ai-trend) |
| [Bulin 47 AI: Step Into the Dame Hombro Freestyle](makeviral/bulin-47-ai-trend/PROMPTS.md) | `bulin-47-ai-trend` | 2026-10-10 | 3 | ✅ | [link](https://www.makeviral.ai/templates/bulin-47-ai-trend) |
| [Alors On Danse AI: Put You and a Friend in the Studio Sketch](makeviral/alors-on-danse-ai-trend/PROMPTS.md) | `alors-on-danse-ai-trend` | 2026-10-10 | 2 | ✅ | [link](https://www.makeviral.ai/templates/alors-on-danse-ai-trend) |
| [AI School Photo: Classic School Pictures From a Phone Photo](makeviral/ai-school-photo/PROMPTS.md) | `ai-school-photo` | 2026-10-09 | 1 | ✅ | [link](https://www.makeviral.ai/templates/ai-school-photo) |
| [AI Pumpkin Head Photoshoot: The Halloween Trend From One Photo](makeviral/ai-pumpkin-head-photoshoot/PROMPTS.md) | `ai-pumpkin-head-photoshoot` | 2026-10-09 | 4 | ✅ | [link](https://www.makeviral.ai/templates/ai-pumpkin-head-photoshoot) |
| [Knight Sword Swap AI Video: The Big Knight Takes the Heavy Sword](makeviral/knight-sword-swap-ai-video/PROMPTS.md) | `knight-sword-swap-ai-video` | 2026-10-08 | 3 | ✅ | [link](https://www.makeviral.ai/templates/knight-sword-swap-ai-video) |
| [Remember Your Gym Bro AI Video: Your Tiny Knight Next to a Giant](makeviral/knight-standing-ai-video/PROMPTS.md) | `knight-standing-ai-video` | 2026-10-08 | 2 | ✅ | [link](https://www.makeviral.ai/templates/knight-standing-ai-video) |
| [Knight Cat AI Video: Make Your Cat or Dog the Kitten Knight](makeviral/knight-cat-ai-video/PROMPTS.md) | `knight-cat-ai-video` | 2026-10-08 | 9 | ✅ | [link](https://www.makeviral.ai/templates/knight-cat-ai-video) |
| [Ghostface AI Trend: Put Yourself in the 90s Horror Phone Call](makeviral/ghostface-ai-trend/PROMPTS.md) | `ghostface-ai-trend` | 2026-10-08 | 4 | ✅ | [link](https://www.makeviral.ai/templates/ghostface-ai-trend) |
| [Mom and Baby Knight AI Video: You and Your Little One as Knights](makeviral/baby-knight-ai-video/PROMPTS.md) | `baby-knight-ai-video` | 2026-10-08 | 1 | ✅ | [link](https://www.makeviral.ai/templates/baby-knight-ai-video) |
| [AI Zombie Trend: The Zombie Love Story With Your Partner or Pet](makeviral/ai-zombie-trend/PROMPTS.md) | `ai-zombie-trend` | 2026-10-08 | 3 | ✅ | [link](https://www.makeviral.ai/templates/ai-zombie-trend) |
| [Rumpelstiltskin AI: Make the Tip Toe Dance With Your Face](makeviral/ai-rumpelstiltskin-dance/PROMPTS.md) | `ai-rumpelstiltskin-dance` | 2026-10-08 | 6 | ✅ | [link](https://www.makeviral.ai/templates/ai-rumpelstiltskin-dance) |
| [AI Dog Costume: Your Dog or Cat in Any Halloween Costume](makeviral/ai-pet-halloween-costume/PROMPTS.md) | `ai-pet-halloween-costume` | 2026-10-08 | 5 | ✅ | [link](https://www.makeviral.ai/templates/ai-pet-halloween-costume) |
| [AI Halloween Costume Try-On: See Yourself in a Costume Before You Buy](makeviral/ai-halloween-costume/PROMPTS.md) | `ai-halloween-costume` | 2026-10-08 | 4 | ✅ | [link](https://www.makeviral.ai/templates/ai-halloween-costume) |
| [AI Ghost Photoshoot: The Sheet Ghost Trend From One Photo](makeviral/ai-ghost-photoshoot/PROMPTS.md) | `ai-ghost-photoshoot` | 2026-10-08 | 5 | ✅ | [link](https://www.makeviral.ai/templates/ai-ghost-photoshoot) |
| [AI Ceiling Fan Trend: Change Your Outfit on Every Blade Pass](makeviral/ai-ceiling-fan-trend/PROMPTS.md) | `ai-ceiling-fan-trend` | 2026-10-08 | 6 | ✅ | [link](https://www.makeviral.ai/templates/ai-ceiling-fan-trend) |
| [Storm AI Trend: Stand Still While the Crowd Bows](makeviral/storm-ai-trend/PROMPTS.md) | `storm-ai-trend` | 2026-09-30 | 1 | ✅ | [link](https://www.makeviral.ai/templates/storm-ai-trend) |
| [Giant Bed AI Trend: Make "The Bed of My Dreams" Video](makeviral/giant-bed-ai-trend/PROMPTS.md) | `giant-bed-ai-trend` | 2026-09-30 | 2 | ✅ | [link](https://www.makeviral.ai/templates/giant-bed-ai-trend) |
| [Earth Zoom Out AI: From a Selfie to Space in One Shot](makeviral/earth-zoom-out-ai/PROMPTS.md) | `earth-zoom-out-ai` | 2026-09-30 | 2 | ✅ | [link](https://www.makeviral.ai/templates/earth-zoom-out-ai) |
| [AI Hug Video: Turn Two Photos Into a Warm Hug](makeviral/ai-hug-video/PROMPTS.md) | `ai-hug-video` | 2026-09-30 | 2 | ✅ | [link](https://www.makeviral.ai/templates/ai-hug-video) |
| [Hotel Lobby AI: Make the Hotel Lobby Trend Video](makeviral/ai-hotel-lobby-trend/PROMPTS.md) | `ai-hotel-lobby-trend` | 2026-09-30 | 5 | ✅ | [link](https://www.makeviral.ai/templates/ai-hotel-lobby-trend) |
| [AI Baby Generator: Make a Future Baby Home Video](makeviral/ai-future-baby-video/PROMPTS.md) | `ai-future-baby-video` | 2026-09-30 | 2 | ✅ | [link](https://www.makeviral.ai/templates/ai-future-baby-video) |
| [AI Dog Dancing Video: Make Your Pet Dance](makeviral/ai-dancing-dog-video/PROMPTS.md) | `ai-dancing-dog-video` | 2026-09-30 | 4 | ✅ | [link](https://www.makeviral.ai/templates/ai-dancing-dog-video) |
| [AI Crying Video: Make the Tears Effect From One Photo](makeviral/ai-crying-video/PROMPTS.md) | `ai-crying-video` | 2026-09-30 | 4 | ✅ | [link](https://www.makeviral.ai/templates/ai-crying-video) |
| [AI Cinema Breakout Video: The Train Comes Out of the Screen](makeviral/ai-cinema-breakout-video/PROMPTS.md) | `ai-cinema-breakout-video` | 2026-09-30 | 2 | ✅ | [link](https://www.makeviral.ai/templates/ai-cinema-breakout-video) |
| [80s AI Trend: Your 1985 Photo and Home Video](makeviral/80s-ai-trend/PROMPTS.md) | `80s-ai-trend` | 2026-09-30 | 2 | ✅ | [link](https://www.makeviral.ai/templates/80s-ai-trend) |

### Remake Your Meme

| Template | Slug | Date | Prompts | Demo | Page |
| --- | --- | --- | ---: | --- | --- |
| [Zombie Couple AI Video Generator](remakeyourmeme/zombie-couple-ai-trend/PROMPTS.md) | `zombie-couple-ai-trend` | unknown | no (one-tap) | ✅ | [link](https://remakeyourmeme.com/templates/zombie-couple-ai-trend/) |
| [Vossi Bop AI Video Generator](remakeyourmeme/vossi-bop-ai-video-generator/PROMPTS.md) | `vossi-bop-ai-video-generator` | unknown | no (one-tap) | ✅ | [link](https://remakeyourmeme.com/templates/vossi-bop-ai-video-generator/) |
| [Tip Toeing In My Jordans AI Meme Generator](remakeyourmeme/tip-toeing-in-my-jordans-ai/PROMPTS.md) | `tip-toeing-in-my-jordans-ai` | unknown | no (one-tap) | — | [link](https://remakeyourmeme.com/templates/tip-toeing-in-my-jordans-ai/) |
| [Outstanding Tiny Desk AI Video Generator](remakeyourmeme/tiny-desk-ai-video-generator/PROMPTS.md) | `tiny-desk-ai-video-generator` | unknown | no (one-tap) | ✅ | [link](https://remakeyourmeme.com/templates/tiny-desk-ai-video-generator/) |
| [Smalltown Boy cat dance](remakeyourmeme/smalltown-boy-cat-dance/PROMPTS.md) | `smalltown-boy-cat-dance` | unknown | no (one-tap) | ✅ | [link](https://remakeyourmeme.com/templates/smalltown-boy-cat-dance/) |
| [Rumpelstiltskin AI Video Generator](remakeyourmeme/rumpelstiltskin-ai-video/PROMPTS.md) | `rumpelstiltskin-ai-video` | unknown | no (one-tap) | — | [link](https://remakeyourmeme.com/templates/rumpelstiltskin-ai-video/) |
| [Raindance AI trend](remakeyourmeme/raindance-ai-trend/PROMPTS.md) | `raindance-ai-trend` | unknown | no (one-tap) | ✅ | [link](https://remakeyourmeme.com/templates/raindance-ai-trend/) |
| [No Scrubs AI Video Generator](remakeyourmeme/no-scrubs-ai-video-generator/PROMPTS.md) | `no-scrubs-ai-video-generator` | unknown | no (one-tap) | ✅ | [link](https://remakeyourmeme.com/templates/no-scrubs-ai-video-generator/) |
| [Middle Finger Dunk AI Video Generator](remakeyourmeme/middle-finger-dunk-ai-video-generator/PROMPTS.md) | `middle-finger-dunk-ai-video-generator` | unknown | no (one-tap) | ✅ | [link](https://remakeyourmeme.com/templates/middle-finger-dunk-ai-video-generator/) |
| [Ice Ice Baby Dance AI Video Generator](remakeyourmeme/ice-ice-baby-dance-ai-video-generator/PROMPTS.md) | `ice-ice-baby-dance-ai-video-generator` | unknown | no (one-tap) | — | [link](https://remakeyourmeme.com/templates/ice-ice-baby-dance-ai-video-generator/) |
| [I Love The Smiths AI Video Generator](remakeyourmeme/i-love-the-smiths-ai-video-generator/PROMPTS.md) | `i-love-the-smiths-ai-video-generator` | unknown | no (one-tap) | ✅ | [link](https://remakeyourmeme.com/templates/i-love-the-smiths-ai-video-generator/) |
| [Hug in Heaven AI Video Generator](remakeyourmeme/hug-in-heaven/PROMPTS.md) | `hug-in-heaven` | unknown | no (one-tap) | ✅ | [link](https://remakeyourmeme.com/templates/hug-in-heaven/) |
| [Hop Hop Hop AI Video Generator](remakeyourmeme/hop-hop-hop-ai/PROMPTS.md) | `hop-hop-hop-ai` | unknown | no (one-tap) | ✅ | [link](https://remakeyourmeme.com/templates/hop-hop-hop-ai/) |
| [Ghostface AI trend](remakeyourmeme/ghostface-ai-trend/PROMPTS.md) | `ghostface-ai-trend` | unknown | no (one-tap) | ✅ | [link](https://remakeyourmeme.com/templates/ghostface-ai-trend/) |
| [Gangnam Style AI Video Generator](remakeyourmeme/gangnam-style-ai-video-generator/PROMPTS.md) | `gangnam-style-ai-video-generator` | unknown | no (one-tap) | ✅ | [link](https://remakeyourmeme.com/templates/gangnam-style-ai-video-generator/) |
| [Fancy Cafe AI Video Generator](remakeyourmeme/fancy-cafe-ai-video-generator/PROMPTS.md) | `fancy-cafe-ai-video-generator` | unknown | no (one-tap) | ✅ | [link](https://remakeyourmeme.com/templates/fancy-cafe-ai-video-generator/) |
| [Dime Dime Baby AI Video Generator](remakeyourmeme/dime-dime-baby-ai-video-generator/PROMPTS.md) | `dime-dime-baby-ai-video-generator` | unknown | no (one-tap) | ✅ | [link](https://remakeyourmeme.com/templates/dime-dime-baby-ai-video-generator/) |
| [Crochet filter AI](remakeyourmeme/crochet-filter-ai/PROMPTS.md) | `crochet-filter-ai` | unknown | no (one-tap) | — | [link](https://remakeyourmeme.com/templates/crochet-filter-ai/) |
| [Crazy Frog AI Video Generator](remakeyourmeme/crazy-frog-ai-trend/PROMPTS.md) | `crazy-frog-ai-trend` | unknown | no (one-tap) | ✅ | [link](https://remakeyourmeme.com/templates/crazy-frog-ai-trend/) |
| [Coldplay Kiss Cam AI Video Generator](remakeyourmeme/coldplay-kiss-cam-ai-video-generator/PROMPTS.md) | `coldplay-kiss-cam-ai-video-generator` | unknown | no (one-tap) | ✅ | [link](https://remakeyourmeme.com/templates/coldplay-kiss-cam-ai-video-generator/) |
| [Closed on Sunday AI Video Generator](remakeyourmeme/closed-on-sunday-ai-trend/PROMPTS.md) | `closed-on-sunday-ai-trend` | unknown | no (one-tap) | ✅ | [link](https://remakeyourmeme.com/templates/closed-on-sunday-ai-trend/) |
| [Chipmunks Dance AI Video Generator](remakeyourmeme/chipmunks-dance-ai-video-generator/PROMPTS.md) | `chipmunks-dance-ai-video-generator` | unknown | no (one-tap) | ✅ | [link](https://remakeyourmeme.com/templates/chipmunks-dance-ai-video-generator/) |
| [Car Alarm Dance AI Video Generator](remakeyourmeme/car-alarm-dance-ai-video-generator/PROMPTS.md) | `car-alarm-dance-ai-video-generator` | unknown | no (one-tap) | ✅ | [link](https://remakeyourmeme.com/templates/car-alarm-dance-ai-video-generator/) |
| [Burning Bridges AI Video Generator](remakeyourmeme/burning-bridges-ai-trend/PROMPTS.md) | `burning-bridges-ai-trend` | unknown | no (one-tap) | ✅ | [link](https://remakeyourmeme.com/templates/burning-bridges-ai-trend/) |
| [Bulin 47 AI Video Generator](remakeyourmeme/bulin-47-ai-trend/PROMPTS.md) | `bulin-47-ai-trend` | unknown | no (one-tap) | ✅ | [link](https://remakeyourmeme.com/templates/bulin-47-ai-trend/) |
| [Babydoll Dance AI Video Generator](remakeyourmeme/babydoll-dance-ai/PROMPTS.md) | `babydoll-dance-ai` | unknown | no (one-tap) | ✅ | [link](https://remakeyourmeme.com/templates/babydoll-dance-ai/) |
| [Avatar Seven Havens AI](remakeyourmeme/avatar-seven-havens-ai/PROMPTS.md) | `avatar-seven-havens-ai` | unknown | no (one-tap) | — | [link](https://remakeyourmeme.com/templates/avatar-seven-havens-ai/) |
| [Alors On Danse AI Video Generator](remakeyourmeme/alors-on-danse-ai-trend/PROMPTS.md) | `alors-on-danse-ai-trend` | unknown | no (one-tap) | ✅ | [link](https://remakeyourmeme.com/templates/alors-on-danse-ai-trend/) |
| [AI pumpkin head photoshoot](remakeyourmeme/ai-pumpkin-head-photoshoot/PROMPTS.md) | `ai-pumpkin-head-photoshoot` | unknown | no (one-tap) | ✅ | [link](https://remakeyourmeme.com/templates/ai-pumpkin-head-photoshoot/) |
| [Hotel Lobby AI Video Generator](remakeyourmeme/ai-hotel-lobby-trend/PROMPTS.md) | `ai-hotel-lobby-trend` | unknown | no (one-tap) | — | [link](https://remakeyourmeme.com/templates/ai-hotel-lobby-trend/) |
| [AI Halloween costume](remakeyourmeme/ai-halloween-costume/PROMPTS.md) | `ai-halloween-costume` | unknown | no (one-tap) | ✅ | [link](https://remakeyourmeme.com/templates/ai-halloween-costume/) |
| [AI ghost photoshoot](remakeyourmeme/ai-ghost-photoshoot/PROMPTS.md) | `ai-ghost-photoshoot` | unknown | no (one-tap) | ✅ | [link](https://remakeyourmeme.com/templates/ai-ghost-photoshoot/) |
| [AI 90s school photo](remakeyourmeme/ai-90s-school-photo/PROMPTS.md) | `ai-90s-school-photo` | unknown | no (one-tap) | ✅ | [link](https://remakeyourmeme.com/templates/ai-90s-school-photo/) |
| [24K Magic AI Video Generator](remakeyourmeme/24k-magic-ai-video-generator/PROMPTS.md) | `24k-magic-ai-video-generator` | unknown | no (one-tap) | ✅ | [link](https://remakeyourmeme.com/templates/24k-magic-ai-video-generator/) |

### Media.io

| Template | Slug | Date | Prompts | Demo | Page |
| --- | --- | --- | ---: | --- | --- |
| [Under the Fan AI Video](mediaio/under-the-fan-ai-video/PROMPTS.md) | `under-the-fan-ai-video` | unknown | 1 | ✅ | [link](https://www.media.io/ai/explore/zone/under-the-fan-ai-video) |
| [Ramalama Bang Bang](mediaio/ramalama-halloween-ai-video-trend/PROMPTS.md) | `ramalama-halloween-ai-video-trend` | unknown | 0 | — | [link](https://www.media.io/ai/explore/zone/ramalama-halloween-ai-video-trend) |
| [Raindance AI Trend](mediaio/raindance-ai-video-generator/PROMPTS.md) | `raindance-ai-video-generator` | unknown | 1 | ✅ | [link](https://www.media.io/ai/explore/zone/raindance-ai-video-generator) |
| [Polar Bear 2026 AI Video](mediaio/polar-bear-2026-ai-video/PROMPTS.md) | `polar-bear-2026-ai-video` | unknown | 1 | ✅ | [link](https://www.media.io/ai/explore/zone/polar-bear-2026-ai-video) |
| [Parking Lot Vibe AI Video Trend](mediaio/parking-lot-vibe-ai-video/PROMPTS.md) | `parking-lot-vibe-ai-video` | unknown | 1 | ✅ | [link](https://www.media.io/ai/explore/zone/parking-lot-vibe-ai-video) |
| [OOUUH AI Kitchen Duet](mediaio/oouuh-ai-kitchen-duet/PROMPTS.md) | `oouuh-ai-kitchen-duet` | unknown | 1 | ✅ | [link](https://www.media.io/ai/explore/zone/oouuh-ai-kitchen-duet) |
| [Not Bro Getting Arrested Again AI Video Generator](mediaio/not-bro-getting-arrested-again-ai-video-trend/PROMPTS.md) | `not-bro-getting-arrested-again-ai-video-trend` | unknown | 0 | — | [link](https://www.media.io/ai/explore/zone/not-bro-getting-arrested-again-ai-video-trend) |
| [NFL AI Fan](mediaio/nfl-ai-fan-cam-generator/PROMPTS.md) | `nfl-ai-fan-cam-generator` | unknown | 1 | ✅ | [link](https://www.media.io/ai/explore/zone/nfl-ai-fan-cam-generator) |
| [Navratri Metro Nine Forms AI Video](mediaio/navratri-metro-nine-forms-ai-video/PROMPTS.md) | `navratri-metro-nine-forms-ai-video` | unknown | 1 | ✅ | [link](https://www.media.io/ai/explore/zone/navratri-metro-nine-forms-ai-video) |
| [Gang Gang Dance](mediaio/gang-gang-dance-ai-video/PROMPTS.md) | `gang-gang-dance-ai-video` | unknown | 1 | ✅ | [link](https://www.media.io/ai/explore/zone/gang-gang-dance-ai-video) |
| [Flying Tesla Roadster AI Video](mediaio/flying-tesla-roadster-ai-video/PROMPTS.md) | `flying-tesla-roadster-ai-video` | unknown | 0 | — | [link](https://www.media.io/ai/explore/zone/flying-tesla-roadster-ai-video) |
| [Connor Price Slide Dance AI Video Generator](mediaio/connor-price-slide-dance-ai-video/PROMPTS.md) | `connor-price-slide-dance-ai-video` | unknown | 1 | ✅ | [link](https://www.media.io/ai/explore/zone/connor-price-slide-dance-ai-video) |
| [Coldplay Kiss Cam AI](mediaio/coldplay-kiss-cam-ai-filter/PROMPTS.md) | `coldplay-kiss-cam-ai-filter` | unknown | 1 | — | [link](https://www.media.io/ai/explore/zone/coldplay-kiss-cam-ai-filter) |
| [BbY Wow Guy AI Dance](mediaio/bby-wow-guy-ai-video/PROMPTS.md) | `bby-wow-guy-ai-video` | unknown | 1 | ✅ | [link](https://www.media.io/ai/explore/zone/bby-wow-guy-ai-video) |
| [Ausar AI Hotel Lobby](mediaio/ausar-ai-hotel-lobby/PROMPTS.md) | `ausar-ai-hotel-lobby` | unknown | 0 | ✅ | [link](https://www.media.io/ai/explore/zone/ausar-ai-hotel-lobby) |
| [Aura Farming Korean AI Video](mediaio/aura-farming-korean-ai-video/PROMPTS.md) | `aura-farming-korean-ai-video` | unknown | 0 | — | [link](https://www.media.io/ai/explore/zone/aura-farming-korean-ai-video) |
| [AI Food Drip Effect](mediaio/ai-food-drip-effect/PROMPTS.md) | `ai-food-drip-effect` | unknown | 0 | — | [link](https://www.media.io/ai/effect/create/ai-food-drip-effect) |
| [AI Car Video Generator](mediaio/ai-car-video-generator/PROMPTS.md) | `ai-car-video-generator` | unknown | 1 | ✅ | [link](https://www.media.io/ai/explore/zone/ai-car-video-generator) |

### Kavel

| Template | Slug | Date | Prompts | Demo | Page |
| --- | --- | --- | ---: | --- | --- |
| [Zombie Couple Video](kavel/zombie-couple-video/PROMPTS.md) | `zombie-couple-video` | unknown | 1 | ✅ | [link](https://www.kavel.ai/video/zombie-couple-video) |
| [Zombie AI Video](kavel/zombie-ai-video/PROMPTS.md) | `zombie-ai-video` | unknown | 6 | ✅ | [link](https://www.kavel.ai/video/zombie-ai-video) |
| [Wipe Me Down Dance AI](kavel/wipe-me-down-ai-dance-video/PROMPTS.md) | `wipe-me-down-ai-dance-video` | unknown | 2 | ✅ | [link](https://www.kavel.ai/video/wipe-me-down-ai-dance-video) |
| [White Chicks Car Scene AI](kavel/white-chicks-car-scene-ai/PROMPTS.md) | `white-chicks-car-scene-ai` | unknown | 4 | ✅ | [link](https://www.kavel.ai/video/white-chicks-car-scene-ai) |
| [Venom Makeup Video](kavel/venom-makeup-video/PROMPTS.md) | `venom-makeup-video` | unknown | 3 | ✅ | [link](https://www.kavel.ai/video/venom-makeup-video) |
| [Venom Car AI](kavel/venom-car-ai-video/PROMPTS.md) | `venom-car-ai-video` | unknown | 4 | ✅ | [link](https://www.kavel.ai/video/venom-car-ai-video) |
| [Van Damme AI Dance](kavel/van-damme-ai-dance/PROMPTS.md) | `van-damme-ai-dance` | unknown | 6 | ✅ | [link](https://www.kavel.ai/video/van-damme-ai-dance) |
| [Unforgettable Car Trend](kavel/unforgettable-car-ai-video/PROMPTS.md) | `unforgettable-car-ai-video` | unknown | 4 | ✅ | [link](https://www.kavel.ai/video/unforgettable-car-ai-video) |
| [Twilight Baseball Scene AI Video](kavel/twilight-baseball-scene/PROMPTS.md) | `twilight-baseball-scene` | unknown | 2 | ✅ | [link](https://www.kavel.ai/video/twilight-baseball-scene) |
| [Toc Toc AI Dance](kavel/toc-toc-ai-dance/PROMPTS.md) | `toc-toc-ai-dance` | unknown | 4 | ✅ | [link](https://www.kavel.ai/video/toc-toc-ai-dance) |
| [Tip Toeing in My Jordans AI](kavel/tip-toeing-in-my-jordans-ai/PROMPTS.md) | `tip-toeing-in-my-jordans-ai` | unknown | 2 | ✅ | [link](https://www.kavel.ai/video/tip-toeing-in-my-jordans-ai) |
| [Thriller AI Dance](kavel/thriller-dance-ai-video/PROMPTS.md) | `thriller-dance-ai-video` | unknown | 4 | ✅ | [link](https://www.kavel.ai/video/thriller-dance-ai-video) |
| [Tesla Flying Car AI Video](kavel/tesla-flying-car-ai-video/PROMPTS.md) | `tesla-flying-car-ai-video` | unknown | 0 | ✅ | [link](https://www.kavel.ai/video/tesla-flying-car-ai-video) |
| [Tecktonik Dance AI](kavel/tecktonik-dance-ai/PROMPTS.md) | `tecktonik-dance-ai` | unknown | 5 | ✅ | [link](https://www.kavel.ai/video/tecktonik-dance-ai) |
| [Susan Dell Dance AI](kavel/susan-dell-dance-ai-video/PROMPTS.md) | `susan-dell-dance-ai-video` | unknown | 0 | ✅ | [link](https://www.kavel.ai/video/susan-dell-dance-ai-video) |
| [STORM II AI Video](kavel/storm-ii-ai-video/PROMPTS.md) | `storm-ii-ai-video` | unknown | 0 | ✅ | [link](https://www.kavel.ai/video/storm-ii-ai-video) |
| [Spiderman Mom and Son Trend](kavel/spiderman-mom-and-son-trend/PROMPTS.md) | `spiderman-mom-and-son-trend` | unknown | 0 | ✅ | [link](https://www.kavel.ai/video/spiderman-mom-and-son-trend) |
| [Smalltown Boy Dance Meme](kavel/smalltown-boy-dance-meme/PROMPTS.md) | `smalltown-boy-dance-meme` | unknown | 5 | ✅ | [link](https://www.kavel.ai/video/smalltown-boy-dance-meme) |
| [Smalltown Boy AI](kavel/smalltown-boy-ai/PROMPTS.md) | `smalltown-boy-ai` | unknown | 5 | ✅ | [link](https://www.kavel.ai/video/smalltown-boy-ai) |
| [Singing Pets AI Video](kavel/singing-pets-ai/PROMPTS.md) | `singing-pets-ai` | unknown | 5 | ✅ | [link](https://www.kavel.ai/video/singing-pets-ai) |
| [Shan Shen Bu](kavel/shan-shen-bu/PROMPTS.md) | `shan-shen-bu` | unknown | 5 | ✅ | [link](https://www.kavel.ai/video/shan-shen-bu) |
| [Ramalama Bang Bang Trend AI Video](kavel/ramalama-bang-bang-trend/PROMPTS.md) | `ramalama-bang-bang-trend` | unknown | 1 | ✅ | [link](https://www.kavel.ai/video/ramalama-bang-bang-trend) |
| [Raindance AI Trend](kavel/raindance-ai-trend/PROMPTS.md) | `raindance-ai-trend` | unknown | 1 | ✅ | [link](https://www.kavel.ai/video/raindance-ai-trend) |
| [Popstar AI Video](kavel/popstar-ai-video/PROMPTS.md) | `popstar-ai-video` | unknown | 2 | ✅ | [link](https://www.kavel.ai/video/popstar-ai-video) |
| [Plug Walk AI Filter](kavel/plug-walk-ai-filter/PROMPTS.md) | `plug-walk-ai-filter` | unknown | 3 | ✅ | [link](https://www.kavel.ai/video/plug-walk-ai-filter) |
| [Pig Riding AI Video](kavel/pig-riding-ai-video/PROMPTS.md) | `pig-riding-ai-video` | unknown | 5 | ✅ | [link](https://www.kavel.ai/video/pig-riding-ai-video) |
| [Pet Memorial AI Video](kavel/pet-memorial-ai-video/PROMPTS.md) | `pet-memorial-ai-video` | unknown | 4 | ✅ | [link](https://www.kavel.ai/video/pet-memorial-ai-video) |
| [Perdon AI Trend](kavel/perdon-ai-trend/PROMPTS.md) | `perdon-ai-trend` | unknown | 0 | ✅ | [link](https://www.kavel.ai/video/perdon-ai-trend) |
| [Patrick Swayze AI Dance](kavel/patrick-swayze-dance-ai-video/PROMPTS.md) | `patrick-swayze-dance-ai-video` | unknown | 5 | ✅ | [link](https://www.kavel.ai/video/patrick-swayze-dance-ai-video) |
| [Pata Chalega AI Video](kavel/pata-chalega-ai-video/PROMPTS.md) | `pata-chalega-ai-video` | unknown | 1 | ✅ | [link](https://www.kavel.ai/video/pata-chalega-ai-video) |
| [Paparazzi Red Carpet AI Video](kavel/paparazzi-red-carpet-ai-video/PROMPTS.md) | `paparazzi-red-carpet-ai-video` | unknown | 0 | ✅ | [link](https://www.kavel.ai/video/paparazzi-red-carpet-ai-video) |
| [Ozil Goal AI](kavel/ozil-goal-ai-video/PROMPTS.md) | `ozil-goal-ai-video` | unknown | 4 | ✅ | [link](https://www.kavel.ai/video/ozil-goal-ai-video) |
| [Oouuh AI](kavel/oouuh-ai/PROMPTS.md) | `oouuh-ai` | unknown | 2 | ✅ | [link](https://www.kavel.ai/video/oouuh-ai) |
| [No Te Da Miedo Andar Sola AI Video](kavel/no-te-da-miedo-andar-sola-ai-video/PROMPTS.md) | `no-te-da-miedo-andar-sola-ai-video` | unknown | 6 | ✅ | [link](https://www.kavel.ai/video/no-te-da-miedo-andar-sola-ai-video) |
| [No Guidance Dance AI](kavel/no-guidance-dance/PROMPTS.md) | `no-guidance-dance` | unknown | 6 | ✅ | [link](https://www.kavel.ai/video/no-guidance-dance) |
| [Nightwing AI Trend](kavel/nightwing-ai-trend/PROMPTS.md) | `nightwing-ai-trend` | unknown | 0 | ✅ | [link](https://www.kavel.ai/video/nightwing-ai-trend) |
| [Ngifuna Wena Dance](kavel/ngifuna-wena-dance/PROMPTS.md) | `ngifuna-wena-dance` | unknown | 5 | ✅ | [link](https://www.kavel.ai/video/ngifuna-wena-dance) |
| [My Ride Is Here Broom Trend](kavel/my-ride-is-here-broom-trend/PROMPTS.md) | `my-ride-is-here-broom-trend` | unknown | 3 | ✅ | [link](https://www.kavel.ai/video/my-ride-is-here-broom-trend) |
| [Mom Dad Sister Brother Trend](kavel/mom-dad-sister-brother-trend/PROMPTS.md) | `mom-dad-sister-brother-trend` | unknown | 0 | ✅ | [link](https://www.kavel.ai/video/mom-dad-sister-brother-trend) |
| [LEGO Truck Wash AI Video](kavel/lego-truck-wash-ai-video/PROMPTS.md) | `lego-truck-wash-ai-video` | unknown | 0 | ✅ | [link](https://www.kavel.ai/video/lego-truck-wash-ai-video) |
| [Layoo AI Dance](kavel/layoo-ai-dance/PROMPTS.md) | `layoo-ai-dance` | unknown | 3 | ✅ | [link](https://www.kavel.ai/video/layoo-ai-dance) |
| [Lamine Yamal Rabona AI](kavel/lamine-yamal-rabona-ai/PROMPTS.md) | `lamine-yamal-rabona-ai` | unknown | 0 | ✅ | [link](https://www.kavel.ai/video/lamine-yamal-rabona-ai) |
| [La Calabaza Dance](kavel/la-calabaza-dance/PROMPTS.md) | `la-calabaza-dance` | unknown | 3 | ✅ | [link](https://www.kavel.ai/video/la-calabaza-dance) |
| [Knight Cat AI Video](kavel/knight-cat-ai-video/PROMPTS.md) | `knight-cat-ai-video` | unknown | 4 | ✅ | [link](https://www.kavel.ai/video/knight-cat-ai-video) |
| [Keep On Steppin AI Dance](kavel/keep-on-steppin-ai-dance-video/PROMPTS.md) | `keep-on-steppin-ai-dance-video` | unknown | 4 | ✅ | [link](https://www.kavel.ai/video/keep-on-steppin-ai-dance-video) |
| [Check One Check Two AI Video](kavel/jme-check-one-check-two/PROMPTS.md) | `jme-check-one-check-two` | unknown | 5 | ✅ | [link](https://www.kavel.ai/video/jme-check-one-check-two) |
| [The Jawn Dance AI](kavel/jawn-dance-ai-video/PROMPTS.md) | `jawn-dance-ai-video` | unknown | 5 | ✅ | [link](https://www.kavel.ai/video/jawn-dance-ai-video) |
| [ILLIT You're Under Arrest AI Dance](kavel/illit-you-re-under-arrest-ai-dance/PROMPTS.md) | `illit-you-re-under-arrest-ai-dance` | unknown | 6 | ✅ | [link](https://www.kavel.ai/video/illit-you-re-under-arrest-ai-dance) |
| [I Feel Like Nicole AI](kavel/i-feel-like-nicole-ai-video/PROMPTS.md) | `i-feel-like-nicole-ai-video` | unknown | 4 | ✅ | [link](https://www.kavel.ai/video/i-feel-like-nicole-ai-video) |
| [Hotel Lobby AI Video](kavel/hotel-lobby-ai-video/PROMPTS.md) | `hotel-lobby-ai-video` | unknown | 1 | ✅ | [link](https://www.kavel.ai/video/hotel-lobby-ai-video) |
| [Hit the Road Dude AI Video](kavel/hit-the-road-dude-ai-video/PROMPTS.md) | `hit-the-road-dude-ai-video` | unknown | 3 | ✅ | [link](https://www.kavel.ai/video/hit-the-road-dude-ai-video) |
| [Heavenly Reunion AI Video](kavel/heavenly-reunion-ai-video/PROMPTS.md) | `heavenly-reunion-ai-video` | unknown | 4 | ✅ | [link](https://www.kavel.ai/video/heavenly-reunion-ai-video) |
| [Head Bop Animation](kavel/head-bop-animation/PROMPTS.md) | `head-bop-animation` | unknown | 4 | ✅ | [link](https://www.kavel.ai/video/head-bop-animation) |
| [Happy Friday I'm Onnat AI Video](kavel/happy-friday-im-onnat-ai-video/PROMPTS.md) | `happy-friday-im-onnat-ai-video` | unknown | 2 | ✅ | [link](https://www.kavel.ai/video/happy-friday-im-onnat-ai-video) |
| [Ghost Photoshoot Trend AI Video](kavel/ghost-photoshoot-trend/PROMPTS.md) | `ghost-photoshoot-trend` | unknown | 1 | ✅ | [link](https://www.kavel.ai/video/ghost-photoshoot-trend) |
| [Ghost Filter Prank AI](kavel/ghost-filter-prank-ai/PROMPTS.md) | `ghost-filter-prank-ai` | unknown | 5 | ✅ | [link](https://www.kavel.ai/video/ghost-filter-prank-ai) |
| [Genjutsu Video](kavel/genjutsu-video/PROMPTS.md) | `genjutsu-video` | unknown | 1 | ✅ | [link](https://www.kavel.ai/video/genjutsu-video) |
| [Gas Station Trend AI](kavel/gas-station-ai-video/PROMPTS.md) | `gas-station-ai-video` | unknown | 5 | ✅ | [link](https://www.kavel.ai/video/gas-station-ai-video) |
| [Gangnam Style AI Dance](kavel/gangnam-style-ai-dance/PROMPTS.md) | `gangnam-style-ai-dance` | unknown | 6 | ✅ | [link](https://www.kavel.ai/video/gangnam-style-ai-dance) |
| [FNAF Jumpscare AI](kavel/fnaf-jumpscare-ai/PROMPTS.md) | `fnaf-jumpscare-ai` | unknown | 0 | ✅ | [link](https://www.kavel.ai/video/fnaf-jumpscare-ai) |
| [Flying Car AI Video](kavel/flying-car-ai-video/PROMPTS.md) | `flying-car-ai-video` | unknown | 0 | ✅ | [link](https://www.kavel.ai/video/flying-car-ai-video) |
| [Fergie Baby Harlem Walk AI](kavel/fergie-baby-harlem-walk-ai-video/PROMPTS.md) | `fergie-baby-harlem-walk-ai-video` | unknown | 3 | ✅ | [link](https://www.kavel.ai/video/fergie-baby-harlem-walk-ai-video) |
| [Enzo Fernandez Celebration AI](kavel/enzo-fernandez-celebration-ai-video/PROMPTS.md) | `enzo-fernandez-celebration-ai-video` | unknown | 0 | ✅ | [link](https://www.kavel.ai/video/enzo-fernandez-celebration-ai-video) |
| [Earth Zoom Out AI](kavel/earth-zoom-out-ai/PROMPTS.md) | `earth-zoom-out-ai` | unknown | 5 | ✅ | [link](https://www.kavel.ai/video/earth-zoom-out-ai) |
| [Dime Dime Baby AI Dance](kavel/dime-dime-baby-ai-dance/PROMPTS.md) | `dime-dime-baby-ai-dance` | unknown | 3 | ✅ | [link](https://www.kavel.ai/video/dime-dime-baby-ai-dance) |
| [Devil Wears Prada AI](kavel/devil-wears-prada-ai/PROMPTS.md) | `devil-wears-prada-ai` | unknown | 2 | ✅ | [link](https://www.kavel.ai/video/devil-wears-prada-ai) |
| [Day of the Dead AI Video](kavel/day-of-the-dead-ai-video/PROMPTS.md) | `day-of-the-dead-ai-video` | unknown | 5 | ✅ | [link](https://www.kavel.ai/video/day-of-the-dead-ai-video) |
| [Damon Salvatore AI Video](kavel/damon-salvatore-ai-video/PROMPTS.md) | `damon-salvatore-ai-video` | unknown | 3 | ✅ | [link](https://www.kavel.ai/video/damon-salvatore-ai-video) |
| [Crazy Frog AI Video](kavel/crazy-frog-ai-video/PROMPTS.md) | `crazy-frog-ai-video` | unknown | 1 | ✅ | [link](https://www.kavel.ai/video/crazy-frog-ai-video) |
| [Corpse Bride AI](kavel/corpse-bride-ai/PROMPTS.md) | `corpse-bride-ai` | unknown | 5 | ✅ | [link](https://www.kavel.ai/video/corpse-bride-ai) |
| [Coldplay Kiss Cam Generator](kavel/coldplay-kiss-cam-generator/PROMPTS.md) | `coldplay-kiss-cam-generator` | unknown | 2 | ✅ | [link](https://www.kavel.ai/video/coldplay-kiss-cam-generator) |
| [Chinaza Dynamic Filter AI Video](kavel/chinaza-dynamic-filter-ai-video/PROMPTS.md) | `chinaza-dynamic-filter-ai-video` | unknown | 4 | ✅ | [link](https://www.kavel.ai/video/chinaza-dynamic-filter-ai-video) |
| [ChatGPT Millionaire 30 Days AI Video](kavel/chatgpt-millionaire-30-days-ai-video/PROMPTS.md) | `chatgpt-millionaire-30-days-ai-video` | unknown | 3 | ✅ | [link](https://www.kavel.ai/video/chatgpt-millionaire-30-days-ai-video) |
| [Birthday Champagne AI Video](kavel/champagne-pop-birthday-ai-video/PROMPTS.md) | `champagne-pop-birthday-ai-video` | unknown | 3 | ✅ | [link](https://www.kavel.ai/video/champagne-pop-birthday-ai-video) |
| [Ceiling Fan Transition](kavel/ceiling-fan-transition/PROMPTS.md) | `ceiling-fan-transition` | unknown | 7 | ✅ | [link](https://www.kavel.ai/video/ceiling-fan-transition) |
| [Car Jump AI Video](kavel/car-jump-ai-video/PROMPTS.md) | `car-jump-ai-video` | unknown | 7 | ✅ | [link](https://www.kavel.ai/video/car-jump-ai-video) |
| [C-Walk AI Dance](kavel/c-walk-ai-dance/PROMPTS.md) | `c-walk-ai-dance` | unknown | 3 | ✅ | [link](https://www.kavel.ai/video/c-walk-ai-dance) |
| [Burning Bridges AI Video](kavel/burning-bridges-ai-video/PROMPTS.md) | `burning-bridges-ai-video` | unknown | 3 | ✅ | [link](https://www.kavel.ai/video/burning-bridges-ai-video) |
| [Bulin 47 AI Video](kavel/bulin-47-ai-video/PROMPTS.md) | `bulin-47-ai-video` | unknown | 4 | ✅ | [link](https://www.kavel.ai/video/bulin-47-ai-video) |
| [Broccoli Throw Meme AI Video](kavel/broccoli-throw-ai-video/PROMPTS.md) | `broccoli-throw-ai-video` | unknown | 3 | ✅ | [link](https://www.kavel.ai/video/broccoli-throw-ai-video) |
| [Blocus Poursuite AI Video](kavel/blocus-poursuite-ai-video/PROMPTS.md) | `blocus-poursuite-ai-video` | unknown | 3 | ✅ | [link](https://www.kavel.ai/video/blocus-poursuite-ai-video) |
| [Black Friday Video Maker](kavel/black-friday-video-maker/PROMPTS.md) | `black-friday-video-maker` | unknown | 1 | ✅ | [link](https://www.kavel.ai/video/black-friday-video-maker) |
| [Barbie AI Dance](kavel/barbie-ai-dance/PROMPTS.md) | `barbie-ai-dance` | unknown | 3 | ✅ | [link](https://www.kavel.ai/video/barbie-ai-dance) |
| [Bama Bound Trend](kavel/bama-bound-trend/PROMPTS.md) | `bama-bound-trend` | unknown | 3 | ✅ | [link](https://www.kavel.ai/video/bama-bound-trend) |
| [Baile Charme Dance](kavel/baile-charme-dance/PROMPTS.md) | `baile-charme-dance` | unknown | 4 | ✅ | [link](https://www.kavel.ai/video/baile-charme-dance) |
| [Bad Times AI Trend Video](kavel/bad-times-ai-video/PROMPTS.md) | `bad-times-ai-video` | unknown | 4 | ✅ | [link](https://www.kavel.ai/video/bad-times-ai-video) |
| [Baby Dancing AI](kavel/baby-dancing-ai/PROMPTS.md) | `baby-dancing-ai` | unknown | 6 | ✅ | [link](https://www.kavel.ai/video/baby-dancing-ai) |
| [Alors on Danse AI](kavel/alors-on-danse-ai-meme/PROMPTS.md) | `alors-on-danse-ai-meme` | unknown | 5 | ✅ | [link](https://www.kavel.ai/video/alors-on-danse-ai-meme) |
| [Ali G Driving Scene](kavel/ali-g-driving-scene/PROMPTS.md) | `ali-g-driving-scene` | unknown | 3 | ✅ | [link](https://www.kavel.ai/video/ali-g-driving-scene) |
| [Airport Celebrity AI Video](kavel/airport-celebrity-ai-video/PROMPTS.md) | `airport-celebrity-ai-video` | unknown | 1 | ✅ | [link](https://www.kavel.ai/video/airport-celebrity-ai-video) |
| [AI Pet Dance Generator](kavel/ai-pet-dance-generator/PROMPTS.md) | `ai-pet-dance-generator` | unknown | 6 | ✅ | [link](https://www.kavel.ai/video/ai-pet-dance-generator) |
| [AI Mecha Transformation](kavel/ai-mecha-transformation/PROMPTS.md) | `ai-mecha-transformation` | unknown | 7 | ✅ | [link](https://www.kavel.ai/video/ai-mecha-transformation) |
| [AI Dunk Video](kavel/ai-dunk-video/PROMPTS.md) | `ai-dunk-video` | unknown | 1 | ✅ | [link](https://www.kavel.ai/video/ai-dunk-video) |
| [AI Crying Filter](kavel/ai-crying-filter/PROMPTS.md) | `ai-crying-filter` | unknown | 7 | ✅ | [link](https://www.kavel.ai/video/ai-crying-filter) |
| [AI Birthday Video Generator](kavel/ai-birthday-video-generator/PROMPTS.md) | `ai-birthday-video-generator` | unknown | 3 | ✅ | [link](https://www.kavel.ai/video/ai-birthday-video-generator) |
| [AI Arrest Filter](kavel/ai-arrest-filter/PROMPTS.md) | `ai-arrest-filter` | unknown | 7 | ✅ | [link](https://www.kavel.ai/video/ai-arrest-filter) |
| [Abra Kadabra AI Video](kavel/abra-kadabra-ai/PROMPTS.md) | `abra-kadabra-ai` | unknown | 5 | ✅ | [link](https://www.kavel.ai/video/abra-kadabra-ai) |
| [ABCDEFG I Need Money](kavel/abcdefg-i-need-money/PROMPTS.md) | `abcdefg-i-need-money` | unknown | 0 | ✅ | [link](https://www.kavel.ai/video/abcdefg-i-need-money) |
| [A2O LITE NEON Dance AI](kavel/a2o-lite-neon-dance/PROMPTS.md) | `a2o-lite-neon-dance` | unknown | 5 | ✅ | [link](https://www.kavel.ai/video/a2o-lite-neon-dance) |

## Attribution & license

Templates, prompts, and demo media remain copyright of their respective sites and creators:

- MakeViral — https://www.makeviral.ai
- Remake Your Meme — https://remakeyourmeme.com
- Media.io — https://www.media.io
- Kavel — https://www.kavel.ai

This repository is an **inventory / awesome-list** for discovery and research. Re-check each site’s terms before commercial reuse. Example people/pets in demos are described by the sources as AI-generated.

## Disclaimer

Prompts are copied verbatim from public pages — nothing invented. Remake Your Meme pages explicitly say there is no prompt to write; we do not fabricate prompts for those entries. Media.io / Kavel entries without a public prompt are marked accordingly.

---

### kling-4-guide

> 原始仓库：[xianyu110/kling-4-guide](https://github.com/xianyu110/kling-4-guide) · 本总库已去除装饰性徽章并统一排版，提示词内容保留原样。

> **更新说明**：本文写于 2026 年 10 月 6 日（北京时间）。此时 Kling 4.0 完整版**还没有正式上线**，只有轻量版 Kling 4.0 Flash 对少部分付费会员开放了抢先体验。文中凡是标“官方暂未公布”的内容，都会在正式上线后补上。建议先收藏。

快手旗下可灵 AI 在 **2026 年 9 月 28 日**官宣了新一代视频模型 **Kling 4.0（可灵 4.0）**。官方的说法是"10 月正式上线"，但没给具体日期。同一天，轻量版 **Kling 4.0 Flash** 先向海外 Ultra 年付会员、国内**黑金年卡会员**开放了小范围抢先体验。

这篇把目前能确认的信息整理成一篇上手教程，内容包括：它是什么、比 3.0 强在哪、什么时候能用、怎么用、提示词怎么写、多少钱、和 Seedance 2.5 / Veo 3.1 / Sora 怎么比。所有参数都来自可灵官方页面或公开报道，传言和推测会单独标出来。

![Kling 4.0 官方宣传片片头](https://upload.maynor1024.live/file/1791253853997_kling4-promo-title.jpg)

*图：Kling 4.0 官方宣传片片头画面（来源：@Kling_ai 官方 X 账号 2026-09-28 发布的视频，ffmpeg 截帧）*

## 一、Kling 4.0 是什么？

Kling 4.0 是可灵 AI 的第四代视频生成模型，官方把这次升级概括成三个词：**真实、可控、专业**。目前公布的有两个版本：

| 版本 | 定位 | 当前状态（截至 2026-10-06） |
| --- | --- | --- |
| **Kling 4.0** | 完整版，主打画质、长镜头和精细控制 | 官方称"10 月正式上线"，具体日期官方暂未公布 |
| **Kling 4.0 Flash** | 轻量版，"为高频创作打造"，生成快、性价比高 | 9 月 28 日起向 Ultra 年付 / 黑金年卡会员抢先开放 |

需要说明一点：社交平台上有人说"4.0 今天上线了"，比如部分创作者的推广帖。实际情况是，截至发稿只有 Flash 在小范围开放，**完整版还没有面向所有用户上线**。

## 二、Kling 4.0 有哪些新功能？对比 Kling 3.0

下面这些参数都来自可灵官网的 Release Note《Meet All-New Kling 4.0!》和官方博客：

![Kling 4.0 与 Kling 4.0 Flash 官方规格表](https://upload.maynor1024.live/file/1791253851675_kling4-spec-table.jpg)

*图：可灵官网 Release Note 中的 Kling 4.0（左）与 Kling 4.0 Flash（右）规格表（截图时间：2026-10-06）*

| 能力 | Kling 3.0（官方文档） | Kling 4.0（官方公布） |
| --- | --- | --- |
| 单次生成时长 | 3–15 秒 | **3–30 秒**，原生长镜头 |
| 分辨率 | 720p / 1080p / 4K | 720p / 1080p / 4K，另有 **10-bit HDR**（1080p、4K，官方标注"即将上线"） |
| 画幅 | 16:9 / 9:16 / 1:1 | 新增 **21:9 超宽画幅**和 Auto |
| 关键帧 | 首尾帧 | **最多 10 张关键帧** |
| 全能参考（Omni Reference） | 支持 | **单次最多 15 项**：图片 ≤10 张、视频 ≤5 段（总长 ≤30 秒）、主体 ≤7 个（其中视频主体 ≤3 个），另支持音色参考 |
| 音频 | 原生音频 | **双声道立体声**，口型同步更准 |
| 语言 | 中、英、日、韩、西 | 增加葡、德、法、印地语等，并支持北京话、台湾腔、东北话、四川话、粤语，以及美式、英式、印度英语口音 |
| 提示词长度 | — | **最长 8000 tokens** |
| 视频编辑 | — | 最多 5 段输入视频（含 1 段主视频），可局部改表情、动作、机位、风格、背景 |
| 视频续写 | — | 多次续写，**最长 2 分钟**（官方标注"即将上线"） |

简单说，这次升级集中在四个方面：

1. **更长**：单次生成时长从 15 秒翻倍到 30 秒，一次就能讲完一个有起承转合的小片段。
2. **更可控**：10 张关键帧加 15 项参考，角色、产品、机位、节奏都能"钉住"，抽卡次数会少很多。
3. **更专业**：4K、10-bit HDR、21:9、双声道立体声，明显是冲着广告和影视后期去的。
4. **更多语言**：多语种、多方言口音，文字渲染也覆盖了多种语言和 emoji。

**Kling 4.0 Flash 的规格**单独列一下（同样来自官方 Release Note）：支持文生视频、图生视频（首帧）、全能参考；时长 **3–20 秒**；分辨率 **720p**；动态范围 **8-bit SDR**。Flash 是否带音频、每条消耗多少灵感值，**官方暂未公布**。

官方还一并改版了**创作页**：所有输入整合进一个输入框，支持网格 / 列表视图、连续时间线编辑，另外新增了**画布（Canvas）和 Agent**。

## 三、Kling 4.0 什么时候上线？现在能用吗？

**已确认的时间线：**

- **2026-09-28**：可灵官宣 Kling 4.0，称"10 月正式上线"。Kling 4.0 Flash 同日向 Ultra 年付 / 黑金年卡会员开放抢先体验。官方 X 账号 @Kling_ai 同时发布了用 Kling 4.0 制作的短片《THE BEAT》。
- **2026-10-02**：可灵官方发布合作创作者 Johnson Sheng 的体验文章，他称自己使用的是封闭内测版本。
- **2026-10-06（美东时间）**：可灵在纽约 Advertising Week 有一场分享，官方原话是"在 Kling 4.0 发布之前"做一次前瞻。所以**这场活动不是发布会**。

**还不确定的：**

- 完整版的具体上线日期：**官方暂未公布**，只说了"10 月"。
- 4K / 10-bit HDR、2 分钟续写会不会和完整版同一天上线：官方标的是"即将上线"，时间未定。
- API 什么时候开放：可灵开放平台的价格页目前写的是 **"These plans currently don't support Kling 4.0"**（现有套餐暂不支持 Kling 4.0）。

所以，**现在（10 月 6 日）能用上的只有 Flash，而且得是年付最高档会员**。其他用户只能等完整版上线。

## 四、Kling 4.0 怎么用？分步教程

> 说明：完整版还没上线，下面的步骤是按 **Kling 3.x 的现有操作流程**加上官方对 4.0 新版创作页的介绍整理的。标有【基于旧版】的步骤，上线后界面可能会变，我会到时候更新。

**第 1 步：选对入口**

- 国内用户：打开可灵官网 **klingai.com**（创作台地址 klingai.com/app），也可以下载 **可灵AI** App，注册登录即可。
- 海外用户：打开 **kling.ai**，也可以用 Kling AI App。
- 注意：网上有不少域名里带 kling4、kling-4 的第三方网站，**不是可灵官方**。官方 API 目前也不支持 4.0，这类网站号称"能用 Kling 4.0"，背后实际跑的是什么模型很难核实。

![可灵国内版创作台首页](https://upload.maynor1024.live/file/1791253851350_kling4-cn-home-banner.jpg)

*图：可灵国内版创作台首页，顶部横幅写着"Kling 4.0 即将上线！黑金年卡会员现可抢先体验 Flash 版本和全新创作页面"（截图时间：2026-10-06）*

**第 2 步：确认会员权益**

现阶段只有**黑金会员 12 个月（年卡）/ 海外 Ultra 年付**的权益里写了"Kling 4.0 Flash 年卡抢先体验"。月付黑金、其他档位都没有。完整版上线后各档位能不能用、怎么扣费，官方暂未公布。

**第 3 步：进入视频生成，选择模型【基于旧版】**

在左侧栏进入"视频生成"或"Omni"，在模型下拉框里选 Kling 4.0 Flash（有资格的账号才会看到）。3.x 版本里模型切换就在输入框上方。按官方介绍，4.0 新版创作页会把参考图、视频、音频都放进同一个输入框。

**第 4 步：选择生成方式**

- **文生视频**：只写提示词；
- **图生视频**：上传首帧，Flash 支持首帧，完整版还支持首尾帧和多关键帧；
- **全能参考**：上传角色、产品、场景图，或者动作 / 运镜参考视频，再用提示词说明每个素材的用途。

**第 5 步：设置参数【基于旧版】**

时长（Flash 3–20 秒，完整版 3–30 秒）、分辨率（Flash 只有 720p）、画幅（完整版支持 21:9）、是否生成音频。时长越长、分辨率越高，消耗的灵感值越多。具体的 4.0 计费规则官方暂未公布。

**第 6 步：生成、预览、修改**

生成后在时间线上预览，不满意的地方可以用"视频编辑"做局部修改，比如只改表情或背景，其他部分尽量保持不变。按官方介绍，这能减少重新生成的次数。满意后再下载。

## 五、Kling 4.0 提示词怎么写？附 5 个示例

官方说 4.0 能"用导演视角扩写和完善指令"，提示词上限也提到了 8000 tokens。不过想要效果稳定，还是建议按下面这个结构写：

**镜头/运镜 + 主体 + 动作（按时间顺序） + 场景 + 光线/风格 + 声音/台词 + 时长与画幅**

几个小技巧：

1. **按时间分段写**：30 秒的视频，用"0–10 秒 / 10–20 秒 / 20–30 秒"分段描述，比一大段话更容易控制节奏。
2. **台词用引号，标明语言或方言**：4.0 支持方言口音，可以直接写"用四川话说"。
3. **参考素材要写清用途**：比如"图 1 是女主角外观，图 2 是产品，视频 1 只参考运镜"。
4. **画面里的文字写明内容和位置**：4.0 加强了多语言文字生成，写清楚出现什么字、在哪里出现。
5. **先用 Flash 试，满意了再用完整版出片**：Flash 更快更省，适合先测构图和节奏。

**示例 1：长镜头叙事（文生视频）**

```
一镜到底的手持跟拍，30 秒，16:9。0–10 秒：清晨的老城区菜市场，一位穿蓝色围裙的年轻摊主把刚到的青菜码上摊位，笑着和邻摊阿姨打招呼；10–20 秒：镜头跟着她穿过人群去买早点，蒸笼热气升腾；20–30 秒：她回到摊位，第一位顾客走来，镜头缓缓拉远成全景。暖色晨光，纪录片质感。环境音：吆喝声、脚步声、蒸笼开盖声。
```

**示例 2：方言对白（测试口型与方言）**

```
中景，固定机位。成都街边茶馆，两位中年男人坐在竹椅上喝盖碗茶。左边的人放下茶碗，用四川话说："你娃今天咋个又迟到了嘛？"右边的人摆摆手，笑着用四川话回答："莫说了，堵车堵了半个钟头！"表情自然，口型与台词同步。午后自然光，环境音有麻将声和茶碗碰撞声。10 秒。
```

**示例 3：产品广告（全能参考）**

```
参考：图 1 为产品（白色无线耳机），图 2 为模特外观，视频 1 只参考运镜节奏。15 秒，9:16 竖屏。0–5 秒：微距特写耳机充电盒缓缓打开，冷白色轮廓光；5–10 秒：图 2 模特在城市天台戴上耳机，镜头环绕一周；10–15 秒：画面中央出现清晰的白色文字"Hear More"，背景虚化霓虹夜景。保持产品外观与图 1 一致。电子音乐，节奏感强。
```

**示例 4：多关键帧故事（完整版能力，上线后可用）**

```
上传 4 张关键帧：①小女孩在雨中撑伞站在公交站；②一只湿漉漉的小狗躲到她伞下；③她蹲下给小狗擦干；④雨停，彩虹下她牵着小狗离开。按关键帧顺序生成 20 秒连续视频，镜头从远景推到近景再拉回远景，过渡自然，水彩动画风格，柔和钢琴配乐。
```

**示例 5：21:9 电影感大场面（完整版能力）**

```
21:9 超宽画幅，电影质感。黄昏的沙漠峡谷，三名翼装飞行者从悬崖跃下，镜头以 FPV 视角高速跟随穿越狭窄峡谷，随后急速拉升成航拍全景，夕阳逆光，高光与暗部细节丰富。音效：呼啸风声、衣料抖动声，双声道立体声由左至右移动。12 秒。
```

## 六、Kling 4.0 多少钱？价格与灵感值

先说结论：**Kling 4.0 和 Flash 每次生成消耗多少灵感值，官方暂未公布**。目前能确认的只有"哪个会员档位能抢先用"：

![可灵国内版会员页：黑金年卡含 Kling 4.0 Flash 抢先体验](https://upload.maynor1024.live/file/1791253856186_kling4-cn-membership-flash.jpg)

*图：可灵国内版会员页"12 个月"选项，黑金会员权益中写有"Kling 4.0 Flash 年卡抢先体验"（截图时间：2026-10-06，未登录状态，价格以页面实时显示为准）*

| 渠道 | 档位 | 价格（截图当日页面显示） | 每月灵感值 | 4.0 相关权益 |
| --- | --- | --- | --- | --- |
| 国内版 klingai.com | 黑金会员 · 12 个月 | ¥11079/年（划线价 ¥15768） | 26000 | Kling 4.0 Flash 年卡抢先体验 |
| 国内版 | 黄金 / 铂金 / 钻石 · 12 个月 | ¥554 / ¥2234 / ¥5594 每年 | 660 / 3000 / 8000 | 未标注 4.0 |
| 海外版 kling.ai | Ultra · Yearly | $1,429.99/年（划线价 $2,160） | 26000 | Kling 4.0 Flash Annual Early Access |
| 海外版 | Standard / Pro / Premier · Yearly | $79.2 / $293.04 / $728.64 每年 | 660 / 3000 / 8000 | 未标注 4.0 |

**API 方面**：可灵开放平台价格页明确写了现有套餐"暂不支持 Kling 4.0"。现在能调用的最新模型是 Kling 3.0 系列，比如 Kling 3.0 720p 无音频为每秒 0.6 单位，约 $0.084（1 单位 = $0.14）。4.0 的 API 价格和接入时间**官方暂未公布**。

![可灵开放平台 API 价格页：These plans currently don't support Kling 4.0](https://upload.maynor1024.live/file/1791253851368_kling4-api-not-supported.jpg)

*图：可灵开放平台 API 价格页，提示"These plans currently don't support Kling 4.0"（截图时间：2026-10-06）*

## 七、Kling 4.0 vs Seedance 2.5 vs Veo 3.1 vs Sora

下表只列各家官方文档里能查到的内容。Kling 4.0 完整版还没上线，它这一列是**官方公布的规格，不是实测**。

| 项目 | Kling 4.0 | Kling 4.0 Flash | Seedance 2.5（字节） | Veo 3.1（Google） | Sora（OpenAI） |
| --- | --- | --- | --- | --- | --- |
| 状态 | 10 月正式上线（日期未定） | 年付最高档会员抢先体验 | 2026-07-31 发布，已在即梦、豆包等上线 | Gemini API 中为 Preview | App/网页版 2026-04-26 停止服务；API 2026-09-24 关停 |
| 单次时长 | 3–30 秒 | 3–20 秒 | 最长 30 秒，支持多轮延展 | 4 / 6 / 8 秒；可续写，每次 +7 秒，最长 148 秒 | — |
| 分辨率 | 720p / 1080p / 4K（10-bit HDR 即将上线） | 720p（8-bit SDR） | 官方博客未写明 | 720p / 1080p / 4K（1080p、4K 仅 8 秒） | — |
| 参考输入 | 最多 15 项（10 图 / 5 视频 / 7 主体） | 支持全能参考，上限官方暂未公布 | 最多 30 图 + 10 视频 + 10 音频 | 最多 3 张参考图，支持首尾帧 | — |
| 音频 | 双声道立体声，多语种与方言 | 官方暂未公布 | 音视频联合生成 | 原生音频（始终开启） | — |

几点说明：

- **Seedance 2.5** 和 Kling 4.0 单次时长都是 30 秒；参考素材上限 Seedance 更多，Kling 4.0 则多了 10 张关键帧、4K 和 HDR 这些规格。实际效果谁好，要等 Kling 4.0 完整版上线后才能对比。
- **Veo 3.1** 单次最长 8 秒，但支持多次续写，官方文档写明只完整支持英语。
- **Sora** 已经退出：OpenAI 帮助中心写明 Sora 网页和 App 在 2026 年 4 月 26 日停止服务，API 在 9 月 24 日关停，现在没法再用它做对比测试。

## 八、常见问题 FAQ

**Q1：Kling 4.0 什么时候上线？**

官方只说"10 月正式上线"，**具体日期官方暂未公布**。10 月 6 日（美东时间）纽约 Advertising Week 那场分享，官方说法是"在发布之前"，所以不是发布会。上线后我会第一时间更新本文。

**Q2：Kling 4.0 Flash 是什么？和完整版有什么区别？**

Flash 是 4.0 家族里的轻量版，官方定位是"高频创作、生成快、性价比高"。规格比完整版低：时长 3–20 秒（完整版 30 秒），分辨率只有 720p、8-bit SDR（完整版最高 4K、10-bit HDR），支持文生视频、首帧图生视频和全能参考。目前只有 Ultra 年付 / 黑金年卡会员能用。

**Q3：国内怎么用 Kling 4.0？**

可灵是快手旗下的国产产品，国内直接用官方的 **klingai.com** 或 **可灵AI App** 就行，注册登录即可。现在想用 Flash，需要开通黑金会员 12 个月（页面显示 ¥11079/年）。完整版 10 月上线后，其他档位能不能用、怎么扣费，以官方公告为准。

**Q4：Kling 4.0 免费吗？**

官方暂未公布 4.0 有没有免费额度。可灵会员页上有"每日赠送灵感值"一类的权益，但 4.0 能不能用这些赠送额度生成、每条扣多少，目前都没有说明，以上线后的官方公告为准。

**Q5：Kling 4.0 有 API 吗？**

暂时没有。可灵开放平台价格页写明现有套餐不支持 Kling 4.0，API 开放时间官方暂未公布。

**Q6：网上那些 "Kling 4.0 在线免费用" 的网站靠谱吗？**

这些不是官方站点。官方 API 都还没开放 4.0，第三方站点背后实际用的是什么模型无法核实，付费前要谨慎。

## 体验入口

用可灵做视频，最花时间的往往是写分镜和提示词。30 秒长镜头、10 张关键帧、15 项参考，想得越清楚，抽卡次数越少。这一步可以先交给大模型：

- **[TryAllAPI](https://tryallapi.com)**：OpenAI 兼容的多模型 API 聚合，一个 Key 就能用 Fable 5.2.1 等主流大模型。baseURL 填 `https://tryallapi.com/v1`，可以接入脚本或工具，批量生成分镜脚本和中英文提示词；
- **[TryGPT](https://trygpt.asia)**：网页版 GPT / Gemini / Grok，不用折腾环境。先在这里把故事、分镜、台词和提示词打磨好，再到可灵里出片。

（说明：两者都是文本类大模型工具，用来辅助写提示词和脚本，**不提供 Kling 视频生成**。）

![TryAllAPI 首页](https://upload.maynor1024.live/file/1791092118965_site-tryallapi-home.jpg)

*图：TryAllAPI 首页（截图时间：2026-10-04）*

![TryGPT 首页登录页](https://upload.maynor1024.live/file/1791092120317_site-trygpt-home.jpg)

*图：TryGPT 首页登录页（截图时间：2026-10-04）*

觉得有用的话点个赞、收藏。Kling 4.0 正式上线后，我会补上实测和计费细节。

## 参考来源

- 可灵 AI 官方博客：Introducing Kling 4.0 — https://klingai.com/blog/kling40-kling-visual-realism-creative-control-introducing-storytelling
- Kling AI Release Notes：Meet All-New Kling 4.0! — https://kling.ai/release-note/release-notes/Kling_4
- @Kling_ai 官宣帖（2026-09-28）— https://x.com/Kling_ai/status/2104596718067257458
- @Kling_ai《THE BEAT》短片（2026-09-28）— https://x.com/Kling_ai/status/2104586933473247280
- @Kling_ai Advertising Week New York 预告（2026-10-04）— https://x.com/Kling_ai/status/2106580068499939470
- 可灵国内版创作台 — https://klingai.com/app/
- 可灵国内版会员页 — https://klingai.com/app/membership/membership-plan
- Kling AI 海外版会员页 — https://kling.ai/app/membership/membership-plan
- 可灵开放平台 API 价格页 — https://kling.ai/dev/pricing
- Kling VIDEO 3.0 Model Guide — https://kling.ai/quickstart/klingai-video-3-model-user-guide
- Kling API Video Capability Map — https://kling.ai/document-api/guides/capability-map/video.md
- 华尔街见闻：快手可灵发布Kling 4.0：最长生成30秒，加速追赶字节Seedance — https://wallstreetcn.com/articles/3782675
- 智通财经（同花顺转载）：可灵AI将于10月推出全新Kling 4.0 — https://news.10jqka.com.cn/20260929/c680344955.shtml
- 格隆汇：快手可灵4.0将于10月正式上线 — https://www.gelonghui.com/live/2692486
- 北京号：随身拥有"全能剧组"！可灵4.0即将上线 — https://peking.bjd.com.cn/content/s6abc71c8e4b0e42f8f01026b.html
- Unhindered：Kling 4.0 release date, 4K HDR, Omni Reference — https://unhindered.ai/news/kling-4-0-announced-october-4k-hdr-omni-reference
- OrcaRouter（第三方）：Kling 4.0 Release Date — https://www.orcarouter.ai/blog/kling-4-0-release-date
- ByteDance Seed：Introducing Seedance 2.5 — https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5
- Google AI for Developers：Generate videos with Veo 3.1 in Gemini API — https://ai.google.dev/gemini-api/docs/veo
- OpenAI 帮助中心：What to know about the Sora discontinuation — https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation
- BBC：OpenAI closes Sora video-making app — https://www.bbc.com/news/articles/c3w3e467ewqo

---

### ecommerce-video-skills

> 原始仓库：[xianyu110/ecommerce-video-skills](https://github.com/xianyu110/ecommerce-video-skills) · 本总库已去除装饰性徽章并统一排版，提示词内容保留原样。

<div align="center">

**One product photo → a ready-to-post 9:16 ecommerce video. 13 Agent Skills for hooks, viral remake, storyboards, edge-tts voice-over and a local ffmpeg render — no API key.**<br>
**13 个电商短视频 Agent Skills · 一张商品图 → 带配音、字幕、BGM 的 9:16 带货视频**<br>
**13 Agent Skills for ecommerce short videos — 抖音 · TikTok Shop · 视频号 · 小红书 · 淘宝主图视频 · Amazon**

[Website](https://video-skills.momoai.asia/) · [中文](#-中文) · [English](#-english) · [效果 Demo](#-效果--demo) · [Skills](#-skills--技能列表) · [Related](#-related--相关链接)

<br>

<img src="https://upload.maynor1024.live/file/1791169827501_evs-one-photo-demo.gif" width="300" alt="ecommerce-video-skills demo: one product photo rendered into a 15s 9:16 video by scripts/assemble.py">

<sub>👆 输入只有<b>一张</b>手机随手拍的商品图；配音、字幕花字、转场、BGM 全由 <code>scripts/assemble.py</code> 本地渲染（14.6 秒，1080×1920，无需 API Key）· <a href="https://upload.maynor1024.live/file/1791169831745_evs-one-photo-demo-9x16.mp4">下载 MP4</a><br>
👆 Input: <b>one</b> phone photo. Voice-over, captions, transitions and BGM rendered locally by <code>scripts/assemble.py</code> — no API key.</sub>

<img src="https://upload.maynor1024.live/file/1791169828136_evs-one-photo-to-video.jpg" width="860" alt="one product photo in, 15-second 9:16 video out">

```bash
npx skills add xianyu110/ecommerce-video-skills
```

</div>

---

## 🇨🇳 中文

把「写脚本 → 找钩子 → 分镜 → 图生视频 → 配音 → 字幕花字 → 剪辑 → 导出 → 封面」拆成 **13 个可单独安装的 Agent Skill**。丢几张商品图给 Claude Code / Codex / Cursor，它会写钩子和分镜、出多模型镜头提示词，并且**真的在本地把视频剪出来**。

> 💡 怎么区分同名项目：本仓库的成片步骤是**本地 Python + ffmpeg 渲染**（edge-tts 配音免 Key），**不需要任何 API Key、不依赖云端视频服务**；图生视频模型只是可选项。<br>
> Not to be confused with other repos of the same name (e.g. `iart-ai/ecommerce-video-skills`): this one renders the final video **locally with ffmpeg — no API key, no cloud service required**.

**和一堆提示词的区别：**

- 🎬 **爆款拆解复刻**：丢链接或转写 → 拆 5-beat 结构 → 换成你的商品 → 直接出 storyboard.json
- 🎞 **能跑的流水线**：`storyboard.json` → edge-tts 逐句配音 → Ken Burns 镜头 → xfade 转场 → ASS 字幕/花字 → BGM 自动闪避 → 两遍响度标准化（≈ -14 LUFS）→ MP4 + SRT。纯 Python + ffmpeg，无需剪辑软件、无需 API Key。
- 🔒 **商品一致性锁**：图生视频提示词第一步先锁定形状/颜色/Logo，减少「视频很酷但商品变了」。
- 🧠 **模型中立**：同一份分镜适配 Seedance / 可灵 / Veo / Runway / 海螺 / 万相 …；**不编造任何模型的价格或参数**，每个镜头都有本地 Ken Burns 兜底。
- 📐 **平台规格 + 安全区**：抖音 / TikTok Shop / 视频号 / 小红书 / 淘宝主图视频 / Amazon 一键导出，字幕自动避开底部商品卡和右侧按钮。
- 🌏 **出海友好**：同一份 storyboard 加 `line_en` 等字段，`--lang en` 直接渲染英文版（东南亚、日韩、拉美音色已列好）。
- ⚖️ **合规意识**：钩子/评测模板内置广告法绝对化用语检查、「只写测过的数据」、公平对比规则。

### 📦 安装

```bash
npx skills add xianyu110/ecommerce-video-skills          # 一行安装（skills CLI）
```

手动安装：

```bash
git clone https://github.com/xianyu110/ecommerce-video-skills.git && cd ecommerce-video-skills
mkdir -p ~/.claude/skills && cp -r skills/* ~/.claude/skills/     # Claude Code（或项目内 .claude/skills/）
mkdir -p ~/.codex/skills  && cp -r skills/* ~/.codex/skills/      # Codex
mkdir -p .cursor/skills   && cp -r skills/* .cursor/skills/       # Cursor（项目内）
pip install -r requirements.txt                                    # pillow numpy edge-tts；另需 ffmpeg（含 libass）
```

每个 skill 文件夹自带所需脚本，互不依赖，只复制需要的即可。

### ⚡ 30 秒跑通示例

```bash
python scripts/assemble.py examples/aura-bottle/storyboard.json -o out/aura.mp4                    # 中文版
python scripts/assemble.py examples/aura-bottle/storyboard.json --lang en --voice en-US-AndrewNeural -o out/aura-en.mp4 --build build/en
python scripts/export_platform.py out/aura.mp4 --platform douyin tiktok-shop channels xiaohongshu taobao-main amazon
python scripts/cover_ab.py out/aura.mp4 --images build/still00.png build/still03.png --titles "冰水撑不到中午？|早上的冰，晚上还在"
```

### 🚀 对 agent 这样说

```text
用 viral-remake 拆这条抖音爆款，换成我的保温杯复刻一条 15 秒分镜
用 hook-3s-script 给这个保温杯写 8 个前三秒开场，标出推荐 Top 3
用 selling-point-storyboard 按 ./photos 里的图做一条 15 秒抖音分镜，并输出 storyboard.json
用 ffmpeg-auto-assemble 把 storyboard.json 渲染成片，然后导出抖音和小红书版本
把这条视频本地化成美国英语和印尼语版本（multilingual-dubbing）
这是 3 小时直播录像和字幕，帮我切 8 条 30 秒高光（live-stream-clips）
```

### 🧭 流水线

```text
商品图 ──► hook-3s-script ──► selling-point-storyboard ──► storyboard.json
  │              ▲                        │
  │              └── viral-remake（爆款链接/转写 → 拆 5-beat → 复刻分镜）
  └► image-to-video-shots ◄── multi-model-shot-prompts（可选：任意视频模型出镜头）
                                      ▼
   ai-voiceover-edge-tts ─► subtitles-and-text-effects ─► ffmpeg-auto-assemble ─► MP4 + SRT
                                                                 │
     platform-spec-export ◄──────────────────────────────────────┤
     cover-title-ab ◄────────────────────────────────────────────┤
     multilingual-dubbing（--lang en / id / th …）◄──────────────┘
   直播录像 ─► live-stream-clips ─► 9:16 切片      开箱/评测 ─► unboxing-comparison-review
```

---

## 🎞 效果 / Demo

**多图示例**：6 张商品图 → 17 秒成片（`examples/aura-bottle`）：

<img src="https://upload.maynor1024.live/file/1791117575952_evs-aura-demo.gif" width="300" alt="17s 9:16 product video rendered from 6 images by scripts/assemble.py">

| 中文成片（帧） | English version (frames) |
|---|---|
| <img src="https://upload.maynor1024.live/file/1791117345401_evs-aura-gallery.jpg" width="420" alt="zh frames"> | <img src="https://upload.maynor1024.live/file/1791117349101_evs-aura-gallery-en.jpg" width="420" alt="en frames"> |
| [▶ MP4 中文](https://upload.maynor1024.live/file/1791117346796_evs-aura-bottle-9x16-zh.mp4) · 仓库内 [docs/media/aura-bottle-9x16.mp4](docs/media/aura-bottle-9x16.mp4) | [▶ MP4 English](https://upload.maynor1024.live/file/1791117344714_evs-aura-bottle-9x16-en.mp4) |

**封面 A/B**（`cover-title-ab`，用干净底图 + 3 种标题/版式）：

<img src="https://upload.maynor1024.live/file/1791209582741_ab_sheet.jpg" width="640" alt="cover A/B sheet">

> 规格：1080×1920 · 30fps · H.264 + AAC · ≈ -14 LUFS · 17.0 秒 · 配音 edge-tts `zh-CN-YunxiNeural` / `en-US-AndrewNeural` · BGM 由 `make_bgm.py` 实时合成（免版权）。<br>
> 商品「AURA」是 [ecommerce-image-skills](https://github.com/xianyu110/ecommerce-image-skills) 用 AI 生成的虚构商品，「24h 保冰」等卖点仅作演示。

---

## 🧩 Skills / 技能列表

| Skill | 中文说明 | 脚本 |
|---|---|---|
| [`image-to-video-shots`](skills/image-to-video-shots/SKILL.md) | **主图转视频**：商品图 → 图生视频镜头提示词（运镜/动作/约束）+ 商品一致性锁 + 本地 Ken Burns 兜底 | assemble.py |
| [`viral-remake`](skills/viral-remake/SKILL.md) | **爆款拆解复刻**：链接/转写 → 8 维拆解 + 5-beat → 3 个复刻角度 → 可渲染 storyboard.json | — |
| [`hook-3s-script`](skills/hook-3s-script/SKILL.md) | **3 秒钩子脚本**：9 种钩子类型 + 2026 高完播角度，一次出 6–10 版（台词+画面+花字），广告法自检 | — |
| [`selling-point-storyboard`](skills/selling-point-storyboard/SKILL.md) | **卖点分镜表**：15/30/60 秒结构公式，一镜一信息，直接输出可渲染的 storyboard.json | — |
| [`multi-model-shot-prompts`](skills/multi-model-shot-prompts/SKILL.md) | **多模型镜头提示词适配**：通用骨架 + 运镜词表 + 文生/首帧/首尾帧写法，不编造价格/参数 | — |
| [`ai-voiceover-edge-tts`](skills/ai-voiceover-edge-tts/SKILL.md) | **AI 口播配音**：edge-tts 逐句合成、去静音、时长统计、缓存；口播稿改写规则与音色推荐 | tts_edge.py |
| [`subtitles-and-text-effects`](skills/subtitles-and-text-effects/SKILL.md) | **字幕与花字**：ASS 四种样式（字幕/弹出花字/贴纸/CTA）、关键词高亮、安全区 | make_subs.py |
| [`ffmpeg-auto-assemble`](skills/ffmpeg-auto-assemble/SKILL.md) | **ffmpeg 自动拼接成片**：一条命令出片（配音、转场、字幕、BGM 闪避、响度标准化） | assemble.py 等 5 个 |
| [`platform-spec-export`](skills/platform-spec-export/SKILL.md) | **TikTok Shop / 抖音 / 视频号规格导出**：9:16 / 3:4 / 1:1 / 16:9，模糊填充或裁切，安全区预览 | export_platform.py |
| [`live-stream-clips`](skills/live-stream-clips/SKILL.md) | **直播切片**：时间戳 / 字幕关键词 / 停顿提议三种选段，批量导出竖屏切片 | live_clip.py |
| [`unboxing-comparison-review`](skills/unboxing-comparison-review/SKILL.md) | **开箱 / 对比评测模板**：结构、拍摄清单、公平对比规则、storyboard 示例 | make_cards.py |
| [`multilingual-dubbing`](skills/multilingual-dubbing/SKILL.md) | **多语言本地化配音**：本地化改写 + 各市场音色 + `--lang` 一键渲染多语言版本 | assemble.py |
| [`cover-title-ab`](skills/cover-title-ab/SKILL.md) | **封面与标题 A/B**：自动挑清晰帧/干净底图 + 多标题版式，对比图与测试记录表 | cover_ab.py |

---

## 🔑 需要模型 / API 吗？

不需要。这些 skill 在任何能读 `SKILL.md` 的 agent 里都能用，本地剪辑脚本**不需要任何 API Key**；只有在你想用图生视频模型生成镜头时才需要对应模型的账号。第三方模型/接口入口见文末 [Related](#-related--相关链接)。

---

## 👭 姊妹仓库 / Sister repo

- **[ecommerce-image-skills](https://github.com/xianyu110/ecommerce-image-skills)** —— 12 个电商出图 Skill（白底主图、场景图、卖点图、A+、小红书封面、详情长图…）。**先出图，再用本仓库把图变成视频**：本仓库示例视频的素材就来自它。
- **[gptimage2.asia](https://gptimage2.asia/?utm_source=github&utm_medium=readme&utm_campaign=ecommerce-video-skills)** —— 在线使用 GPT Image 2.5，无需 API Key，快速做出视频要用的商品图 / run GPT Image 2.5 online.

## 🤝 Contributing

详见 [CONTRIBUTING.md](CONTRIBUTING.md)。欢迎 PR：新的平台规格（附官方链接）、更好的钩子/分镜模板、更多脚本。请保持每个 skill 自包含（`skills/<name>/SKILL.md` + `scripts/`）；修改 `scripts/` 后运行 `python tools/sync_scripts.py` 同步到各 skill。

## 📜 致谢与许可

MIT © xianyu110。内容为原创编写；参考项目（MoneyPrinterTurbo · MIT、shuohao-skills · Apache-2.0、reelbench-skills · Apache-2.0、ffmpeg-skill · MIT 等）只借鉴了结构思路，未复制文本或代码，详见 [docs/credits.md](docs/credits.md)。edge-tts 为 LGPL-3.0 依赖；FFmpeg 由用户自行安装。平台规则经常变化，上传前请以各平台官方说明为准。

---

## 🇺🇸 English

Thirteen installable Agent Skills that take an ecommerce product from **a few photos to a finished 9:16 short video** — hooks, storyboards, model-agnostic image-to-video prompts, free edge-tts voice-over, styled subtitles, **a working local ffmpeg render pipeline**, platform exports (TikTok Shop, Douyin, WeChat Channels, Xiaohongshu, Taobao, Amazon), live-stream clipping, unboxing/comparison templates, multilingual dubbing and cover/title A/B tests. Chinese-first, English included.

```bash
npx skills add xianyu110/ecommerce-video-skills        # or: /plugin marketplace add xianyu110/ecommerce-video-skills
pip install -r requirements.txt                          # + ffmpeg with libass
python scripts/assemble.py examples/aura-bottle/storyboard.json --lang en --voice en-US-AndrewNeural -o out/aura-en.mp4
```

- **Viral remake**: paste a Douyin/TikTok link or transcript → 5-beat breakdown → map to your product → `storyboard.json` ready to render.
- **Real pipeline, no API key**: storyboard.json → per-line edge-tts → Ken Burns shots → xfade → ASS captions & pop-up titles → ducked BGM → two-pass loudnorm (≈ -14 LUFS) → MP4 + SRT.
- **Model-agnostic prompts**: one shot list adapted for any image-to-video model, with a product-identity lock and a local fallback for every shot. No invented prices or model limits.
- **Localisation**: add `line_en` / `sub_en` / `title_en` fields and render with `--lang en`; voices listed for US/UK/SEA/JP/KR/LATAM.
- Skills: `viral-remake` · `image-to-video-shots` · `hook-3s-script` · `selling-point-storyboard` · `multi-model-shot-prompts` · `ai-voiceover-edge-tts` · `subtitles-and-text-effects` · `ffmpeg-auto-assemble` · `platform-spec-export` · `live-stream-clips` · `unboxing-comparison-review` · `multilingual-dubbing` · `cover-title-ab` (see the table above).
- No API key needed for the render. Third-party model/API options are listed under [Related](#-related--相关链接).
- Need product images first? `https://gptimage2.asia/` runs GPT Image 2.5 in the browser.
- Images first? See the sister repo **[ecommerce-image-skills](https://github.com/xianyu110/ecommerce-image-skills)**.

---

## 🔗 Related / 相关链接

> 以下为第三方服务，**与本项目无隶属关系**；标注「推广链接」的为作者的邀请/返利链接。本仓库的脚本不依赖其中任何一个。<br>
> Third-party services, not affiliated with this project. Links marked *referral* are the author's affiliate links. Nothing in this repo requires them.

- [claude-opus.top](https://claude-opus.top/) — Claude 国内镜像站，可把 SKILL.md 粘进对话按步骤出脚本、分镜和提示词 / Claude mirror for mainland China.
- [tryallapi.com](https://tryallapi.com/register?aff=5A6A)（推广链接 / *referral*）— 一站式 OpenAI 兼容 API（视频 / 图像 / 大模型）；需要在脚本里调模型时可设 `OPENAI_BASE_URL=https://tryallapi.com/v1`（任何 OpenAI 兼容网关均可）。

## 🔗 友情链接 / Friends

- [LINUX DO](https://linux.do) — 新的理想型社区 / A new ideal community

## ⭐ Star History

---

<div align="center">

我是 MaynorAI 团队，分享 AI 编程、AI SaaS 工具出海、一人团队搭建经验。

</div>

---

