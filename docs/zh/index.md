---
template: home.html
title: 李煜
locale: zh
---

<aside markdown>

<header>
  <img class="hero-avatar" src="../img/YuLi_asmundson2023.jpg" alt="Yuu Li">
  <h1>李煜<small>Yuu Li · ユウ・リー · 유 이</small></h1>
</header>
<p class="caption">2023年 UC Davis Asmundson Hall 的快乐时光</p>
<p class="hero-role">乔治·华盛顿大学 ECE 博士候选人</p>
<div class="hero-links">
  <a href="../file/CV_Yu_Li.pdf">简历</a>
  <a href="https://github.com/skylanding" target="_blank" rel="noopener">GitHub</a>
  <a href="https://scholar.google.com/citations?user=EjGk0dwAAAAJ&hl=en" target="_blank" rel="noopener">谷歌学术</a>
  <a href="https://www.linkedin.com/in/yu-li-a089a6282/" target="_blank" rel="noopener">领英</a>
  <a href="https://x.com/Yuurij5kh" target="_blank" rel="noopener">X</a>
</div>

<div class="background" markdown>

## 教育经历 {#education}

<div class="edu-list">
<div class="edu-row">
  <div><strong>乔治·华盛顿大学 (George Washington University)</strong>，华盛顿特区<div class="edu-detail">电子与计算机工程系 (ECE) 博士 · GPA 4.0/4.0</div></div>
  <span class="edu-date">2025.8 – 2028.12（预计）</span>
</div>
<div class="edu-row">
  <div><strong>武汉大学 (Wuhan University)</strong>，弘毅学堂，中国武汉<div class="edu-detail">微电子科学与技术 工学学士 · GPA 3.87/4.0</div></div>
  <span class="edu-date">2021.9 – 2025.5</span>
</div>
</div>

## 学术服务 {#academic-services}

审稿机制正在崩坏，但认真的审稿仍在继续：

- **会议审稿人:** NeurIPS’26, COLM’26, ACM MM’26, ICML’26, ICLR’26, AAAI’26, ICASSP’26
- **期刊审稿人:** TMLR, TPAMI, ToN, Neurocomputing

## 荣誉奖项 {#honors-and-awards}

- ICML 2026 金牌审稿人 (Top Reviewers Recognition)，2026
- 英诺国际交流奖学金，武汉大学，2024
- 英诺卓越奖学金（Top 3%），武汉大学，2023，2024
- 学术优秀奖学金（Top 5%），弘毅学堂，2022，2023，2024
- 甲等奖学金（Top 5%），武汉大学，2022，2023，2024
- 专利: 一种节能计算方法, <a href="https://patents.google.com/patent/CN116085952B/en">CN116085952</a>.

## 趣事 {#fun-facts}

- 我是一个宝可梦爱好者。<img class="inline-icon" src="../img/pokeball.svg" alt="精灵球">
- 我非常喜欢散步和徒步旅行。
- 我最爱的动物是我们家的猫 dd，她喜欢我摸她的头。<img class="inline-icon" src="../img/whitecat.svg" alt="白猫">

这个网站模版是从我<a href="https://maechd.github.io/">最好的朋友</a>那里偷来的。

</div>

</aside>

<main markdown>

<nav>
  <a href="#news">动态</a>
  <a href="#research-interests">研究</a>
  <a href="#selected-publications">论文</a>
  <a href="#academic-services">服务</a>
  <a href="#honors-and-awards">荣誉</a>
  <a href="blog/">博客</a>
  <a href="../">English</a>
</nav>

<p>我目前是二年级博士候选人，导师是 <a href="https://www2.seas.gwu.edu/~tlan/">Tian Lan</a> 教授，并与 <a href="https://sites.google.com/view/statsqizl/">Zhengling Qi</a> 教授合作。我在做一些关于 LLM 的 tiny research，主要关注 LLM 训练与推理内部机理的归因与优化。</p>

<p class="hero-topics"><span class="hero-label">研究方向</span>LLM 推理 · 智能体系统 · 视觉与控制</p>

## 近期动态 {#news}

<ul class="updates">
<li><time>2026-12</time><span>四篇论文被 ICLR 2027 接收 🎉，其中包括 BiCC 和 The Arithmetic of LLM Post-Training。</span></li>
<li><time>2026-09</time><span>OPPO 和 InsPO 被 NeurIPS 2026 接收 🎉. 悉尼见！</span></li>
<li><time>2026-07</time><span>MomentKV 被 COLM 2026 接收 🎉.</span></li>
<li><time>2026-06</time><span>开始担任 TMLR 审稿人。</span></li>
<li><time>2026-05</time><span>加入 ByteDance/TikTok 担任研究科学家实习生，坐标圣何塞 🚀.</span></li>
</ul>
<details>
<summary>更早的动态</summary>
<ul class="updates">
<li><time>2026-04</time><span>T-STAR 被 ACL 2026 Findings 接收 🎉.</span></li>
<li><time>2026-02</time><span>CRAFT-LoRA 被 CVPR 2026 接收 🎉.</span></li>
</ul>
</details>

## 代表性论文 {#selected-publications}

### LLM 推理与策略优化

<div class="pub-list">

<div class="pub-item">
  <span class="venue">ICLR 2027</span>
  <div>
    <strong>When Right Meets Wrong: Bilateral Context Conditioning with Reward-Confidence Correction for GRPO</strong>
    <div class="authors"><b>Yu Li</b>, Tian Lan, Zhengling Qi <a href="https://arxiv.org/abs/2603.13134" target="_blank" rel="noopener">Paper</a></div>
 </div>
</div>

