![TTML 修改](assets/banner.svg)

<p align="center">
  <a href="https://zjbenjamin.github.io/ttml-xiu-gai/"><img alt="GitHub Pages 在线" src="https://img.shields.io/badge/GitHub_Pages-在线-2ea44f?style=for-the-badge&logo=github&logoColor=white"></a>
  <a href="https://developed-fuchsia-a8puvuns.edgeone.dev/"><img alt="EdgeOne 在线" src="https://img.shields.io/badge/EdgeOne-在线-1f6feb?style=for-the-badge"></a>
  <a href="https://github.com/zjbenjamin/ttml-xiu-gai/commits/main"><img alt="Last Commit" src="https://img.shields.io/github/last-commit/zjbenjamin/ttml-xiu-gai?style=for-the-badge"></a>
  <a href="https://github.com/zjbenjamin/ttml-xiu-gai/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/zjbenjamin/ttml-xiu-gai?style=for-the-badge"></a>
  <a href="https://github.com/zjbenjamin/ttml-xiu-gai"><img alt="Repo Size" src="https://img.shields.io/github/repo-size/zjbenjamin/ttml-xiu-gai?style=for-the-badge"></a>
</p>

# TTML 修改

在线处理 TTML 同步歌词的工具：去拼音、音译 / 原文 / 翻译三行对照、日语罗马音注音、韩语等多语言注音、中国方言注音、自动翻译、AI 歌词对轴，还能把处理好的歌词直接嵌回 MP3 / FLAC，不用再走 Lyricify。界面为 CSS 液态玻璃，深色 / 浅色都适配。

## 在线使用

<p align="center">
  <a href="https://zjbenjamin.github.io/ttml-xiu-gai/"><img alt="GitHub Pages 在线使用" src="https://img.shields.io/badge/GitHub_Pages-在线使用-2ea44f?style=for-the-badge&logo=github&logoColor=white"></a>
  <a href="https://developed-fuchsia-a8puvuns.edgeone.dev/"><img alt="EdgeOne 在线使用" src="https://img.shields.io/badge/EdgeOne-在线使用-1f6feb?style=for-the-badge&logo=tencentqq&logoColor=white"></a>
  <a href="https://github.com/zjbenjamin/ttml-xiu-gai/releases/latest"><img alt="下载最新版" src="https://img.shields.io/badge/Release-下载最新版-8957e5?style=for-the-badge&logo=github&logoColor=white"></a>
</p>

打开就能用，不用安装，不上传文件到服务器，所有处理都在浏览器本地完成。

## 能做什么

- **成分管理**：字上拼音、整行音译、翻译、背景人声四个成分各有暂时开关（关掉预览 / 导出不带、数据保留、再开恢复），一键预设整组切开关；注音和翻译不用先清空，点击即可覆盖新的
- **三行对照**：每行音译、原文、翻译对照显示和编辑，改了就进导出；支持 Apple Music 官方格式文件头的罗马音（transliterations）和翻译（translations），按行号自动对齐
- **自动翻译**：外文行自动译成中文，译文按歌词语感润色，背景歌词也翻且不带整行外层括号；默认免费，也能填自己的大模型 Key（DeepSeek、MiMo、Kimi、混元、通义千问、OpenAI、Google Gemini 及兼容接口），每家带档位快捷钮（Flash / Plus / Max、Pro 等）；连接成功后可把整份大模型配置加密保存到本机浏览器，下次打开用解锁密码恢复
- **点击覆盖**：已有注音 / 翻译时直接点「覆盖新注音」「覆盖新翻译」或一键覆盖两者；新内容生成校验成功后才替换旧的，失败或停止时旧版保留，覆盖后可撤销
- **注音 / 音译**：点「生成全部音译 / 注音」才分析添加（载入、导出不自动补），按正文逐字时间轴把相邻字排编成词组，内部按词组理解读音，写回时拆到正文分段一一对齐；导出严格按 Apple Music 格式写文件头 transliterations（ja-Latn、逐段带时间与正文分段完全一致），支持光锥音乐等播放器的词上注音显示；日语音译就是日语发音，汉字按日语读音转写、绝不用中文拼音凑，文件自带音译混入拼音的日行会标「音译疑似拼音」并可一键重新生成纠正；粤语按粤拼 Jyutping 生成，声调数字默认取消勾选、默认不带数字；闽南语/台语、客家话、吴语、四川话、湘语、赣语、晋语、东北话等中国方言可自动识别或手动选择，特征不足时提示手动选，不默认普通话拼音；韩语、俄语、乌克兰语、希腊语、阿拉伯语、希伯来语、泰语、印地语等也可自动识别。所有语言逐词分词并与正文分段一一对齐。相同行和词组会缓存复用，生成更快
- **歌曲对轴**：加上 MP3 / FLAC 等歌曲文件，边听边对轴，播放器按 Apple Music 歌词板实时高亮，支持沉浸竖屏
- **AI 歌词对轴**：加了歌曲文件后可用，音频在本地分析人声段（不上传），共用翻译区的大模型设置逐行匹配演唱时间，校验后写回整行与逐字时间，可撤销
- **歌词板实时渲染**：编辑、开关、覆盖、生成任何改动立即刷新；每行带状态片查看有 / 无译文、有注音 / 无音译，对唱声部有标签与颜色区分，背景歌词单独成行显示
- **直接嵌入**：处理完的 TTML 可以直接写进 MP3 / FLAC 并下载，原文件不变
- **导入识别**：加歌后自动读文件里嵌的封面、歌名、艺人、专辑和内嵌歌词，内嵌歌词能一键载入编辑

