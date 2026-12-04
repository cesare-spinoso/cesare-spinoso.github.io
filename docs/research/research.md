---
layout: page
title: Research
permalink: /research/
order: 2
---

Here is a list of my most recent publications.

<h3><a href="https://aclanthology.org/2026.emnlp-main.139/">Evaluating Communicative Belief Updates in Large Language Models via Implicature Recognition and Cancellation</a></h3>
<b>Cesare Spinoso-Di Piano</b>, Verna Dankers, Marius Mosbach and Jackie Chi Kit Cheung<br>
<i>Conference on Empirical Methods in Natural Language Processing (EMNLP 2026)</i>

<button onclick="HideShowElement('implicature')">More details</button>
<div id="implicature" style="display: none;">

In this paper, we investigate the ability of LLMs to form and update unspoken beliefs via implicature and implicature cancellation. We find that LLMs are largely able to infer unspoken beliefs and updates triggered by implicature and implicature cancellation respectively on scalar implicatures, discourse implicatures and synthetic conversational implicatures. However, models struggle to recognize and update more naturally-occurring beliefs (i.e., annotated from naturally-occurring conversations found in the Switchboard Corpus).
</div>

<h3><a href="https://aclanthology.org/2026.mrl-1.1/">Testing the Assumptions of Active Learning for Translation Tasks with Few Samples</a></h3>
Lorenzo Jaime Yu Flores, <b>Cesare Spinoso-Di Piano</b>, Ori Ernst, David Ifeoluwa Adelani and Jackie Chi Kit Cheung<br>
<i>6th Workshop on Multilingual Representation Learning (MRL 2026)</i>

<button onclick="HideShowElement('al_mt')">More details</button>
<div id="al_mt" style="display: none;">

In this paper, we test various active learning (AL) algorithms for translation. We find that AL methods consistently underperform random selection in "extremely low" data regimes (where only 100 or 500 examples can be annotated). This work, led by the awesome Lorenzo (LJ as I like to call him!), suggests that <i>much more</i> work is needed to make AL a viable strategy for translation tasks in the "extremely low" data regime. This is despite the fact that AL is typically one of the first things people try when labeled data is scarce and expensive to annotate.

</div>

<h3><a href="https://arxiv.org/abs/2604.08974">Confident in a Confidence Score: Investigating the Sensitivity of the Calibration of Confidence Scores to Supervised Fine-Tuning in Generation Tasks</a></h3>
Lorenzo Jaime Yu Flores, <b>Cesare Spinoso-Di Piano</b> and Jackie Chi Kit Cheung<br>
<i>Third Workshop on Uncertainty-Aware NLP (UncertaiNLP 2026)</i>

<button onclick="HideShowElement('calibration')">More details</button>
<div id="calibration" style="display: none;">

Here, we investigate how supervised fine-tuning (SFT) affects the calibration of uncertainty quantification (UQ) metrics in generation tasks. We find that SFT strongly impacts the calibration of UQ metrics: in half of the tested cases calibration degrades, and in the other half it improves. We categorize the degradations into two types: <i>relative underconfidence</i>, where a model becomes less confident in an answer even though SFT taught it to answer correctly, and <i>relative overconfidence</i>, where a model becomes more confident in an answer even though it answers incorrectly after SFT. This work, also led by the great LJ (check out his <a href="https://ljyflores.github.io/">other work</a>!), suggests that practitioners using off-the-shelf UQ metrics should be careful when applying them to models that have been fine-tuned.

</div>

<h3><a href="https://ojs.aaai.org/index.php/AAAI/article/view/40251">Identifying and Analyzing Task-Encoding Tokens in Large Language Models</a></h3>
Yu Bai, Heyan Huang, <b>Cesare Spinoso-Di Piano</b>, Marc-Antoine Rondeau, Sanxing Chen, Yang Gao and Jackie Chi Kit Cheung<br>
<i>AAAI Conference on Artificial Intelligence (AAAI 2026)</i>

<button onclick="HideShowElement('tek')">More details</button>
<div id="tek" style="display: none;">

This paper was the result of a project led by the wonderful <a href="https://ybai-nlp.github.io/">Yu Bai</a> who worked to analyze the behaviour of large language models (LLMs) while performing in-context learning. We found that LLMs are quite sensitive to <i>task-encoding tokens</i> (e.g., tokens making up the prompt template) in terms of downstream performance. For example, we observe that the performance of models drops to <b>0%</b> (yes, worse than random) when provided a prompt with input-output demonstrations but <i>no</i> template tokens.
</div>

<h3><a href="https://arxiv.org/abs/2506.09301">\((RSA)^2\): A Rhetorical-Strategy-Aware Rational Speech Act Framework for Figurative Language Understanding</a></h3>
<b>Cesare Spinoso-Di Piano</b>, David Austing, Pablo Piantanida and Jackie Chi Kit Cheung<br>
<i>63rd Annual Meeting of the Association for Computational Linguistics (ACL 2025)</i>

