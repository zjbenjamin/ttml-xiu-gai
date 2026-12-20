<p align="center">
  <img alt="TTML 修改 — 音译、原文、翻译三行对齐" src="assets/hero-v7.svg" width="920">
</p>

<p align="center">
  <a href="https://zjbenjamin.github.io/ttml-xiu-gai/"><img alt="在线使用" src="assets/buttons/online-v5.svg" width="132" height="40"></a>
  <a href="https://github.com/zjbenjamin/ttml-xiu-gai/releases/latest"><img alt="下载最新版" src="assets/buttons/release-v5.svg" width="142" height="40"></a>
  <a href="https://github.com/zjbenjamin/ttml-xiu-gai/releases/tag/v3.0.5"><img alt="当前版本 v3.0.5" src="assets/buttons/version-v7.svg" width="104" height="40"></a>
  <a href="https://zjbenjamin.github.io/ttml-xiu-gai/notice.html"><img alt="使用须知" src="assets/buttons/notice-v5.svg" width="122" height="40"></a>
  <a href="https://github.com/zjbenjamin/ttml-lyrics"><img alt="歌词仓库" src="assets/buttons/lyrics-v5.svg" width="122" height="40"></a>
</p>

<p align="center"><sub>GitHub Pages 为最新版 <b>v3.0.5</b> · EdgeOne 暂时是旧版 · 第一次用先看使用须知</sub></p>

---

## 能做什么

<p align="center"><img alt="注音、翻译、载入、歌词板、简繁、导出" src="assets/features-v5.svg" width="920"></p>

<p align="center"><img alt="载入、处理、预览、导出" src="assets/workflow-v5.svg" width="920"></p>

1. **载入**歌曲或歌词，内嵌 TTML 自动识别；LRC / QRC / KRC / YRC / SRT / ASS / VTT 等可转 TTML
2. **处理**注音与翻译，边听边对轴；失败行保留旧版、可单独重试
3. **预览**歌词板逐字效果，逐行可改
4. **导出**下载 TTML、直嵌 MP3 / FLAC，或一键贡献到歌词仓库

## 注音：50 种语言，严格绑定

<p align="center"><img alt="50 种注音语言" src="assets/langs-v5.svg" width="920"></p>

- 自动识别与手动选择一一对应：识别哪种语言，就用哪种读音，导出标签统一 `xx-Latn`，不串语言
- 注音自动分词、逐段与原文时间对齐，光锥音乐里完整显示；长罗马音不撑乱原文
- 日语只出日语罗马音、绝不拿拼音凑；粤语出粤拼、默认不带声调数字；英语等拉丁词混排不注音
- 方言单字读音来自**汉字音典（MCPDict）**字表，词组与多音字再靠词表和大模型纠正
- 歌名、艺人、作词作曲等开头信息不注音；中文署名不翻译，外语署名可译、人名保留

## 翻译与大模型

- 整行理解后再译成自然歌词，不逐段拼贴；拉长重复先还原，背景歌词也翻、译文不带括号
- 默认免费翻译；也可填大模型 Key（21 家 + 自定义接口）
- Key 加密存本机、刷新自动恢复、导出不带 Key；设置里可看额度饼图与 tokens 用量，能查余额的服务商按官方口径查询

## 歌词仓库

登录 GitHub 后点「一键贡献」，歌词存进[歌词仓库](https://github.com/zjbenjamin/ttml-lyrics)：文件名统一「歌名 - 歌手.ttml」，自动查重、自动生成发行版并注明来源；其他人自动 fork 提 PR，审核合并。

**搜索歌词不用登录**：在工具里搜歌名 / 歌手，即可预览歌词板、直接下载。

> **隐私**：歌词和歌曲只在本机浏览器处理、不上传。填大模型 Key 时，歌词会发到你选的服务商；一键贡献会把歌词公开到歌词仓库。

## 更新日志

<!-- changelog:start -->
<p align="center"><img alt="更新日志：v3.0.5 之后未发版的更新" src="assets/changelog.svg?v=cbea26d0" width="920"></p>
<!-- changelog:end -->

## 联系

<p align="center">
  <a href="mailto:rockdev2003@gmail.com"><img alt="邮箱" src="assets/buttons/email-v5.svg" width="84" height="40"></a>
  <a href="https://weibo.com/u/3649199135"><img alt="微博" src="assets/buttons/weibo-v5.svg" width="84" height="40"></a>
  <a href="https://163cn.tv/bmP5ABNm"><img alt="网易云" src="assets/buttons/netease-v5.svg" width="96" height="40"></a>
  <a href="https://v.douyin.com/sky3pD3m8B4/"><img alt="抖音" src="assets/buttons/douyin-v5.svg" width="84" height="40"></a>
  <a href="https://x.com/TheRock_Dev"><img alt="X" src="assets/buttons/x-v5.svg" width="64" height="40"></a>
  <a href="https://t.me/ttmlxiugai"><img alt="Telegram" src="assets/buttons/telegram-v5.svg" width="118" height="40"></a>
</p>

<p align="center"><sub>运营者 Rock · 有问题或想法，Telegram 找我最快。</sub></p>
