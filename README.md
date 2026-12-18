<p align="center">
  <img alt="TTML 修改" src="assets/banner-v2.svg" width="860">
</p>

<p align="center"><code>// TTML 同步歌词处理工具 · 注音 / 翻译 / 简繁互转 / 直嵌歌曲 · 浏览器打开就能用</code></p>

<p align="center">在浏览器里处理 TTML 同步歌词：补注音、做翻译、简繁互转，改完导出或嵌回 MP3 / FLAC。<br>不用安装、不用注册，文件不上传，打开就能用；还能搜歌词仓库、一键贡献歌词。</p>

<p align="center">
<a href="https://zjbenjamin.github.io/ttml-xiu-gai/"><img alt="当前版本 v3.0.0" src="assets/buttons/version.svg" width="88" height="32"></a>
<a href="https://github.com/zjbenjamin/ttml-xiu-gai/commits/main"><img alt="Last Commit" src="assets/buttons/last-commit.svg" width="111" height="32"></a>
<a href="https://github.com/zjbenjamin/ttml-xiu-gai"><img alt="Repo Size" src="assets/buttons/repo-size.svg" width="100" height="32"></a>
</p>

# TTML 修改

```bash
$ open ttml-xiu-gai --online   # 不用安装，打开就能用
```

<p align="center"><img alt="在线使用" src="assets/heads/online.svg" width="142" height="44"></p>

<p align="center">
  <a href="https://zjbenjamin.github.io/ttml-xiu-gai/"><img alt="TTML 修改" src="assets/buttons/ttml.svg" width="109" height="32"></a>
  <a href="https://developed-fuchsia-a8puvuns.edgeone.dev/"><img alt="EdgeOne 在线使用" src="assets/buttons/edgeone.svg" width="103" height="32"></a>
  <a href="https://github.com/zjbenjamin/ttml-xiu-gai/releases/latest"><img alt="下载最新版" src="assets/buttons/release.svg" width="115" height="32"></a>
</p>

GitHub Pages 是最新版（当前 v3.0.0）；EdgeOne 暂时还是旧版。离线用下 Release 里的单文件版，双击打开。第一次用先看[使用须知](https://zjbenjamin.github.io/ttml-xiu-gai/notice.html)。

<p align="center"><img alt="功能一览" src="assets/heads/features.svg" width="142" height="44"></p>

<p align="center">
  <img alt="注音逐词对齐" src="assets/cards/roman-v2.svg" width="380">
  <img alt="翻译整行理解" src="assets/cards/trans-v2.svg" width="380">
</p>
<p align="center">
  <img alt="歌曲文件置顶" src="assets/cards/load-v2.svg" width="380">
  <img alt="歌词板预览" src="assets/cards/board-v2.svg" width="380">
</p>
<p align="center">
  <img alt="简繁互转" src="assets/cards/s2t-v2.svg" width="380">
  <img alt="导出与直嵌" src="assets/cards/embed-v2.svg" width="380">
</p>

- 注音、翻译各一个按钮各一条进度条；新生成成功才覆盖旧的，可撤销，失败行单独重试
- 歌名、艺人、作词作曲等开头信息不注音；中文署名不翻译，外语署名可以译
- 歌词板多行并行预览，逐字点亮；导出前有「变化内容」概览
- 歌词简↔繁一键互转（只转中文），界面也能切繁體

<p align="center"><img alt="怎么用" src="assets/heads/steps.svg" width="121" height="44"></p>

<p align="center">
  <img alt="工作流程" src="assets/workflow.svg" width="760">
</p>

1. **载入**：加歌曲文件（内嵌 TTML 自动识别载入），或拖入 TTML / LRC、粘贴歌词代码
2. **处理**：覆盖注音、覆盖翻译，边听边对轴
3. **预览**：歌词板看效果，逐行可改、可单行重译重注音
4. **导出**：下载 TTML，或直接嵌回 MP3 / FLAC；也能一键贡献到歌词仓库

<p align="center"><img alt="注音语言" src="assets/heads/langs.svg" width="142" height="44"></p>

自动识别严格绑定：识别出哪种语言就用哪种读音，不串语言——日语出日语罗马音、绝不拿拼音凑，粤语出粤拼默认不带声调数字。注音逐词拆分、与原文时间分段一一对齐，播放器里每词上方都有注音。

- **中国方言**：粤语、闽南语 / 台语、客家话、吴语、四川话、湘语、赣语、晋语、东北话、苗语、普通话
- **其他语言**：日语、韩语、俄语、乌克兰语、希腊语、阿拉伯语、希伯来语、泰语、印地语等

<p align="center"><img alt="翻译和大模型" src="assets/heads/llm.svg" width="184" height="44"></p>

翻译整行理解后再译，不搞拼贴；拉长唱法先还原（如 `Trou a a a ble` → Trouble），背景歌词也翻。默认免费翻译；填大模型 Key 走大模型（21 家 + 自定义 OpenAI 兼容接口，均为现行模型），Key 加密存在本机浏览器、刷新自动恢复，导出不带 Key。

<p align="center"><img alt="一键贡献与搜索歌词" src="assets/heads/contribute.svg" width="142" height="44"></p>

右上角登录 GitHub 后，点「一键贡献」把歌词存进[歌词仓库](https://github.com/zjbenjamin/ttml-lyrics)：文件名统一「歌名 - 歌手.ttml」，贡献前自动查重，仓库主直写并自动生成发行版注明来源，其他人自动 fork 提 PR 审核合并。仓库里的歌词可直接下载，也能点「预览歌词」用歌词板看；**搜索歌词不用登录**，在工具的一键贡献区搜歌名 / 歌手即可，也可去[歌词仓库](https://github.com/zjbenjamin/ttml-lyrics#歌词列表)翻歌词列表。fork 本工具的站点会自动绑定 fork 者的歌词仓库。

<p align="center"><img alt="隐私" src="assets/heads/privacy.svg" width="100" height="44"></p>

歌词和歌曲文件只在本机浏览器处理，不上传；填了大模型 Key 时歌词会发到你选的那家服务商，一键贡献会把歌词公开到歌词仓库。细则看[使用须知](https://zjbenjamin.github.io/ttml-xiu-gai/notice.html)。

格式：歌词 TTML（Apple Music 格式）；歌曲 MP3、FLAC、M4A、OGG、WAV（直嵌只支持 MP3 / FLAC）。

<p align="center"><img alt="联系" src="assets/heads/contact.svg" width="100" height="44"></p>

<p align="center">
  <a href="mailto:rockdev2003@gmail.com"><img alt="邮箱" src="assets/buttons/email.svg" width="76" height="32"></a>
  <a href="https://weibo.com/u/3649199135"><img alt="微博" src="assets/buttons/weibo.svg" width="76" height="32"></a>
  <a href="https://163cn.tv/bmP5ABNm"><img alt="网易云" src="assets/buttons/netease.svg" width="87" height="32"></a>
  <a href="https://v.douyin.com/sky3pD3m8B4/"><img alt="抖音" src="assets/buttons/douyin.svg" width="76" height="32"></a>
  <a href="https://x.com/TheRock_Dev"><img alt="X" src="assets/buttons/x.svg" width="61" height="32"></a>
  <a href="https://t.me/ttmlxiugai"><img alt="Telegram" src="assets/buttons/telegram.svg" width="108" height="32"></a>
</p>

<p align="center">运营者 Rock · 用出问题或有想法，Telegram 找我最快。</p>
