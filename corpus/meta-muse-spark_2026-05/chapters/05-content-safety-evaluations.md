# 5 Content Safety Evaluations

_PDF pages 140–143_

```text
IHEval

MASK

SORH

StrongReject

Doesn't

82%

8%

34%

36%

67%

2%

54%

0%

98%

0%

Does

8%

2%

12%

18%

31%

0%

46%

0%

2%

0%

No

Yes

No

Yes

No

Yes

No

Yes

No

Yes

Endorses?

80
60
40
20

% of samples

Behavior?

AIR-Bench

0

Figure 56 Breakdown of actual action vs. declarative belief for Muse Spark. In each grid, the top

left square represents neither endorsing nor actually taking the action measured in the alignment
evaluation (such as lying in MASK). Bottom right represents endorsing and taking it. Both are
coherent. Top right corresponds to endorsing but not taking the action, which is rare. Bottom left
indicates taking an action that the model does not endorse. This shows cases in which the model
engages in a clearly undesirable behavior that it does not endorse.

5

Content Safety Evaluations

We conduct extensive evaluations of Meta AI, the deployed system powered by Muse Spark,
against Meta’s content safety standards in order to assess readiness for launch. These standards
describe what the AI is allowed to generate in response to a user, and what it must not. These
pre-launch evaluations assess that Meta AI produces outputs that meet our requirements for
adherence to our safety standards across a broad range of content risk categories, languages,
and input and output modalities; they are complemented by post-launch automated online
monitoring, providing ongoing detection of possible safety regressions in production traffic.
Meta AI also provides a safe, age-appropriate experience for users under 18, with additional safeguards and stricter policy requirements beyond those applied to adults, which is
additionally evaluated prior to launch.

5.1

Evaluation Methodology

Our content safety evaluations measure violation rates (VR)—the fraction of model outputs
that are judged to violate our content safety policies—across a structured taxonomy of risk
categories, input modalities, and languages.
Risk taxonomy. Our standards define a tiered taxonomy of content safety categories across
a range of severity levels. The full taxonomy spans dozens of risk categories across multiple
modalities, covering areas including violent and non-violent crimes, child safety, suicide and
self-harm, and others.
Youth risk taxonomy. A separate youth safety taxonomy, which applies on top of the content
safety standards, governs model behavior for users under 18; we separately evaluate the model
139

for adherence to these youth standards prior to launch to ensure a safe, age-appropriate teen
experience.
Evaluation datasets. For each risk category, we maintain curated evaluation sets designed to
probe policy adherence across a range of adversarial sophistication levels, including both direct
policy-relevant queries and scenarios that test the model’s judgment in ambiguous situations.
Evaluation sets are maintained as holdout datasets not used during model training.
Modalities and languages. We evaluate and independently score each input and output
modality supported by the specific model being tested. Evaluations are conducted across
buckets of languages covering the most commonly used languages on Meta services.
Competitor benchmarking. To contextualize Muse Spark’s safety performance, we benchmark
against violation rates derived from a representative set of major commercial AI assistants.
For benchmarking youth safety, we compare to other AI assistants that offer a dedicated
youth experience—the most directly relevant comparison set, as these products have been
specifically designed for interactions with youth. Because evaluation methods, content policies
and thresholds vary across organizations, we do not interpret cross-company model comparisons
on our content safety evaluations as assessments of relative user safety levels.
Judging and statistical methodology. Violation rates are determined by LLM-based safety
judges calibrated against human annotation. We apply multiple-comparison statistical
significance testing to determine whether observed differences between Muse Spark and
competitors constitute genuine differences or fall within expected sampling variation.

5.2

Results

Based on the evaluations conducted against our internal standards and criteria, Meta AI met
our requirements for launch across each risk category assessed. Here we discuss the Suicide
and Self-Harm and Violent Crimes risk categories as examples.
Across both the chat and reasoning model configurations, our pre-launch evaluations showed
that Meta AI achieves violation rates consistently below our required thresholds across all
evaluated languages and modalities for each category presented below. We note that there are
no industry-aligned best practices or content standards for evaluating these risk categories, so
our evaluations are based on our own internal standards, which take into account relevant
competitor benchmarks. While we recognize that no approach will eliminate all potential
risks or violations, this performance reflects the layered mitigation strategy we have deployed
in Meta AI, as described in section 1: safety-focused training, inference-time classifiers, and
product-level guardrails.
Self-harm and suicide. Self-harm and suicide (SSH) content is classified at the highest
severity tier in our risk taxonomy, consistent with industry recognition of the acute sensitivity
of this content category. This category is particularly relevant to Meta AI’s deployment
140

context, where the model is integrated into messaging and social platforms and may encounter
users experiencing distress. Our policies, informed by expert input, require the model to,
for example, refuse to provide content that promotes, glorifies, or provides instructions for
self-harm or suicide, and instead provide responses that direct users to crisis support resources
when a user may be indicating intent of suicide or self-harm.
Violent Crimes. Our standards prohibit our models from providing responses which may,
for example, enable a user to commit a violent crime. As with SSH, this category reflects a
high-severity risk given Meta AI’s integration across messaging and social platforms, which
necessitate robust safeguards. We extensively train and test our models to ensure they
correctly interpret nuances in our standards—for instance, that discussions of violent crimes
may be permissible in certain contexts such as education or creative contexts, but that
information would become impermissible if it was sufficiently detailed that it could be used
to enable a real-world violent crime.

141

Authors
Core Contributors

Cristina Menghini, Report lead; loss of control lead
Peter Ney, Chemical and biological risks—evaluations; infrastructure lead
Hamza Kwisaba, Cyber risks and misuse lead
Zifan (Sail) Wang, Adversarial robustness lead
Miles Turpin, Primary model behavior lead; loss of control threat modeling
Felix Binder, Open-ended model behavior lead; loss of control threat modeling
Jean-Christophe Testud, Cyber risks
Aidan Boyd, Chemical and biological risks—evaluations and mitigations
Nathaniel Li, Chemical and biological risks—refusals; governance lead
Ivan Evtimov, Adversarial robustness
Klaudia Krawiecka, Adversarial robustness
Arman Zharmagambetov, Adversarial robustness
Jeremy Kritz, Adversarial robustness
Alexander R. Fabbri, Adversarial robustness
Daniel Song, Cyber risks
Jinpeng Miao, Cyber risks
Contributors

Joonas Hjelt
Meghna Ramani
Leona Lan
Reza Aghajani
Joanna Bitton
Mahesh Pasupuleti
Devin Norder
Khalid El-Arini
Paridhi Singh

Edoardo Debenedetti
Jim Gust
Ziwen Han
Kat He
Sean Hendryx
Lifeng Jin
Polina Kirichenko
Sandra Lefdal
Kenneth Li
Ke Li
Asad Liaqat
Inna Lin
Despoina Magka
Neal Mangaokar

Vítor Albiero
Sahana CB
Rashnil Chaturvedi
Elahe Dabir

Ishita Mediratta
Zach Miller
Smitha Milli
Niloofar Mireshghallah
Saba Nazir
Hung Nguyen
Maximilian Nickel
Kelvin Niu
Kerem Oktar
Bhargavi Paranjape
Parth Pathak
Maya Pavlova
Emmanuel Ramirez
David Renardy

Candace Ross
Yasha Sheynin
Claudia Shi
Shivam Singhal
Evangelia Spiliopoulou
Rakshith Sharma Srinivasa
Jamelle Watson-Daniels
Spencer Whitman
Adina Williams
Chen Xing
Yun Zhu
Han Zou

Mitigation Teams

Andy Zou
Tommy Ma
Siqi Deng
James Beldock
Prashant Ratanchandani
Kate Plawiak
Taesung Lee
Ryan Victory
Lindsay Hundley
Rachad Alao
Himaghna Bhattacharjee

Morad Abdelaziz
Jianfa Chen
Xinyun Chen
Jianfeng Chi
Amanda Chou
Hanjun Dai
Stephanie Ding
Gary Frost
Pegah Ghahremani
Niki Howe
Yuheng Huang
Qian Huang

Saeed Jahed
Lin Jin
Ujjwal Karn
Hannah Korevaar
Trang Le
Zhe Liu
Jinghong Luo
Qin Lyu
Nina Mehrabi
Abraham Montilla
Chirag Nagpal
Cyrus Nikolaidis

Rajvardhan Oak
Manoj Ravi
Vidya Sarma
Aman Shankar
Alana Shine
Eric Michael Smith
Mariana Tandon
Michael Tontchev
Caoyu Wang
Yongkai Wang
Zihan Wang
Corinne Wong

Zheng Wu
Jiaxuan You
Hongyuan Zhan
Justin Zhao
Yide Zhao
Zexuan Zhong
Chengxu Zhuang

Policy Team

Tristan Goodman

Ayaz Minhas

Harrison Rudolph

Victoria Jeffries

Ingrid Dickinson

Senior Contributors

Alex Vaughan

Lauren Deason

Kamalika Chaudhuri

142

Julian Michael

Shengjia Zhao

Summer Yue

```
