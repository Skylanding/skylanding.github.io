<div class="hero" markdown>

<figure class="hero-figure"><img class="hero-avatar" src="../img/YuLi_asmundson2023.jpg" alt="Yuu Li"><figcaption>Happy times at Asmundson Hall, UC Davis, 2023</figcaption></figure>

<div class="hero-text" markdown>

# Yuu Li <span class="name-pron">[ユウ・リー] [유 이]</span>

<p class="hero-role">Ph.D. Candidate in ECE at GW</p>

<p>I am a second-year Ph.D. candidate supervised by <a href="https://www2.seas.gwu.edu/~tlan/">Prof. Tian Lan</a> and work with <a href="https://sites.google.com/view/statsqizl/">Prof. Zhengling Qi</a>. I do tiny research on LLMs, mainly exploring the internal mechanisms of LLM training and inference and performing attribution-based optimization.</p>

<p class="hero-topics"><span class="hero-label">Research</span>LLM Reasoning · Agentic Systems · Vision and Control</p>

<div class="hero-links">
  <a href="../file/CV_Yu_Li.pdf">CV</a>
  <a href="https://github.com/skylanding" target="_blank" rel="noopener">GitHub</a>
  <a href="https://scholar.google.com/citations?user=EjGk0dwAAAAJ&hl=en" target="_blank" rel="noopener">Google Scholar</a>
  <a href="https://www.linkedin.com/in/yu-li-a089a6282/" target="_blank" rel="noopener">LinkedIn</a>
  <a href="https://x.com/Yuurij5kh" target="_blank" rel="noopener">X</a>
</div>

</div>

</div>

## Education

<div class="edu-list">
<div class="edu-row">
  <div><strong>George Washington University</strong>, Washington, D.C.<div class="edu-detail">Ph.D. in Electrical and Computer Engineering · GPA 4.0/4.0</div></div>
  <span class="edu-date">2025.8 – 2028.12 (expected)</span>
</div>
<div class="edu-row">
  <div><strong>Wuhan University</strong>, Hongyi Honor College, China<div class="edu-detail">B.Eng. in Microelectronics Science and Technology · GPA 3.87/4.0</div></div>
  <span class="edu-date">2021.9 – 2025.5</span>
</div>
</div>

---

## News

<div class="news-scroll" markdown>

- **[12/2026]** Four papers are accepted to ICLR 2027 🎉, including BiCC and The Arithmetic of LLM Post-Training.
- **[09/2026]** OPPO and InsPO are accepted to NeurIPS 2026 🎉. See you in Sydney.
- **[07/2026]** MomentKV is accepted to COLM 2026 🎉.
- **[06/2026]** I started serving as a reviewer for TMLR.
- **[05/2026]** I joined ByteDance/TikTok as a Research Scientist Intern in San Jose 🚀.
- **[04/2026]** T-STAR is accepted to ACL 2026 Findings 🎉.
- **[02/2026]** CRAFT-LoRA is accepted to CVPR 2026 🎉.

</div>

---

## Research Interests

<img class="focus-pipeline" src="../img/research/pipeline.svg" alt="A post-training pipeline with zoomed-in views of data, policy learning, and evaluation">

Post-training is no longer only about policy learning. Data and evaluation now matter more. On **policy learning**, I study how to assign a sparse outcome reward to each step of the reasoning process. On **data**, I work on building agentic tasks and environments. On **evaluation**, I focus on two questions: the **mismatch between training and evaluation**, namely reward hacking, and how to handle **unverifiable** problems.

---

## Selected Publications

### LLM Reasoning and Policy Optimization

<div class="pub-list pub-plain">

<div class="pub-item">
  <strong>When Right Meets Wrong: Bilateral Context Conditioning with Reward-Confidence Correction for GRPO</strong><br/>
  <div class="authors">
    <b>Yu Li</b>, Tian Lan, Zhengling Qi
  </div>
  <span class="meta"><span class="text-blue"><i>ICLR 2027</i></span></span> · <a href="https://arxiv.org/abs/2603.13134" target="_blank" rel="noopener">Paper</a>
</div>

<div class="pub-item">
  <strong>The Arithmetic of LLM Post-Training: Merging and Distillation on a Moving Recipient</strong><br/>
  <div class="authors">
    Yufa Zhou*, <b>Yu Li</b>* (* equal contribution)
  </div>
  <span class="meta"><span class="text-blue"><i>ICLR 2027</i></span></span> · <a href="https://arxiv.org/abs/2612.17722" target="_blank" rel="noopener">Paper</a>
</div>

<div class="pub-item">
  <strong>What Do Imperfect Verifiers Teach Models? Persistent Susceptibility to Reward Hacking</strong><br/>
  <div class="authors">
    Yufa Zhou, Xunjian Yin, Yichen Wang, <b>Yu Li</b>, Anru R. Zhang
  </div>
  <span class="meta"><span class="text-blue"><i>ICLR 2027</i></span></span> · <a href="https://arxiv.org/abs/2612.10167" target="_blank" rel="noopener">Paper</a>
</div>

<div class="pub-item">
  <strong>OPPO: Bayesian Value Recursion for Token-Level Credit Assignment in LLM Reasoning</strong><br/>
  <div class="authors">
    <b>Yu Li</b>, Rui Miao, Tian Lan, Zhengling Qi
  </div>
  <span class="meta"><span class="text-blue"><i>NeurIPS 2026</i></span></span> · <a href="https://arxiv.org/abs/2605.21851" target="_blank" rel="noopener">Paper</a>