<button onclick="HideShowElement('rsa_two')">More details</button>
<div id="rsa_two" style="display: none;">

A record-setting blizzard is raging through Montreal. Your friend says "Wow, the weather is so amazing!" While humans can easily interpret sarcastic or ironic statements like this one, LLMs often struggle with such linguistic phenomena. In this paper (ACL 2025 - Main Conference), we propose a rhetorical-strategy-aware probabilistic framework to model such uses of language. We show that using this framework, we enable LLMs to more realistically interpret non-literal language. In a nutshell, our framework models figurative language through different <i>rhetorical listeners</i> : one listener will interpret language literally (they will think you mean exactly what you say), another will interpret language ironically (they will think you mean the opposite of what you say), etc. These listeners and their interpretations are then marginalized together to produce distributions which we show are often compatible with human expectations!

</div>

<h3><a href="https://arxiv.org/abs/2411.06524">Does This Summary Answer My Question? Modeling Query-Focused Summary Readers with Rational Speech Acts</a></h3>
<b>Cesare Spinoso-Di Piano</b> and Jackie Chi Kit Cheung<br>
<i>Workshop on Customizable NLP (CustomNLP4U) @ EMNLP 2024</i>

<button onclick="HideShowElement('qfs')">More details</button>
<div id="qfs" style="display: none;">

This paper which was presented as a poster at the CustomNLP4U Workshop proposed to model the <i>readers</i> of query-focused summaries using LLMs in order to <i>re-rank</i> candidate summaries based on information needs. We found that using likelihood-based (e.g., LLM-induced conditional likelihoods) methods to score candidate summaries can perform <i>worse than random</i> and that our method mitigates this through a reader-based re-ranking procedure based on the Rational Speech Acts framework.

</div>

<h3><a href="https://aclanthology.org/2023.findings-emnlp.993/">Qualitative Code Suggestion: A Human-Centric Approach to Qualitative Coding</a></h3>
<b>Cesare Spinoso-Di Piano</b>, Samira Rahimi and Jackie Chi Kit Cheung<br>
<i>Findings of the Association for Computational Linguistics: EMNLP 2023</i>

<button onclick="HideShowElement('qcs')">More details</button>
<div id="qcs" style="display: none;">

This publication was the result of the work I carried out during my Master's at McGill with my wonderful advisors <a href="https://www.cs.mcgill.ca/~jcheung/index.html">Jackie Cheung</a> and <a href="https://rahimislab.ca/">Samira Rahimi</a>. We showed that qualitative coding, a qualitative research technique, can be <b>partially</b> automated in a way which better aligns with the desires of scientists who frequently conduct these analyses.
</div>

<h3><a href="https://aclanthology.org/2023.conll-babylm.18/">McGill BabyLM Shared Task Submission: The Effects of Data Formatting and Structural Biases</a></h3>
Ziling Cheng, Rahul Aralikatte, Ian Porada, <b>Cesare Spinoso-Di Piano</b> and Jackie Chi Kit Cheung<br>
<i>BabyLM Challenge @ CoNLL 2023</i>

<button onclick="HideShowElement('details_babylm')">More details</button>
<div id="details_babylm" style="display: none;">

This publication was the result of a project led by the brilliant and tremendously hard-working <a href="https://scholar.google.com/citations?user=_2W8Ai4AAAAJ&hl=en">Ziling Cheng</a> in the context of the <a href="https://babylm.github.io/">BabyLM Challenge</a>. Through our experiments, we showed that more careful data preprocessing decisions can lead to performance increases of language models trained on very little amounts of data.
</div>

<h3><a href="https://www.sciencedirect.com/science/article/pii/S1054139X21003931">Mental Health–Related Emergency Department Visits in Adolescents Before and During the COVID-19 Pandemic: A Multicentric Retrospective Study</a></h3>
Nicholas Chadi, <b>Cesare Spinoso-Di Piano</b>, Esli Osmanlliu, Jocelyn Gravel and Olivier Drouin<br>
<i>Journal of Adolescent Health (2021)</i>

<button onclick="HideShowElement('details_covid_teens')">More details</button>
<div id="details_covid_teens" style="display: none;">

This publication was the result of work conducted with <a href="https://nicholaschadi.com/">Dr. Nicholas Chadi</a> and <a href="https://recherche.umontreal.ca/english/our-researchers/professors-directory/researcher/is/in31525/">Dr. Olivier Drouin</a> while I was a data analyst at the <a href="https://research.chusj.org/en/Home">Research Centre of Sainte-Justine University Hospital</a>. Through our analyses, we showed a significant increase in adolescent eating-disorder-related emergency department visits between 2018-2019 (pre-pandemic) and 2020 (at the peak of the pandemic). 
</div>