<div class="pub-item">
  <span class="venue">ICLR 2027</span>
  <div>
    <strong>The Arithmetic of LLM Post-Training: Merging and Distillation on a Moving Recipient</strong>
    <div class="authors">Yufa Zhou*, <b>Yu Li</b>* (* equal contribution) <a href="https://arxiv.org/abs/2612.17722" target="_blank" rel="noopener">Paper</a></div>
 </div>
</div>

<div class="pub-item">
  <span class="venue">ICLR 2027</span>
  <div>
    <strong>What Do Imperfect Verifiers Teach Models? Persistent Susceptibility to Reward Hacking</strong>
    <div class="authors">Yufa Zhou, Xunjian Yin, Yichen Wang, <b>Yu Li</b>, Anru R. Zhang <a href="https://arxiv.org/abs/2612.10167" target="_blank" rel="noopener">Paper</a></div>
 </div>
</div>

<div class="pub-item">
  <span class="venue">NeurIPS 2026</span>
  <div>
    <strong>OPPO: Bayesian Value Recursion for Token-Level Credit Assignment in LLM Reasoning</strong>
    <div class="authors"><b>Yu Li</b>, Rui Miao, Tian Lan, Zhengling Qi <a href="https://arxiv.org/abs/2605.21851" target="_blank" rel="noopener">论文</a></div>
 </div>
</div>

<div class="pub-item">
  <span class="venue">NeurIPS 2026</span>
  <div>
    <strong>InsPO: Unlocking Intrinsic Self-Reflection for LLM Preference Optimization</strong>
    <div class="authors"><b>Yu Li</b>, Tian Lan, Zhengling Qi <a href="https://arxiv.org/abs/2512.23126" target="_blank" rel="noopener">论文</a> <a href="https://github.com/Skylanding/InsPO" target="_blank" rel="noopener">代码</a></div>
 </div>
</div>

</div>

### 智能体系统

<div class="pub-list">

<div class="pub-item">
  <span class="venue">ACL Findings 2026</span>
  <div>
    <strong>Reason in Chains, Learn in Trees: Self-Rectification and Grafting for Multi-turn Agent Policy Optimization</strong>
    <div class="authors"><b>Yu Li</b>, Sizhe Tang, Tian Lan <a href="https://aclanthology.org/2026.findings-acl.229/" target="_blank" rel="noopener">Paper</a></div>
 </div>
</div>

<div class="pub-item">
  <span class="venue">AAAI 2027</span>
  <div>
    <strong>COMPASS: Cross-OS Modeling of Plan-Aware State–Action Geometry for Computer-Use Agents</strong>
    <div class="authors">Rongqian Chen, Qiufeng Li, <b>Yu Li</b>, Zeyu Fang, Sizhe Tang, Weidong Cao, Tian Lan</div>
 </div>
</div>

<div class="pub-item">
  <span class="venue">ICLR 2027</span>
  <div>
    <strong>VideoGen-Agent: Reinforcing Video Generation Agents</strong>
    <div class="authors">Binxu Li, Haoyi Duan, Yuhui Zhang, Yaohui Zhang, Zihao Lin, Kaituo Feng, Suozhi Huang, Xiangyi Li, <b>Yu Li</b>, Chunyuan Li, Shilong Liu, Mengdi Wang <a href="https://arxiv.org/abs/2609.24997" target="_blank" rel="noopener">Paper</a></div>
 </div>
</div>

</div>

### 高效推理与微调

<div class="pub-list">

<div class="pub-item">
  <span class="venue">COLM 2026</span>
  <div>
    <strong>MomentKV: Closing the Directional Gap in KV Cache Eviction for Long-Context Inference</strong>
    <div class="authors"><b>Yu Li</b>, Binxu Li, Tian Lan <a href="https://arxiv.org/abs/2606.01563" target="_blank" rel="noopener">论文</a></div>
 </div>
</div>

<div class="pub-item">
  <span class="venue">CVPR 2026</span>
  <div>
    <strong>CRAFT-LoRA: Content-Style Personalization via Rank-Constrained Adaptation and Training-Free Fusion</strong>
    <div class="authors"><b>Yu Li</b>, Yujun Cai, Chi Zhang <a href="https://arxiv.org/abs/2602.18936" target="_blank" rel="noopener">论文</a> <a href="https://github.com/Skylanding/CraftLoRA" target="_blank" rel="noopener">代码</a></div>
 </div>
</div>

<div class="pub-item">
  <span class="venue">AAAI 2026</span>
  <div>
    <strong>Calibrating and Rotating: A Unified Framework for Weight Conditioning in PEFT</strong>
    <div class="authors">Chang Da, Peng Xue, <b>Yu Li</b>, Yongxiang Liu, Pengxiang Xu, Shixun Zhang <a href="https://arxiv.org/abs/2511.00051" target="_blank" rel="noopener">论文</a> <a href="https://github.com/MaeChd/SORA" target="_blank" rel="noopener">代码</a></div>
 </div>
</div>

</div>

<p>完整论文列表请见我的<a href="https://scholar.google.com/citations?user=EjGk0dwAAAAJ&hl=en" target="_blank" rel="noopener">谷歌学术</a>主页。</p>

## 研究兴趣 {#research-interests}

<img class="focus-pipeline" src="../img/research/pipeline.svg" alt="Post-training 流程，放大展示 data、policy learning 与 evaluation">

Post-training 关注的重点已经不仅仅是 policy learning，更重要的是 data 和 evaluation。在 **policy learning** 上，我关注如何把稀疏的结果奖励分配到推理过程中的每一步。在 **data** 上，我关注 agentic 任务与环境的构建。在 **evaluation** 上，我主要关注两个问题，一个是 **training 与 eval 之间的 mismatch**，也就是 reward hacking，另一个是如何处理 **unverifiable** 的问题。

</main>