## 工作流程

![工作流程](assets/workflow.svg)

1. **载入歌词**：把 `.ttml` 文件拖进来，或点「选择 TTML 文件」、从剪贴板粘贴；需要对轴或直嵌再加歌曲文件
2. **成分管理**：每个成分可暂时开关；需要新注音或新翻译时直接点击覆盖，不用先清空
3. **三行对照编辑**：每行音译、原文、翻译对照着改，播放器预览实时同步
4. **导出 / 直嵌**：下载处理好的 TTML，或把歌词直接写进 MP3 / FLAC 下载

## 支持的格式

歌词文件：

| 格式 | 说明 |
| --- | --- |
| TTML（.ttml / .xml） | Apple Music / Lyricify 风格，含逐字时间、翻译与罗马音 |
| 剪贴板粘贴 | 直接粘 TTML 代码载入 |
| 内嵌歌词 | 歌曲文件里嵌的完整 TTML、带时间戳歌词、纯文本歌词，一键载入编辑 |

音频文件：

| 格式 | 对轴 | 直接嵌入 |
| --- | --- | --- |
| MP3 | 支持 | 支持（ID3v2 USLT + TTML） |
| FLAC | 支持 | 支持（LYRICS + TTML 注释） |
| M4A / WAV / OGG / AAC | 支持 | 暂不支持，下载 TTML 后用 Lyricify 嵌 |

## 怎么用

1. 把 `.ttml` 文件拖进来，或点「选择 TTML 文件」、从剪贴板粘贴
2. 需要对轴或直嵌的话，再加一个歌曲文件（mp3、m4a、flac、wav、ogg、aac）
3. 在成分管理里选要去什么，逐行改音译、原文、翻译
4. 点底部下载，拿到处理好的 TTML；或直接嵌进歌曲文件下载

## 常见问题

- **翻译点了没反应？** 免费翻译是浏览器直接请求翻译服务，国内网络下可能被拦或额度用完；可以填自己的大模型 Key 走大模型翻译，或换个网络再试。
- **日文歌词的音译出不来？** 音译要主动点「生成全部音译 / 注音」才会添加；带汉字较多的行需要联网转写或大模型；如果文件里自带罗马音（Apple Music 官方格式），工具会直接用文件里的，不用再生成。
- **注音在播放器里不显示？** 注音显示要求文件头 transliterations 逐段带时间、与正文分段对齐；整行纯文本音译或行尾整行 x-roman 显示不了词上注音。在工具里重新生成音译后导出，即为逐段注音格式。
- **想换一版注音或翻译怎么办？** 直接点「覆盖新注音」或「覆盖新翻译」；新内容生成成功后才覆盖旧的，失败时旧版还在。想导出时不带某项，用成分开关关掉即可。
- **处理好的歌词能直接放进歌曲文件吗？** MP3 和 FLAC 可以，点「把处理后的 TTML 直接嵌入歌曲并下载」；M4A / WAV 暂不支持，下载 TTML 后用 Lyricify 嵌。
- **我的歌词文件会上传吗？** 不会，所有解析和处理都在浏览器本地完成，文件不离开你的设备。
- **为什么有的行没有音译？** 有些行本身就没有音译数据，可以在编辑区手动补。