</div>

<div class="pub-item">
  <strong>InsPO: Unlocking Intrinsic Self-Reflection for LLM Preference Optimization</strong><br/>
  <div class="authors">
    <b>Yu Li</b>, Tian Lan, Zhengling Qi
  </div>
  <span class="meta"><span class="text-blue"><i>NeurIPS 2026</i></span></span> · <a href="https://arxiv.org/abs/2512.23126" target="_blank" rel="noopener">Paper</a> · <a href="https://github.com/Skylanding/InsPO" target="_blank" rel="noopener">Code</a></span>
</div>

</div>

### Agentic Systems

<div class="pub-list pub-plain">

<div class="pub-item">
  <strong>Reason in Chains, Learn in Trees: Self-Rectification and Grafting for Multi-turn Agent Policy Optimization</strong><br/>
  <div class="authors">
    <b>Yu Li</b>, Sizhe Tang, Tian Lan
  </div>
  <span class="meta"><span class="text-blue"><i>ACL Findings 2026</i></span></span> · <a href="https://aclanthology.org/2026.findings-acl.229/" target="_blank" rel="noopener">Paper</a>
</div>

<div class="pub-item">
  <strong>COMPASS: Cross-OS Modeling of Plan-Aware State–Action Geometry for Computer-Use Agents</strong><br/>
  <div class="authors">
    Rongqian Chen, Qiufeng Li, <b>Yu Li</b>, Zeyu Fang, Sizhe Tang, Weidong Cao, Tian Lan
  </div>
  <span class="meta"><span class="text-blue"><i>AAAI 2027</i></span></span>
</div>

<div class="pub-item">
  <strong>VideoGen-Agent: Reinforcing Video Generation Agents</strong><br/>
  <div class="authors">
    Binxu Li, Haoyi Duan, Yuhui Zhang, Yaohui Zhang, Zihao Lin, Kaituo Feng, Suozhi Huang, Xiangyi Li, <b>Yu Li</b>, Chunyuan Li, Shilong Liu, Mengdi Wang
  </div>
  <span class="meta"><span class="text-blue"><i>ICLR 2027</i></span></span> · <a href="https://arxiv.org/abs/2609.24997" target="_blank" rel="noopener">Paper</a>
</div>

</div>

### Efficient Inference and Fine-Tuning

<div class="pub-list pub-plain">

<div class="pub-item">
  <strong>MomentKV: Closing the Directional Gap in KV Cache Eviction for Long-Context Inference</strong><br/>
  <div class="authors">
    <b>Yu Li</b>, Binxu Li, Tian Lan
  </div>
  <span class="meta"><span class="text-blue"><i>COLM 2026</i></span></span> · <a href="https://arxiv.org/abs/2606.01563" target="_blank" rel="noopener">Paper</a>
</div>

<div class="pub-item">
  <strong>CRAFT-LoRA: Content-Style Personalization via Rank-Constrained Adaptation and Training-Free Fusion</strong><br/>
  <div class="authors">
    <b>Yu Li</b>, Yujun Cai, Chi Zhang
  </div>
  <span class="meta"><span class="text-blue"><i>CVPR 2026</i></span></span> · <a href="https://arxiv.org/abs/2602.18936" target="_blank" rel="noopener">Paper</a> · <a href="https://github.com/Skylanding/CraftLoRA" target="_blank" rel="noopener">Code</a>
</div>

<div class="pub-item">
  <strong>Calibrating and Rotating: A Unified Framework for Weight Conditioning in PEFT</strong><br/>
  <div class="authors">
    Chang Da, Peng Xue, <b>Yu Li</b>, Yongxiang Liu, Pengxiang Xu, Shixun Zhang
  </div>
  <span class="meta"><span class="text-blue"><i>AAAI 2026</i></span> · <a href="https://arxiv.org/abs/2511.00051" target="_blank" rel="noopener">Paper</a> · <a href="https://github.com/MaeChd/SORA" target="_blank" rel="noopener">Code</a></span>
</div>

</div>

<p>For the full list of publications, please see my <a href="https://scholar.google.com/citations?user=EjGk0dwAAAAJ&hl=en" target="_blank" rel="noopener">Google Scholar</a>.</p>

---

## Honors and Awards

- ICML 2026 Gold Reviewer (Top Reviewers Recognition), 2026
- Innova International Exchange Scholarship, Wuhan University, 2024
- Innova Excellence Scholarship (Top 3%), Wuhan University, 2023, 2024
- Academic Excellence Scholarship (Top 5%), Hongyi Honor College, 2022, 2023, 2024
- First-Class Scholarship (Top 5%), Wuhan University, 2022, 2023, 2024
- Patent: Energy-saving calculation method, <a href="https://patents.google.com/patent/CN116085952B/en">CN116085952</a>.

---

## Academic Services

The peer review mechanism is breaking down, but conscientious peer review endures:

- **Conference Reviewer:** NeurIPS’26, COLM’26, ACM MM’26, ICML’26, ICLR’26, AAAI’26, ICASSP’26
- **Journal Reviewer:** TMLR, TPAMI, ToN, Neurocomputing

---

## Fun Facts

- I am a Pokémon fan. <img class="inline-icon" src="../img/pokeball.svg" alt="Poké Ball">
- I love walking and hiking.
- My favorite animal is our family cat, dd. She likes it when I pat her head. <img class="inline-icon" src="../img/whitecat.svg" alt="White cat">

This website was stolen from my <a href="https://maechd.github.io/">best friend CD.</a>
