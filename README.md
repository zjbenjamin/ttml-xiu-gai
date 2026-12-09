![TTML 修改](assets/banner.svg)

[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-在线-brightgreen)](https://zjbenjamin.github.io/ttml-xiu-gai/) [![EdgeOne](https://img.shields.io/badge/EdgeOne-在线-blue)](https://developed-fuchsia-a8puvuns.edgeone.dev/) [![Last Commit](https://img.shields.io/github/last-commit/zjbenjamin/ttml-xiu-gai)](https://github.com/zjbenjamin/ttml-xiu-gai/commits/main) [![Repo Size](https://img.shields.io/github/repo-size/zjbenjamin/ttml-xiu-gai)](https://github.com/zjbenjamin/ttml-xiu-gai)

# TTML 修改

在线处理 TTML 同步歌词的工具：去拼音、音译 / 原文 / 翻译三行对照、自动翻译、歌曲对轴，还能把处理好的歌词直接嵌回 MP3 / FLAC，不用再走 Lyricify。

## 在线使用

- GitHub Pages：https://zjbenjamin.github.io/ttml-xiu-gai/
- EdgeOne：https://developed-fuchsia-a8puvuns.edgeone.dev/

打开就能用，不用安装，不上传文件到服务器，所有处理都在浏览器本地完成。

## 能做什么

- **成分管理**：字上拼音、整行音译、翻译、背景人声，四个成分分别去除或保留，一键预设整组切换
- **三行对照**：每行音译、原文、翻译对照显示和编辑，改了就进导出；支持 Apple Music 官方格式文件头的罗马音（transliterations）和翻译（translations），按行号自动对齐
- **自动翻译**：外文行自动译成中文，译文按歌词语感润色；默认免费，也能填自己的大模型 Key（DeepSeek、MiMo、Kimi、混元、通义千问、OpenAI 及兼容接口）
- **自动音译**：日语、韩语、中文、俄语、希腊语自动生成整行音译
- **歌曲对轴**：加上 MP3 / FLAC 等歌曲文件，边听边对轴，播放器按 Apple Music 歌词板实时高亮，支持沉浸竖屏
- **直接嵌入**：处理完的 TTML 可以直接写进 MP3 / FLAC 并下载，原文件不变
- **导入识别**：加歌后自动读文件里嵌的封面、歌名、艺人、专辑和内嵌歌词，内嵌歌词能一键载入编辑

## 工作流程

![工作流程](assets/workflow.svg)

1. **载入歌词**：把 `.ttml` 文件拖进来，或点「选择 TTML 文件」、从剪贴板粘贴；需要对轴或直嵌再加歌曲文件
2. **成分管理**：选要去掉的成分，字上拼音、整行音译、翻译、背景人声，一键预设整组切换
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
- **日文歌词的音译出不来？** 带汉字较多的行需要联网转写或大模型；如果文件里自带罗马音（Apple Music 官方格式），工具会直接用文件里的，不用再生成。
- **处理好的歌词能直接放进歌曲文件吗？** MP3 和 FLAC 可以，点「把处理后的 TTML 直接嵌入歌曲并下载」；M4A / WAV 暂不支持，下载 TTML 后用 Lyricify 嵌。
- **我的歌词文件会上传吗？** 不会，所有解析和处理都在浏览器本地完成，文件不离开你的设备。
- **为什么有的行没有音译？** 有些行本身就没有音译数据，可以在编辑区手动补。

## 更新日志

- 2026-12-09：支持 Apple Music 官方格式文件头的罗马音与翻译，按行号自动对齐三行；GitHub Pages 上线
- 2026-12-09：导入歌曲自动识别封面、元数据与内嵌歌词；识别卡片改为横向滚动
- 2026-12-09：成分管理、自动翻译、歌曲直嵌 MP3 / FLAC
- 2026-12-08：TTML 修改上线，去拼音

## 说明

- 字体全站使用 MiSans
- 歌词文件只在本地解析，不上传
- 大模型 Key 只留在当前页面，刷新即清空，不保存

## 运营者

Rock · rockdev2003@gmail.com

- 微博：https://weibo.com/u/3649199135
- 网易云：https://163cn.tv/bmP5ABNm
- 抖音：https://v.douyin.com/sky3pD3m8B4/
- X：https://x.com/TheRock_Dev