## 更新日志

- 2026-12-12：整体改成 CSS 液态玻璃 UI；注音生成提速并补齐覆盖率，日语注音全链路防拼音；新增粤语粤拼识别；所有注音 / 翻译清空入口改为点击覆盖新的；大模型配置可加密保存到本机浏览器；注音按正文分段一一对齐导出，兼容光锥音乐逐段注音显示，合并注音可一键修复；多语言与中国方言自动识别、逐词分词，粤拼声调数字默认取消勾选；注音自动分词逐词对齐，创作者信息与标题行不参与注音；导入歌曲自动识别元数据与内嵌 TTML，歌曲导入后立即缓存避免对轴读取失效；注音容错重试与部分成功保留，内嵌歌词自动载入，V1/V2 对唱左右分开，歌词板移到逐行编辑上方；全语言注音词边界与光锥兼容导出修复

- 2026-12-11：日语音译按日语发音生成（汉字按日语读音、禁止中文拼音），拼音混入检测与纠正（含僕→pū 这类同形案例）

- 2026-12-11：注音 / 音译按逐字时间轴词组排编，主动点击才生成；成分管理拆分暂时开关与清除数据；歌词板实时渲染，带翻译 / 音译状态片、对唱声部与背景歌词显示
- 2026-12-11：翻译初始化（清空，含背景歌词译文）、AI 歌词对轴（共用大模型设置）、大模型档位快捷钮，新增 Google Gemini
- 2026-12-10：日语罗马音注音支持（文件头 transliterations 逐段对齐）、UI 精修、GitHub 图标修复

- 2026-12-09：支持 Apple Music 官方格式文件头的罗马音与翻译，按行号自动对齐三行；GitHub Pages 上线
- 2026-12-09：导入歌曲自动识别封面、元数据与内嵌歌词；识别卡片改为横向滚动
- 2026-12-09：成分管理、自动翻译、歌曲直嵌 MP3 / FLAC
- 2026-12-08：TTML 修改上线，去拼音

## 说明

- 字体全站使用 MiSans
- 歌词文件只在本地解析，不上传
- 大模型 Key 默认只留在当前页面；如主动选择加密保存，整份配置只以密文存在本机浏览器，刷新后需解锁恢复，不同站点和浏览器不共用

## 运营者

<p align="center">
  <a href="mailto:rockdev2003@gmail.com"><img alt="邮箱" src="https://img.shields.io/badge/邮箱-rockdev2003%40gmail.com-d14836?style=for-the-badge&logo=gmail&logoColor=white"></a>
  <a href="https://weibo.com/u/3649199135"><img alt="微博" src="https://img.shields.io/badge/微博-ROCK_Zhejiang-e6162d?style=for-the-badge&logo=sinaweibo&logoColor=white"></a>
  <a href="https://163cn.tv/bmP5ABNm"><img alt="网易云音乐" src="https://img.shields.io/badge/网易云-浙裡本傑-c20c0c?style=for-the-badge&logo=neteasecloudmusic&logoColor=white"></a>
  <a href="https://v.douyin.com/sky3pD3m8B4/"><img alt="抖音" src="https://img.shields.io/badge/抖音-BBB--AC-000000?style=for-the-badge&logo=tiktok&logoColor=white"></a>
  <a href="https://x.com/TheRock_Dev"><img alt="X" src="https://img.shields.io/badge/X-TheRock__Dev-000000?style=for-the-badge&logo=x&logoColor=white"></a>
  <a href="https://t.me/ttmlxiugai"><img alt="Telegram" src="https://img.shields.io/badge/Telegram-ttmlxiugai-26A5E4?style=for-the-badge&logo=telegram&logoColor=white"></a>
</p>
