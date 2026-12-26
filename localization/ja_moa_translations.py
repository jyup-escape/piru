"""Reviewed Japanese translations for substance mechanism prose.

Keys are exact English mechanismOfAction summary/description strings. These are
kept separate from general UI translations because their source prose comes from
the curated pharmacology database. Mechanistic uncertainty and model limitations
must remain visible in Japanese.

Terminology references:
- Japanese Pharmaceutical Society, drug receptors / agonists:
  https://www.pharm.or.jp/words/word00963.html
- Japanese Neuropsychopharmacology Society, SSRI terminology:
  https://www.jsnp-org.jp/news/img/guidelines_20251101.pdf
- Japanese Society of Psychiatry and Neurology, pharmacological terminology:
  https://www.jspn.or.jp/modules/advocacy/index.php?content_id=83
- PMDA package inserts use 薬物動態, 消失半減期, 活性代謝物, 禁忌, and 相互作用;
  receptor-occupancy usage is also present in PMDA clinical-pharmacology reviews:
  https://www.pmda.go.jp/drugs/2019/P20190704001/400093000_30100AMX00007000_K101_1.pdf
- PMDA prescribing information example with 活性代謝物 and 薬物動態:
  https://www.pmda.go.jp/PmdaSearch/iyakuDetail/ResultDataSetPDF/830001_6250019F1152_1_10
"""

# English source prose -> Japanese. Keep identifiers, units, receptor labels,
# confidence qualifiers, and route-specific caveats faithful to the source.
# An empty string is awaiting its translation and shows in English (see ja_fill.py).
# The formatter is off: each new translation keeps its own line below the English.
# fmt: off
JA_MOA = {
    "Non-Selective Adenosine Receptor Antagonist": "非選択的アデノシン受容体拮抗薬",
    "Competitively antagonizes adenosine A1 and A2A receptors. Adenosine normally promotes sleep and suppresses arousal; blocking its receptors increases wakefulness and alertness. A2A antagonism in the striatum indirectly enhances dopaminergic signaling. At supratherapeutic doses it also inhibits phosphodiesterases (raising intracellular cAMP), but this effect is minor at normal dietary doses.": "アデノシンA1およびA2A受容体を競合的に拮抗します。通常、アデノシンは睡眠を促し覚醒を抑えるため、その受容体を遮断すると覚醒と注意力が高まります。線条体でのA2A受容体拮抗は、ドパミン作動性シグナルを間接的に増強します。治療用量を超える用量ではホスホジエステラーゼも阻害して細胞内cAMPを増加させますが、通常の食事摂取量ではこの作用は小さいです。",
    "NMDA Receptor Antagonist (Open-Channel Blocker)": "NMDA受容体拮抗薬（開口チャネル遮断薬）",
    "Binds inside the NMDA receptor's open pore, so it blocks channels that are already active, preferentially those on tonically firing inhibitory interneurons. Removing that inhibition disinhibits cortical pyramidal cells and produces a glutamate surge, which is a different account of the effect than simple receptor blockade. Downstream AMPA activation and mTOR signaling are the leading explanation for the antidepressant response, which outlasts the drug itself by days. The S-enantiomer is several times more potent at NMDA than the R.": "NMDA受容体の開口孔内に結合し、すでに活性化しているチャネルを遮断します。特に、持続的に発火する抑制性介在ニューロン上のチャネルに作用します。その抑制が取り除かれると皮質の錐体細胞に対する脱抑制が起こり、グルタミン酸が急増します。これは単純な受容体遮断とは異なる作用機序の説明です。その下流にあるAMPA受容体の活性化とmTORシグナル伝達が、薬自体の作用が切れた後も数日続く抗うつ反応の有力な説明とされます。S体はNMDA受容体に対してR体より数倍強い効力を示します。",
    "AMP-Activated Protein Kinase (AMPK) Activator": "AMP活性化プロテインキナーゼ（AMPK）活性化薬",
    "Exact mechanism not fully established. Inhibits mitochondrial respiratory complex I, raising the cellular AMP:ATP ratio, which activates AMP-activated protein kinase (AMPK). AMPK activation suppresses hepatic gluconeogenesis and improves peripheral insulin sensitivity. Does not stimulate insulin secretion and does not cause hypoglycemia when used alone. May also modulate the gut microbiome and raise GLP-1 levels.": "正確な作用機序は完全には確立されていません。ミトコンドリア呼吸鎖複合体Iを阻害して細胞内AMP／ATP比を上昇させ、AMP活性化プロテインキナーゼ（AMPK）を活性化します。AMPKの活性化は肝糖新生を抑制し、末梢のインスリン感受性を改善します。インスリン分泌を刺激せず、単独使用では低血糖を起こしません。腸内細菌叢を調節し、GLP-1濃度を上昇させる可能性もあります。",
    "Activates GLP-1 receptors, increasing glucose-dependent insulin secretion and slowing gastric emptying.": "GLP-1受容体を活性化し、血糖依存性のインスリン分泌を促進するとともに、胃排出を遅らせます。",
    "Closes ATP-sensitive potassium channels on pancreatic beta cells, increasing insulin release.": "膵β細胞のATP感受性カリウムチャネルを閉鎖し、インスリン分泌を増加させます。",
    "Inhibits the sodium-glucose cotransporter 2 in the kidneys, increasing urinary glucose excretion.": "腎臓のナトリウム・グルコース共輸送体2（SGLT2）を阻害し、尿中へのグルコース排泄を増加させます。",
    "Sodium-glucose co-transporter 2 (SGLT2) is the predominant transporter responsible for reabsorption of glucose from the glomerular filtrate back into the circulation. Empagliflozin is an inhibitor of SGLT2. By inhibiting SGLT2, empagliflozin reduces renal reabsorption of filtered glucose and lowers the renal threshold for glucose, and thereby increases urinary glucose excretion.": "ナトリウム・グルコース共輸送体2（SGLT2）は、糸球体濾液から循環血中へのグルコース再吸収を担う主要な輸送体です。エンパグリフロジンはSGLT2阻害薬であり、濾過されたグルコースの腎再吸収を減らして腎性グルコース閾値を下げ、尿中グルコース排泄を増加させます。",
    "HMG-CoA Reductase Inhibitor (Statin)": "HMG-CoA還元酵素阻害薬（スタチン）",
    "Competitively inhibits 3-hydroxy-3-methylglutaryl-coenzyme A (HMG-CoA) reductase, the rate-limiting enzyme in hepatic cholesterol synthesis. Reduced intracellular cholesterol upregulates LDL receptor expression on hepatocytes, increasing LDL clearance from the blood. Also produces pleiotropic effects including improved endothelial function and anti-inflammatory activity.": "肝臓でのコレステロール合成の律速酵素である3-ヒドロキシ-3-メチルグルタリルCoA（HMG-CoA）還元酵素を競合的に阻害します。細胞内コレステロールの減少により肝細胞のLDL受容体発現が増え、血中からのLDL除去が促進されます。内皮機能の改善や抗炎症作用など、多面的な作用も示します。",
    "Angiotensin-Converting Enzyme (ACE) Inhibitor": "アンジオテンシン変換酵素（ACE）阻害薬",
    "Inhibits angiotensin-converting enzyme (ACE), preventing the conversion of angiotensin I to angiotensin II, a potent vasoconstrictor. Also reduces degradation of bradykinin, a vasodilator. The net effect is decreased peripheral vascular resistance, reduced aldosterone secretion, and lower blood pressure. ACE inhibitors also reduce cardiac remodeling after myocardial infarction.": "アンジオテンシン変換酵素（ACE）を阻害し、強力な血管収縮物質であるアンジオテンシンIからアンジオテンシンIIへの変換を妨げます。また、血管拡張物質ブラジキニンの分解も抑制します。その結果、末梢血管抵抗とアルドステロン分泌が低下し、血圧が下がります。ACE阻害薬は心筋梗塞後の心リモデリングも抑制します。",
    "Blocks angiotensin II from binding to its receptor, stopping the vasoconstriction it causes.": "アンジオテンシンIIの受容体への結合を遮断し、それによる血管収縮を抑えます。",
    "Angiotensin II is a potent vasoconstrictor, the primary vasoactive hormone of the renin-angiotensin system, and an important component in the pathophysiology of hypertension. It also stimulates aldosterone secretion by the adrenal cortex. Losartan and its principal active metabolite block the vasoconstrictor and aldosterone-secreting effects of angiotensin II by selectively blocking the binding of angiotensin II to the AT 1 receptor found in many tissues, (e.g., vascular smooth muscle, adrenal gland). There is also an AT 2 receptor found in many tissues but it is not known to be associated with cardiovascular homeostasis. Neither losartan nor its principal active metabolite exhibits any partial agonist activity at the AT 1 receptor, and both have much greater affinity (about 1000-fold) for the AT 1 receptor than for the AT 2 receptor. In vitro binding studies indicate that losartan is a reversible, competitive inhibitor of the AT 1 receptor.": "アンジオテンシンIIは強力な血管収縮物質であり、レニン・アンジオテンシン系の主要な血管作動性ホルモンとして、高血圧の病態に重要な役割を果たします。また、副腎皮質からのアルドステロン分泌を刺激します。ロサルタンおよびその主活性代謝物は、多くの組織（血管平滑筋、副腎など）に存在するAT1受容体へのアンジオテンシンIIの結合を選択的に遮断し、血管収縮作用とアルドステロン分泌作用を阻害します。AT2受容体も多くの組織に存在しますが、心血管系の恒常性との関連は明らかではありません。ロサルタンと主活性代謝物はいずれもAT1受容体で部分作動薬としての作用を示さず、AT2受容体よりAT1受容体に対して約1,000倍高い親和性を持ちます。In vitro結合試験では、ロサルタンはAT1受容体の可逆的競合阻害薬であることが示されています。",
    "Calcium Channel Blocker (Dihydropyridine)": "カルシウムチャネル遮断薬（ジヒドロピリジン系）",
    "Blocks L-type voltage-gated calcium channels in vascular smooth muscle, reducing calcium influx and causing vasodilation. Primarily acts on arterial smooth muscle with minimal cardiac effects at therapeutic doses. Reduces peripheral vascular resistance and blood pressure.": "血管平滑筋のL型電位依存性カルシウムチャネルを遮断し、カルシウム流入を減らして血管を拡張させます。主に動脈平滑筋に作用し、治療用量では心臓への作用は小さいです。末梢血管抵抗と血圧を低下させます。",
    "Blocks beta-1 adrenergic receptors in the heart, reducing heart rate and contraction force.": "心臓のβ1アドレナリン受容体を遮断し、心拍数と収縮力を低下させます。",
    "Lopressor is a beta 1 -selective (cardioselective) adrenergic receptor blocker. This preferential effect is not absolute, however, and at higher plasma concentrations, Lopressor also inhibits beta 2 -adrenoreceptors, chiefly located in the bronchial and vascular musculature. Clinical pharmacology studies have demonstrated the beta-blocking activity of metoprolol, as shown by (1) reduction in heart rate and cardiac output at rest and upon exercise, (2) reduction of systolic blood pressure upon exercise, (3) inhibition of isoproterenol-induced tachycardia, and (4) reduction of reflex orthostatic tachycardia.": "Lopressorはβ1選択性（心臓選択性）のアドレナリン受容体遮断薬です。ただし、この選択性は絶対的ではなく、血漿中濃度が高くなると、主に気管支および血管の筋組織に存在するβ2アドレナリン受容体も阻害します。臨床薬理試験では、安静時および運動時の心拍数と心拍出量の低下、運動時の収縮期血圧の低下、イソプロテレノール誘発性頻脈の抑制、起立時反射性頻脈の抑制により、メトプロロールのβ遮断作用が示されています。",
    "β-Adrenergic Receptor Antagonist": "βアドレナリン受容体拮抗薬",
    "Competitively blocks β-adrenergic receptors, preventing the effects of catecholamines. β1-selective agents primarily reduce heart rate and cardiac contractility. Non-selective agents also block β2 receptors in bronchial smooth muscle and peripheral vasculature. Used for hypertension, arrhythmias, heart failure, and performance anxiety.": "βアドレナリン受容体を競合的に遮断し、カテコールアミンの作用を妨げます。β1選択的薬は主に心拍数と心収縮力を低下させます。非選択的薬は気管支平滑筋および末梢血管のβ2受容体も遮断します。高血圧、不整脈、心不全、パフォーマンス不安に用いられます。",
    "Irreversible Cyclooxygenase (COX) Inhibitor": "不可逆的シクロオキシゲナーゼ（COX）阻害薬",
    "Irreversibly inhibits cyclooxygenase enzymes by acetylating a serine residue in the active site. COX-1 inhibition in platelets prevents thromboxane A2 synthesis, irreversibly blocking platelet aggregation for the platelet's lifetime (7-10 days). COX-2 inhibition reduces prostaglandin synthesis, providing anti-inflammatory, analgesic, and antipyretic effects. The irreversible (covalent acetylation) mechanism is pharmacologically distinctive among NSAIDs.": "活性部位のセリン残基をアセチル化してシクロオキシゲナーゼを不可逆的に阻害します。血小板のCOX-1阻害はトロンボキサンA2合成を妨げ、血小板の寿命（7～10日）にわたり血小板凝集を不可逆的に阻害します。COX-2阻害はプロスタグランジン合成を減らし、抗炎症、鎮痛、解熱作用をもたらします。この不可逆的（共有結合性アセチル化）機序はNSAIDの中でも薬理学的に特徴的です。",
    "Vitamin K Epoxide Reductase Inhibitor (Anticoagulant)": "ビタミンKエポキシド還元酵素阻害薬（抗凝固薬）",
    "Inhibits vitamin K epoxide reductase (VKORC1), preventing recycling of vitamin K to its active reduced form. Reduced vitamin K is required for post-translational gamma-carboxylation of clotting factors II, VII, IX, and X, as well as anticoagulant proteins C and S. The anticoagulant effect is delayed (3-5 days) until pre-existing carboxylated clotting factors are cleared.": "ビタミンKエポキシド還元酵素（VKORC1）を阻害し、ビタミンKが活性型の還元型へ再生されるのを妨げます。還元型ビタミンKは、凝固因子II、VII、IX、Xおよび抗凝固タンパク質C、Sの翻訳後γ-カルボキシル化に必要です。既存のカルボキシル化凝固因子が消失するまで抗凝固作用の発現は遅れ（3～5日）、その後に効果が現れます。",
    "Directly inhibits factor Xa, blocking a step in the blood clotting cascade.": "第Xa因子を直接阻害し、血液凝固カスケードの一段階を遮断します。",
    "Binds the benzodiazepine site of GABA-A receptors containing the alpha-1 subunit, enhancing GABA's inhibitory action.": "α1サブユニットを含むGABA-A受容体のベンゾジアゼピン結合部位に結合し、GABAの抑制作用を増強します。",
    "Melatonin MT1/MT2 Receptor Agonist": "メラトニンMT1／MT2受容体作動薬",
    "Activates melatonin MT1 and MT2 receptors in the suprachiasmatic nucleus (SCN), the master circadian clock. MT1 activation suppresses SCN neuronal firing, promoting sleep onset; MT2 activation shifts circadian phase, entraining the sleep-wake cycle. Endogenous melatonin is secreted by the pineal gland in response to darkness, and exogenous melatonin mimics this signal.": "概日リズムの中枢である視交叉上核（SCN）のメラトニンMT1およびMT2受容体を活性化します。MT1活性化はSCNニューロンの発火を抑えて入眠を促し、MT2活性化は概日位相を変化させて睡眠・覚醒周期を同調させます。内因性メラトニンは暗期に松果体から分泌され、外因性メラトニンはこのシグナルを模倣します。",
    "Serotonin Antagonist and Reuptake Inhibitor (SARI)": "セロトニン拮抗・再取り込み阻害薬（SARI）",
    "Combines serotonin 5-HT2A receptor antagonism with serotonin reuptake inhibition (SERT blockade). The 5-HT2A antagonism predominates at lower doses, producing anxiolytic and sleep-promoting effects, while at higher antidepressant doses SERT inhibition enhances serotonergic neurotransmission. Also blocks α1-adrenergic and histamine H1 receptors, contributing to sedation.": "セロトニン5-HT2A受容体拮抗作用とセロトニン再取り込み阻害（SERT遮断）を併せ持ちます。低用量では5-HT2A受容体拮抗作用が優位となり、抗不安作用や睡眠促進作用を示します。より高い抗うつ用量ではSERT阻害がセロトニン神経伝達を増強します。α1アドレナリン受容体およびヒスタミンH1受容体も遮断し、鎮静に寄与します。",
    "Serotonin-Dopamine Antagonist (Second-Generation Antipsychotic)": "セロトニン・ドパミン拮抗薬（第二世代抗精神病薬）",
    "Antagonizes both dopamine D2 and serotonin 5-HT2A receptors. The 5-HT2A antagonism modulates dopamine release in the nigrostriatal pathway, reducing extrapyramidal side effects compared to first-generation agents. May improve negative symptoms and cognitive function. Individual agents differ in their affinity for additional receptors including H1, α1, and muscarinic receptors.": "ドパミンD2受容体とセロトニン5-HT2A受容体の両方を拮抗します。5-HT2A受容体拮抗作用は黒質線条体系のドパミン放出を調節し、第一世代薬と比べて錐体外路症状を減らします。陰性症状や認知機能を改善する可能性があります。H1、α1、ムスカリン受容体などへの親和性は薬ごとに異なります。",
    "Noradrenergic and Specific Serotonergic Antidepressant (NaSSA)": "ノルアドレナリン作動性・特異的セロトニン作動性抗うつ薬（NaSSA）",
    "Blocks presynaptic α2-adrenergic autoreceptors and heteroreceptors, increasing norepinephrine and serotonin release. Simultaneously blocks 5-HT2A, 5-HT2C, and 5-HT3 receptors, directing serotonergic activity through 5-HT1A receptors. Potent histamine H1 antagonism produces marked sedation and appetite stimulation, particularly at lower doses where antihistaminic effects predominate.": "シナプス前α2アドレナリン自己受容体およびヘテロ受容体を遮断し、ノルアドレナリンとセロトニンの放出を増加させます。同時に5-HT2A、5-HT2C、5-HT3受容体を遮断し、セロトニン作動性活性を5-HT1A受容体経路へ導きます。強いヒスタミンH1受容体拮抗作用により、顕著な鎮静と食欲増進をもたらします。特に低用量では抗ヒスタミン作用が優位となります。",
    "Wakefulness-Promoting Agent (Atypical Stimulant)": "覚醒促進薬（非定型精神刺激薬）",
    "Mechanism not fully established. Weakly inhibits the dopamine transporter (DAT), increasing extracellular dopamine; this is the only well-validated direct molecular target. Downstream of this it activates hypothalamic orexin/hypocretin neurons and raises histamine release in the tuberomammillary nucleus, both promoting wakefulness, and indirectly modulates norepinephrine, serotonin, and glutamate/GABA balance. Unlike amphetamines, it does not significantly release catecholamines.": "作用機序は完全には確立されていません。ドパミントランスポーター（DAT）を弱く阻害して細胞外ドパミンを増加させることが、十分に検証された唯一の直接的な分子標的です。その下流で視床下部のオレキシン／ヒポクレチンニューロンを活性化し、結節乳頭核でのヒスタミン放出を増加させます。いずれも覚醒を促進します。また、ノルアドレナリン、セロトニン、グルタミン酸／GABAのバランスを間接的に調節します。アンフェタミンとは異なり、カテコールアミンを顕著には放出させません。",
    "Binds the alpha2-delta subunit of voltage-gated calcium channels, reducing neurotransmitter release.": "電位依存性カルシウムチャネルのα2δサブユニットに結合し、神経伝達物質の放出を減少させます。",
    "Lyrica (pregabalin) binds with high affinity to the alpha 2 -delta site (an auxiliary subunit of voltage-gated calcium channels) in central nervous system tissues. Although the mechanism of action of pregabalin has not been fully elucidated, results with genetically modified mice and with compounds structurally related to pregabalin (such as gabapentin) suggest that binding to the alpha 2 -delta subunit may be involved in pregabalin's anti-nociceptive and antiseizure effects in animals. In animal models of nerve damage, pregabalin has been shown to reduce calcium-dependent release of pro-nociceptive neurotransmitters in the spinal cord, possibly by disrupting alpha 2 -delta containing-calcium channel trafficking and/or reducing calcium currents.": "Lyrica（プレガバリン）は、中枢神経系組織において電位依存性カルシウムチャネルの補助サブユニットであるα2δ部位に高い親和性で結合します。プレガバリンの作用機序は完全には解明されていませんが、遺伝子改変マウスおよびガバペンチンなどの構造類縁化合物を用いた結果から、α2δサブユニットへの結合が動物での侵害受容抑制作用および抗けいれん作用に関与する可能性が示唆されています。神経損傷動物モデルでは、脊髄における侵害受容促進性神経伝達物質のカルシウム依存性放出を減少させました。α2δ含有カルシウムチャネルの輸送を妨げること、および／またはカルシウム電流を減少させることによる可能性があります。",
    "The precise mechanism of action of eszopiclone as a hypnotic is unknown, but its effect is believed to result from its interaction with GABA-receptor complexes at binding domains located close to or allosterically coupled to benzodiazepine receptors. Eszopiclone is a nonbenzodiazepine hypnotic that is a pyrrolopyrazine derivative of the cyclopyrrolone class with a chemical structure unrelated to pyrazolopyrimidines, imidazopyridines, benzodiazepines, barbiturates, or other drugs with known hypnotic properties.": "エスゾピクロンの催眠薬としての正確な作用機序は不明ですが、ベンゾジアゼピン受容体に近接する、またはアロステリックに連関する結合部位でGABA受容体複合体と相互作用することによると考えられています。エスゾピクロンは非ベンゾジアゼピン系催眠薬であり、シクロピロロン系のピロロピラジン誘導体です。ピラゾロピリミジン、イミダゾピリジン、ベンゾジアゼピン、バルビツール酸系など、既知の催眠薬とは化学構造が異なります。",
    "GABA-A Positive Allosteric Modulator (Cyclopyrrolone)": "GABA-A受容体陽性アロステリック調節薬（シクロピロロン系）",
    "A cyclopyrrolone that binds the benzodiazepine site of the GABA-A receptor as a full agonist at that site, potentiating GABA-mediated inhibition. Its binding is unselective across receptors containing the α1, α2, α3 and α5 subunits, so the pharmacology resembles a benzodiazepine's rather than the α1-preferring profile of zolpidem. The active metabolite desmethylzopiclone is a partial agonist with predominantly anxiolytic properties.": "シクロピロロン系薬であり、GABA-A受容体のベンゾジアゼピン結合部位に完全作動薬として結合し、GABAを介する抑制作用を増強します。α1、α2、α3、α5サブユニットを含む受容体に対する結合選択性はなく、α1選択性を示すゾルピデムよりもベンゾジアゼピンに近い薬理プロフィールを持ちます。活性代謝物デスメチルゾピクロンは部分作動薬で、主に抗不安作用を示します。",
    "Alpha-2 adrenoceptor agonist acting presynaptically and postjunctionally in the spinal cord on pain signal transmission.": "α2アドレナリン受容体作動薬です。脊髄でシナプス前およびシナプス後に作用し、痛みの伝達を調節します。",
    "Phosphodiesterase Type 5 (PDE5) Inhibitor": "ホスホジエステラーゼ5型（PDE5）阻害薬",
    "Selectively inhibits phosphodiesterase type 5 (PDE5), preventing degradation of cyclic GMP (cGMP) in smooth muscle. In the corpus cavernosum, sexual stimulation releases nitric oxide, which raises cGMP, causing smooth-muscle relaxation and increased blood flow; by blocking cGMP breakdown, the erectile response is enhanced and prolonged. The same mechanism underlies its use in pulmonary arterial hypertension.": "ホスホジエステラーゼ5型（PDE5）を選択的に阻害し、平滑筋内での環状GMP（cGMP）の分解を妨げます。海綿体では性的刺激により一酸化窒素が放出され、cGMPが増加して平滑筋が弛緩し、血流が増えます。cGMPの分解を阻害することで勃起反応が増強・持続します。肺動脈性肺高血圧症への使用も同じ機序によります。",
    "Proton Pump Inhibitor (PPI)": "プロトンポンプ阻害薬（PPI）",
    "Irreversibly inhibits the hydrogen-potassium ATPase (H⁺/K⁺ ATPase, the proton pump) on the luminal surface of gastric parietal cells. This blocks the final step of acid secretion regardless of the stimulus, producing a profound and long-lasting reduction in gastric acid production. Requires activation in the acidic environment of the parietal cell canaliculus.": "胃壁細胞の管腔側表面にある水素・カリウムATPアーゼ（H⁺/K⁺ ATPase、プロトンポンプ）を不可逆的に阻害します。刺激の種類にかかわらず胃酸分泌の最終段階を遮断し、胃酸産生を強力かつ持続的に抑制します。壁細胞の分泌細管内の酸性環境で活性化される必要があります。",
    "Thyroid Hormone Replacement (T4)": "甲状腺ホルモン補充薬（T4）",
    "Synthetic thyroxine (T4) converted to the more active triiodothyronine (T3) by peripheral deiodinase enzymes. T3 binds nuclear thyroid hormone receptors, modulating gene transcription to raise basal metabolic rate, cardiac output, oxygen consumption, and protein synthesis. Replaces deficient endogenous thyroid hormone in hypothyroidism.": "合成チロキシン（T4）であり、末梢の脱ヨウ素酵素によって、より活性の高いトリヨードチロニン（T3）に変換されます。T3は核内甲状腺ホルモン受容体に結合し、遺伝子転写を調節して基礎代謝率、心拍出量、酸素消費量、タンパク質合成を高めます。甲状腺機能低下症で不足する内因性甲状腺ホルモンを補充します。",
    "Glucocorticoid Receptor Agonist": "糖質コルチコイド受容体作動薬",
    "Binds to intracellular glucocorticoid receptors, which translocate to the nucleus and modulate gene transcription. Upregulates anti-inflammatory proteins (lipocortins, IL-10) and downregulates pro-inflammatory mediators (cytokines, prostaglandins, leukotrienes). Also suppresses immune cell activation and migration. Metabolic effects include increased gluconeogenesis and altered fat distribution.": "細胞内糖質コルチコイド受容体に結合すると、受容体は核内へ移行して遺伝子転写を調節します。抗炎症タンパク質（リポコルチン、IL-10）の発現を増やし、炎症促進メディエーター（サイトカイン、プロスタグランジン、ロイコトリエン）の発現を抑えます。また、免疫細胞の活性化と遊走も抑制します。代謝作用には糖新生の増加や脂肪分布の変化が含まれます。",
    "Serotonin 5-HT3 Receptor Antagonist (Antiemetic)": "セロトニン5-HT3受容体拮抗薬（制吐薬）",
    "Selectively antagonizes serotonin 5-HT3 receptors, ligand-gated cation channels located on vagal afferents in the GI tract and in the chemoreceptor trigger zone (area postrema). Blocking 5-HT3 activation by serotonin released from enterochromaffin cells prevents initiation of the vomiting reflex. Has negligible activity at dopamine, histamine, and muscarinic receptors.": "消化管の迷走神経求心路および化学受容器引金帯（最後野）に存在するリガンド作動性陽イオンチャネル、セロトニン5-HT3受容体を選択的に拮抗します。腸クロム親和性細胞から放出されたセロトニンによる5-HT3受容体活性化を遮断し、嘔吐反射の開始を防ぎます。ドパミン、ヒスタミン、ムスカリン受容体への作用はごくわずかです。",
    "Inhibits type II 5-alpha-reductase, blocking conversion of testosterone to dihydrotestosterone.": "II型5α還元酵素を阻害し、テストステロンからジヒドロテストステロンへの変換を妨げます。",
    "Blocks the sodium-potassium-chloride cotransporter in the kidney's loop of Henle, increasing excretion of sodium, water, and other electrolytes.": "腎臓のヘンレ係蹄にあるナトリウム・カリウム・塩化物共輸送体を阻害し、ナトリウム、水、その他の電解質の排泄を増やします。",
    "Blocks aldosterone receptors in the kidney, increasing sodium and water excretion while retaining potassium.": "腎臓のアルドステロン受容体を遮断し、カリウムを保持しながらナトリウムと水の排泄を増やします。",
    "Spironolactone and its active metabolites are specific pharmacologic antagonists of aldosterone, acting primarily through competitive binding of receptors at the aldosterone-dependent sodium-potassium exchange site in the distal convoluted renal tubule. Spironolactone causes increased amounts of sodium and water to be excreted, while potassium is retained. Spironolactone acts both as a diuretic and as an antihypertensive drug by this mechanism. It may be given alone or with other diuretic agents that act more proximally in the renal tubule.": "スピロノラクトンおよびその活性代謝物は、アルドステロンに対する特異的な薬理学的拮抗薬です。主に腎遠位曲尿細管のアルドステロン依存性ナトリウム・カリウム交換部位にある受容体へ競合的に結合します。この作用によりナトリウムと水の排泄を増やし、カリウムを保持します。この機序によって利尿薬および降圧薬として作用します。単独でも、腎尿細管のより近位部に作用する他の利尿薬と併用してもかまいません。",
    "Inhibits sodium-chloride reabsorption in the kidneys, increasing excretion of sodium and water.": "腎臓でのナトリウム・塩化物再吸収を阻害し、ナトリウムと水の排泄を増やします。",
    "Centrally-Acting Analgesic and Antipyretic": "中枢性鎮痛・解熱薬",
    "Mechanism remains incompletely understood despite widespread use. Weakly inhibits cyclooxygenase, with a relatively greater effect centrally than peripherally, reducing CNS prostaglandin synthesis and producing antipyresis via the hypothalamus. A proposed (but not fully established) additional mechanism involves the metabolite AM404, which may inhibit endocannabinoid (anandamide) reuptake and weakly engage CB1 and TRPV1 receptors; recent evidence also implicates peripheral voltage-gated sodium channel inhibition by AM404. Lacks significant anti-inflammatory activity.": "広く使用されていますが、作用機序は完全には解明されていません。シクロオキシゲナーゼを弱く阻害し、その作用は末梢より中枢で相対的に強く、中枢神経系でのプロスタグランジン合成を減らして視床下部を介した解熱作用をもたらします。追加機序として、代謝物AM404がエンドカンナビノイド（アナンダミド）の再取り込みを阻害し、CB1およびTRPV1受容体に弱く作用する可能性が提案されていますが、確立されてはいません。近年の知見では、AM404による末梢の電位依存性ナトリウムチャネル阻害も示唆されています。顕著な抗炎症作用はありません。",
    "Cyclooxygenase (COX) Inhibitor (NSAID)": "シクロオキシゲナーゼ（COX）阻害薬（NSAID）",
    "Reversibly inhibits cyclooxygenase enzymes COX-1 and COX-2, reducing the synthesis of prostaglandins from arachidonic acid. COX-2 inhibition mediates anti-inflammatory and analgesic effects, while COX-1 inhibition reduces gastric mucosal protection. Central prostaglandin inhibition contributes to antipyretic effects.": "シクロオキシゲナーゼCOX-1およびCOX-2を可逆的に阻害し、アラキドン酸からのプロスタグランジン合成を抑制します。COX-2阻害が抗炎症作用および鎮痛作用をもたらす一方、COX-1阻害は胃粘膜の保護を弱めます。中枢でのプロスタグランジン阻害も解熱作用に寄与します。",
    "Blocks histamine H1 receptors and muscarinic acetylcholine receptors.": "ヒスタミンH1受容体およびムスカリン性アセチルコリン受容体を遮断します。",
    "Histamine H1 Receptor Inverse Agonist (Second-Generation)": "ヒスタミンH1受容体逆作動薬（第二世代）",
    "Selectively acts as an inverse agonist at peripheral histamine H1 receptors with minimal blood-brain barrier penetration. Provides antiallergic and antipruritic effects without significant sedation or cognitive impairment. Reduced CNS penetration is due to P-glycoprotein efflux at the blood-brain barrier.": "末梢ヒスタミンH1受容体に選択的な逆作動薬として作用し、血液脳関門の通過はごくわずかです。顕著な鎮静や認知機能障害を伴わずに、抗アレルギー作用および止痒作用を示します。中枢神経系への移行が少ないのは、血液脳関門でP糖タンパク質により排出されるためです。",
    "Histamine H1 Receptor Inverse Agonist (First-Generation)": "ヒスタミンH1受容体逆作動薬（第一世代）",
    "Acts as an inverse agonist at histamine H1 receptors, reducing constitutive receptor activity and blocking histamine-mediated signaling. Crosses the blood-brain barrier readily, producing sedation, anxiolysis, and antiemetic activity through central H1 blockade. Most also have significant anticholinergic (muscarinic antagonist) activity.": "ヒスタミンH1受容体の逆作動薬として、受容体の恒常的活性を低下させ、ヒスタミンを介するシグナル伝達を遮断します。血液脳関門を通過しやすく、中枢H1受容体遮断を介して鎮静、抗不安、制吐作用を示します。この世代の薬の多くは、顕著な抗コリン作用（ムスカリン受容体拮抗作用）も有します。",
    "Blocks histamine H1 receptors, with weaker blockade of serotonin 5-HT2A receptors.": "ヒスタミンH1受容体を遮断し、セロトニン5-HT2A受容体もより弱く遮断します。",
    "Selective Serotonin Reuptake Inhibitor (SSRI)": "選択的セロトニン再取り込み阻害薬（SSRI）",
    "Selectively inhibits the serotonin transporter (SERT), blocking the reuptake of serotonin (5-HT) from the synaptic cleft into the presynaptic neuron. This increases serotonin availability at postsynaptic receptors. Therapeutic effects typically require 2–4 weeks as presynaptic 5-HT1A autoreceptors desensitize, allowing sustained serotonergic neurotransmission.": "セロトニントランスポーター（SERT）を選択的に阻害し、シナプス間隙からシナプス前ニューロンへのセロトニン（5-HT）再取り込みを妨げます。これにより、シナプス後受容体で利用可能なセロトニンが増加します。シナプス前5-HT1A自己受容体の脱感作が進み、セロトニン神経伝達が持続的に高まるまでに通常2～4週間を要するため、治療効果の発現には時間がかかります。",
    "Blocks the serotonin transporter, increasing serotonin levels in the synapse.": "セロトニントランスポーターを阻害し、シナプス内のセロトニン濃度を高めます。",
    "GABA-A Positive Allosteric Modulator": "GABA-A受容体陽性アロステリック調節薬",
    "Binds the benzodiazepine site of the GABA-A receptor and enhances the inhibitory effect of GABA, increasing the frequency of chloride-channel opening and neuronal hyperpolarization. This produces anxiolytic, sedative, muscle-relaxant, and anticonvulsant effects. It only potentiates GABA already present rather than opening the channel itself, which is why it is comparatively safe in isolated overdose but dangerous combined with other CNS depressants.": "GABA-A受容体のベンゾジアゼピン結合部位に結合し、GABAの抑制作用を増強することで、塩化物チャネルの開口頻度と神経細胞の過分極を高めます。これにより抗不安、鎮静、筋弛緩、抗けいれん作用を示します。この薬自体がチャネルを開くのではなく、存在するGABAの作用を増強します。このため、単独での過剰摂取では比較的安全性が高い一方、他の中枢神経抑制薬との併用は危険です。",
    "Binds the benzodiazepine site of GABA-A receptors, increasing the effect of GABA.": "GABA-A受容体のベンゾジアゼピン結合部位に結合し、GABAの作用を増強します。",
    "GABA-A Positive Allosteric Modulator (Benzodiazepine)": "GABA-A受容体陽性アロステリック調節薬（ベンゾジアゼピン系）",
    "Binds to the benzodiazepine site at the interface of α and γ subunits on GABA-A receptors, acting as a positive allosteric modulator. Enhances the effect of GABA by increasing the frequency of chloride channel opening, leading to neuronal hyperpolarization and reduced excitability. Produces anxiolytic, sedative, hypnotic, anticonvulsant, and muscle relaxant effects.": "GABA-A受容体のαサブユニットとγサブユニットの境界にあるベンゾジアゼピン結合部位に結合し、陽性アロステリック調節薬として作用します。塩化物チャネルの開口頻度を高めてGABAの作用を増強し、神経細胞を過分極させて興奮性を低下させます。抗不安、鎮静、催眠、抗けいれん、筋弛緩作用を示します。",
    "Binds the benzodiazepine site of the GABA-A receptor and potentiates GABA-mediated chloride conductance, increasing neuronal inhibition. High potency and rapid onset give it strong anxiolytic and panic-suppressing effects with marked sedation. It enhances GABA already present rather than directly gating the channel; tolerance and a pronounced withdrawal syndrome develop with sustained use.": "GABA-A受容体のベンゾジアゼピン結合部位に結合し、GABAを介する塩化物イオン透過を増強して神経抑制を強めます。高い力価と速い効き始めにより、強い抗不安作用およびパニック抑制作用を示す一方、顕著な鎮静も生じます。チャネルを直接開くのではなく、存在するGABAの作用を増強します。継続使用により耐性と顕著な離脱症候群が生じます。",
    "Methylphenidate HCl is a central nervous system (CNS) stimulant.": "メチルフェニデート塩酸塩は中枢神経刺激薬です。",
    "Dopamine-Norepinephrine Reuptake Inhibitor": "ドパミン・ノルアドレナリン再取り込み阻害薬",
    "Blocks the dopamine transporter (DAT) and norepinephrine transporter (NET), increasing synaptic dopamine and norepinephrine. Unlike amphetamines, it is a pure reuptake inhibitor: it does not reverse transporter function or release stored monoamines. Preferentially raises catecholamines in the prefrontal cortex and striatum, enhancing attention, working memory, and executive function.": "ドパミントランスポーター（DAT）およびノルアドレナリントランスポーター（NET）を阻害し、シナプス内のドパミンとノルアドレナリンを増加させます。アンフェタミンとは異なり、再取り込み阻害のみを示し、トランスポーターを逆向きに作動させたり、貯蔵されたモノアミンを放出させたりしません。前頭前野および線条体でカテコールアミンを優先的に増加させ、注意、作業記憶、実行機能を高めます。",
    "Blocks norepinephrine and dopamine reuptake into the presynaptic neuron and increases their release into the extraneuronal space.": "シナプス前ニューロンへのノルアドレナリンおよびドパミンの再取り込みを阻害し、神経細胞外への放出を増加させます。",
    "Carried into monoaminergic neurons, where it drives reverse transport of norepinephrine, dopamine, and serotonin through NET, DAT, and SERT. In rat synaptosomes it releases norepinephrine most potently, dopamine close behind, and serotonin about 30× weaker: catecholamine-dominant, but more serotonergic than amphetamine. It also agonizes TAAR1 (modulating its own release) and is a VMAT2 substrate that collapses the vesicular gradient, redistributing stored monoamines for efflux.": "モノアミン作動性ニューロンに取り込まれ、NET、DAT、SERTを介してノルアドレナリン、ドパミン、セロトニンの逆輸送を促します。ラットのシナプトソームでは、ノルアドレナリン放出作用が最も強く、ドパミンがそれに近く、セロトニンへの作用は約30分の1です。カテコールアミン優位ですが、アンフェタミンよりセロトニン作動性が強いです。TAAR1作動薬として自身の放出を調節するほか、VMAT2の基質として小胞内外の濃度勾配を崩し、貯蔵モノアミンを再分配して細胞外への放出を促します。",
    "Monoamine-Releasing Stimulant": "モノアミン放出型精神刺激薬",
    "Methamphetamine acts on the central nervous system mainly as a releasing agent of neurotransmitters such as dopamine, norepinephrine, and serotonin. It also acts as a reuptake inhibitor at certain transporters, keeping neurotransmitters such as norepinephrine in the synapse. Methamphetamine also acts as a reverse transporter at certain transporters, forcing neurotransmitters out of their storage vesicles and making the dopamine transporter work in reverse to expel them into the synaptic cleft, raising monoamine levels. Other known mechanisms by which methamphetamine raises monoamine levels include reducing the expression of dopamine transporters on the cell surface, increasing cytoplasmic monoamine levels by inhibiting monoamine oxidase (MAO) activity, and increasing the activity and expression of tyrosine hydroxylase (TH), the enzyme that synthesizes dopamine.\n\nBesides releasing large amounts of monoamines, methamphetamine is highly lipophilic, which lets it cross the blood-brain barrier relatively quickly and gives it a faster onset than other stimulants. All of this produces feelings of reward, euphoria, and stimulation, followed by an unpleasant offset.": "メタンフェタミンは主に中枢神経系で、ドパミン、ノルアドレナリン、セロトニンなどの神経伝達物質を放出させます。また、一部のトランスポーターでは再取り込みを阻害し、ノルアドレナリンなどをシナプス内に留めます。さらに、一部のトランスポーターを逆向きに作動させて神経伝達物質を貯蔵小胞から押し出し、ドパミントランスポーターも逆向きに働かせてシナプス間隙へ放出させ、モノアミン濃度を高めます。その他の機序として、細胞表面のドパミントランスポーター発現の低下、モノアミン酸化酵素（MAO）活性の阻害による細胞質内モノアミンの増加、ドパミン合成酵素であるチロシン水酸化酵素（TH）の活性および発現の増加が知られています。\n\nモノアミンを大量に放出させるほか、メタンフェタミンは脂溶性が高く、血液脳関門を比較的速く通過するため、他の精神刺激薬より効き始めが速くなります。これらの作用により報酬感、陶酔感、覚醒が生じ、その後に不快な切れ始めが続きます。",
    "Blocks the dopamine (DAT), norepinephrine (NET), and serotonin (SERT) transporters, preventing reuptake and increasing synaptic monoamine levels. Unlike amphetamines, it inhibits reuptake without reversing transporter function or releasing stored neurotransmitters. The rapid onset and short duration of DAT blockade contribute to its high addiction potential. Also blocks voltage-gated sodium channels, producing local anesthetic effects.": "ドパミン（DAT）、ノルアドレナリン（NET）、セロトニン（SERT）の各トランスポーターを阻害して再取り込みを妨げ、シナプス内のモノアミン濃度を高めます。アンフェタミンとは異なり、再取り込みを阻害しますが、トランスポーターを逆向きに作動させたり、貯蔵された神経伝達物質を放出させたりしません。DAT阻害の効き始めが速く持続時間が短いことが、高い依存形成リスクに寄与します。電位依存性ナトリウムチャネルも遮断し、局所麻酔作用を示します。",
    "Full opioid agonist relatively selective for the mu-opioid receptor.": "μオピオイド受容体に比較的選択性の高い完全作動薬です。",
    "Prodrug → Morphine (CYP2D6-Dependent Opioid)": "プロドラッグ → モルヒネ（CYP2D6依存性オピオイド）",
    "Hydrocodone activates mu-opioid receptors, and acetaminophen reduces prostaglandin synthesis in the brain.": "ヒドロコドンはμオピオイド受容体を活性化し、アセトアミノフェンは脳内のプロスタグランジン合成を抑制します。",
    "Activates mu-opioid receptors, reducing pain signaling.": "μオピオイド受容体を活性化し、痛みの伝達を抑制します。",
    "A prodrug metabolized to morphine by cytochrome P450 enzyme CYP2D6. Has very weak intrinsic affinity for μ-opioid receptors; analgesic and antitussive effects depend on conversion to morphine. CYP2D6 polymorphisms strongly affect response: poor metabolizers get little benefit, while ultra-rapid metabolizers may reach dangerous opioid levels.": "シトクロムP450酵素CYP2D6によってモルヒネに代謝されるプロドラッグです。μオピオイド受容体への固有の親和性は非常に弱く、鎮痛作用および鎮咳作用はモルヒネへの変換に依存します。CYP2D6の遺伝子多型は反応に大きく影響し、低代謝型では効果が乏しい一方、超迅速代謝型ではオピオイド濃度が危険な水準に達する可能性があります。",
    "Mu-Opioid Receptor Agonist (Parent-Active)": "μオピオイド受容体作動薬（親化合物自体が活性を持つ）",
    "An agonist at the mu-opioid receptor with weaker kappa and delta activity. The molecule swallowed does most of the work itself, which is what separates it from codeine: CYP2D6 converts a few percent into the more potent oxymorphone, while CYP3A4 converts a much larger share into noroxycodone, which barely crosses into the brain. So CYP2D6 phenotype shifts what oxycodone does far less than it shifts codeine, and CYP3A4 inhibitors move its levels more.": "μオピオイド受容体作動薬であり、κおよびδ受容体への作用はより弱いです。経口摂取された親化合物自体が主に作用する点が、コデインとの違いです。CYP2D6により少量がより強力なオキシモルフォンに変換される一方、より多くがCYP3A4によりノルオキシコドンに変換されます。ノルオキシコドンは脳へほとんど移行しません。そのため、CYP2D6表現型によるオキシコドン作用の変動はコデインより小さく、CYP3A4阻害薬の方がオキシコドン濃度に大きく影響します。",
    "Weak μ-Opioid Agonist and Serotonin-Norepinephrine Reuptake Inhibitor": "弱いμオピオイド受容体作動薬・セロトニン／ノルアドレナリン再取り込み阻害薬",
    "Conzip contains tramadol, an opioid agonist, and an inhibitor of reuptake of norepinephrine and serotonin. Although its mode of action is not completely understood, from animal tests, at least two complementary mechanisms appear applicable: binding of parent and M1 metabolite to μ-opioid receptors and weak inhibition of reuptake of norepinephrine and serotonin. Opioid activity of tramadol is due to both low affinity binding of the parent compound and higher affinity binding of the O-demethylated metabolite M1 to μ-opioid receptors. In animal models, M1 is up to 6 times more potent than tramadol in producing analgesia and 200 times more potent in μ-opioid binding. Tramadol-induced analgesia is only partially antagonized by the opioid antagonist naloxone in several animal tests. The relative contribution of both tramadol and M1 to human analgesia is dependent upon the plasma concentrations of each compound.": "Conzipに含まれるトラマドールは、オピオイド作動薬であり、ノルアドレナリンおよびセロトニンの再取り込み阻害薬でもあります。作用機序は完全には解明されていませんが、動物試験から、親化合物およびM1代謝物のμオピオイド受容体への結合と、ノルアドレナリンおよびセロトニンの弱い再取り込み阻害という、少なくとも二つの相補的機序が考えられます。トラマドールのオピオイド作用は、親化合物の低親和性結合と、O-脱メチル化代謝物M1のより高い親和性結合の両方によります。動物モデルでは、鎮痛作用においてM1はトラマドールの最大6倍、μオピオイド結合では200倍の効力を示します。いくつかの動物試験では、トラマドールによる鎮痛はオピオイド拮抗薬ナロキソンで部分的にしか拮抗されませんでした。ヒトの鎮痛に対するトラマドールとM1それぞれの寄与は、各化合物の血漿中濃度に依存します。",
    "Produces analgesia through a dual mechanism: the parent compound weakly agonizes μ-opioid receptors and inhibits serotonin and norepinephrine reuptake. The active metabolite O-desmethyltramadol (M1), formed by CYP2D6, has roughly 200-fold greater μ-opioid affinity and accounts for most of the opioid analgesia. The combination of opioid and monoaminergic mechanisms provides synergistic analgesia but increases seizure risk and serotonin syndrome potential.": "親化合物がμオピオイド受容体に弱く作用し、セロトニンおよびノルアドレナリンの再取り込みを阻害する二つの機序により鎮痛作用を示します。CYP2D6により生成される活性代謝物O-デスメチルトラマドール（M1）は、μオピオイド受容体への親和性が約200倍高く、オピオイド性鎮痛作用の大部分を担います。オピオイド作用とモノアミン作用の組み合わせは鎮痛を相乗的に高める一方、けいれんリスクおよびセロトニン症候群の可能性も高めます。",
    "Partial μ-Opioid Agonist and κ-Opioid Antagonist": "μオピオイド受容体部分作動薬・κオピオイド受容体拮抗薬",
    "A high-affinity partial agonist at μ-opioid receptors (MOR), producing submaximal receptor activation even at full occupancy. This creates a ceiling effect for respiratory depression while providing effective analgesia and withdrawal relief. Also antagonizes κ-opioid receptors (KOR), which may contribute to antidepressant and anti-dysphoric effects. Slow receptor dissociation contributes to its long duration of action.": "μオピオイド受容体（MOR）に高親和性の部分作動薬であり、受容体を完全に占有しても活性化は最大に達しません。この性質により、呼吸抑制に天井効果をもたらしつつ、鎮痛および離脱症状の軽減を示します。κオピオイド受容体（KOR）も拮抗し、抗うつ作用や不快感の軽減に寄与する可能性があります。受容体からの解離が遅いことが、作用時間の長さに寄与します。",
    "Prodrug of desglymidodrine, a selective peripheral α1-adrenergic agonist: vasoconstriction without central or β-adrenergic action.": "デスグリミドドリンのプロドラッグです。デスグリミドドリンは末梢選択的なα1アドレナリン受容体作動薬で、中枢作用やβアドレナリン受容体作用を伴わずに血管を収縮させます。",
    "Oral midodrine is rapidly absorbed and deglycinated to desglymidodrine, which activates α1-adrenoceptors on arteriolar and venous smooth muscle, raising vascular tone and blood pressure. It does not stimulate cardiac β-adrenoceptors, so pulse rate is essentially unchanged, and it penetrates the CNS poorly. Absolute bioavailability measured as desglymidodrine is 93%, unaffected by food; clearance is ~80% active renal secretion. Neither compound is a monoamine-oxidase substrate.": "経口で服用したミドドリンは速やかに吸収され、脱グリシン化を受けてデスグリミドドリンになります。デスグリミドドリンは細動脈および静脈の平滑筋にあるα1アドレナリン受容体を活性化し、血管緊張と血圧を上昇させます。心臓のβアドレナリン受容体は刺激しないため脈拍数はほぼ変化せず、中枢神経系への移行もわずかです。デスグリミドドリンとして測定した絶対バイオアベイラビリティは93%で、食事の影響を受けません。クリアランスの約80%は腎臓での能動分泌によります。どちらの化合物もモノアミン酸化酵素の基質ではありません。",
    "Prodrug deacetylated to 6-MAM and morphine, both potent μ-opioid receptor (MOR) full agonists.": "プロドラッグであり、脱アセチル化によって6-MAMとモルヒネに変換されます。いずれもμオピオイド受容体（MOR）の強力な完全作動薬です。",
    "Diacetylmorphine itself has low MOR affinity. Its effects come from rapid stepwise deacetylation to 6-monoacetylmorphine (6-MAM, t½ ~6–25 min, a potent MOR full agonist) and then morphine. Both metabolites are active and present simultaneously. The diacetyl groups confer higher lipophilicity than morphine, accelerating blood-brain barrier penetration and accounting for the faster perceived onset after injection. Oral bioavailability is low (~35%) due to extensive first-pass deacetylation.": "ジアセチルモルヒネ自体のMORへの親和性は低いです。その作用は、速やかな段階的脱アセチル化によって6-モノアセチルモルヒネ（6-MAM、半減期約6～25分。強力なMOR完全作動薬）、続いてモルヒネが生じることで発現します。両代謝物は活性を持ち、同時に存在します。ジアセチル基によりモルヒネより脂溶性が高く、血液脳関門の通過が速まるため、注射後の効き始めが速く感じられます。初回通過時に広範な脱アセチル化を受けるため、経口バイオアベイラビリティは低くなります（約35%）。",
    "Nucleoside reverse transcriptase inhibitor (cytidine analog)": "ヌクレオシド系逆転写酵素阻害薬（シチジン類似体）",
    "Two nucleoside/nucleotide reverse transcriptase inhibitors (emtricitabine + tenofovir)": "2種類のヌクレオシド／ヌクレオチド系逆転写酵素阻害薬（エムトリシタビン＋テノホビル）",
    "Selective β3-adrenergic receptor agonist; bladder detrusor relaxation at clinical exposures, brown adipose tissue thermogenesis at higher exposures.": "選択的β3アドレナリン受容体作動薬です。臨床用量域では膀胱排尿筋を弛緩させ、より高い曝露量では褐色脂肪組織の熱産生を促進します。",
    "Selective β3-AR agonist (β1/β2 sparing at approved doses); FDA-approved for overactive bladder via bladder detrusor relaxation. Activates brown adipose tissue thermogenesis and increases energy expenditure at supratherapeutic doses (200 mg). Tmax ~3.5 h; oral bioavailability 29–35% (food-dependent). Moderate CYP2D6 inhibitor: raises plasma levels of metoprolol, digoxin, and other CYP2D6 substrates.": "選択的β3アドレナリン受容体作動薬です（承認用量ではβ1／β2受容体にはほとんど作用しません）。膀胱排尿筋を弛緩させる作用により、過活動膀胱の治療薬としてFDAに承認されています。治療用量を超える用量（200 mg）では褐色脂肪組織の熱産生を活性化し、エネルギー消費を増加させます。Tmaxは約3.5時間、経口バイオアベイラビリティは29～35%です（食事の影響を受けます）。中程度のCYP2D6阻害薬でもあり、メトプロロール、ジゴキシンなどCYP2D6基質の血中濃度を上昇させます。",
    "Centrally acting alpha-2 adrenergic receptor agonist that reduces spasticity by inhibiting excitatory neurotransmitter release and enhancing presynaptic inhibition of motor neurons; may also potentiate the inhibitory neurotransmitter glycine.": "中枢性α2アドレナリン受容体作動薬であり、興奮性神経伝達物質の放出を抑え、運動ニューロンに対するシナプス前抑制を強めることで痙縮を軽減します。また、抑制性のグリシン伝達を増強する可能性もあります。",
    "Thyroid peroxidase inhibitor: blocks the synthesis of new thyroid hormone.": "甲状腺ペルオキシダーゼ阻害薬です。新たな甲状腺ホルモンの合成を阻害します。",
    "Inhibits thyroid peroxidase (TPO)-catalyzed iodination, the step that builds thyroxine and triiodothyronine on thyroglobulin. Depending on the iodide-to-drug ratio the inhibition is transient, while the drug is oxidized, or irreversible, when the enzyme is inactivated. It does not inactivate thyroxine or triiodothyronine already stored in the thyroid or circulating in the blood, and it does not block thyroid hormone taken by mouth or by injection.": "甲状腺ペルオキシダーゼ（TPO）が触媒するヨウ素化を阻害します。この反応はサイログロブリン上でチロキシンとトリヨードチロニンを合成する段階です。ヨウ化物と薬の比率により、薬が酸化されるまでの一過性阻害となる場合と、酵素が不活化されて不可逆的阻害となる場合があります。甲状腺内に貯蔵されている、または血中を循環している既存のチロキシンやトリヨードチロニンを不活化せず、経口または注射で使用した甲状腺ホルモンも阻害しません。",
    "SERM; ER antagonist at hypothalamus/pituitary → disinhibition of LH/FSH secretion → increased endogenous testosterone.": "選択的エストロゲン受容体調節薬（SERM）です。視床下部／下垂体でエストロゲン受容体を遮断し、LH／FSH分泌に対する抑制を解除することで、内因性テストステロンを増加させます。",
    "Trans-isomer (E-isomer) of clomiphene; blocks estrogen receptor at hypothalamus and pituitary, removing negative feedback and raising endogenous LH/FSH/testosterone. Differs from cis-isomer (zuclomiphene) which is a weak ER agonist. CYP2D6 metabolism; Tmax ~2–3 h; t½ ~10 h.": "クロミフェンのトランス異性体（E異性体）です。視床下部および下垂体のエストロゲン受容体を遮断し、負のフィードバックを解除することで、内因性LH／FSH／テストステロンを増加させます。弱いエストロゲン受容体作動薬であるシス異性体（ズクロミフェン）とは異なります。CYP2D6で代謝され、Tmaxは約2～3時間、半減期は約10時間です。",
    "Selective PPARδ agonist (EC50 ~1.2 nM); upregulates fatty acid oxidation genes and increases endurance. NOT a SARM.": "選択的PPARδ作動薬です（EC50：約1.2 nM）。脂肪酸酸化に関わる遺伝子の発現を増加させ、持久力を高めます。SARMではありません。",
    "Potent triple monoamine reuptake inhibitor (dopamine, norepinephrine and serotonin); ~2.5× cocaine potency at DAT. Piperidine-based phenyltropane/nocaine-related stimulant.": "ドパミン、ノルアドレナリン、セロトニンの強力な三重再取り込み阻害薬です。DATに対する効力はコカインの約2.5倍です。ピペリジン骨格を持つフェニルトロパン系／ノカイン関連の精神刺激薬です。",
    "Triple monoamine reuptake inhibitor (dopamine + norepinephrine + serotonin); phenyltropane scaffold.": "ドパミン、ノルアドレナリン、セロトニンの三重再取り込み阻害薬です。フェニルトロパン骨格を持ちます。",
    "Highly DAT-selective reuptake inhibitor (DAT IC50 = 7.6 nM), with a DAT/SERT selectivity ratio over 40× that of cocaine.": "DAT選択性の高い再取り込み阻害薬です（DAT IC50＝7.6 nM）。DAT／SERT選択比はコカインの40倍を超えます。",
    "Substrate-type releasing agent at DAT and NET, weak at SERT. The β-keto analogue of amphetamine.": "DATおよびNETの基質として働く放出薬で、SERTへの作用は弱いです。アンフェタミンのβ-ケト類似体です。",
    "Weak substrate-type releasing agent, NET > DAT. The reduced, β-hydroxy relative of cathinone.": "基質型の弱い放出薬で、NETへの作用がDATより強いです。カチノンの還元型β-ヒドロキシ類縁体です。",
    "DA/NE-releasing stimulant (piperazine class); mechanism based on rodent data only, and human receptor binding data are absent. NOT a cathinone despite the 'bk' prefix.": "ドパミン／ノルアドレナリン放出型の精神刺激薬です（ピペラジン系）。機序の根拠はげっ歯類のデータに限られ、ヒトの受容体結合データはありません。「bk」という接頭辞がありますが、カチノンではありません。",
    "Presumed NMDA receptor antagonist; 2-oxo-arylcyclohexylamine (methoxetamine/MXiPr relative with 2-fluoro substituent replacing 2-methoxy of MXE).": "NMDA受容体拮抗薬と推定されます。2-オキソ-アリールシクロヘキシルアミンであり、メトキセタミン／MXiPrの類縁体です。MXEの2-メトキシ基が2-フルオロ基に置換されています。",
    "NMDA receptor antagonist (arylcyclohexylamine class); possible additional NE/DA reuptake inhibition inferred from structural analogues.": "NMDA受容体拮抗薬です（アリールシクロヘキシルアミン系）。構造類縁体から、ノルアドレナリン／ドパミン再取り込み阻害作用もある可能性が推定されます。",
    "Carbamate sedative-hypnotic; meprobamate-like GABAergic/barbiturate-like CNS depression with fast onset (carbamate chemical class). Mechanism incompletely characterized by modern GABA-A pharmacology.": "カルバメート系の鎮静催眠薬です。メプロバメート様のGABA作動性／バルビツール酸系様の中枢神経抑制作用を示し、効き始めは速いです。現代的なGABA-A薬理学に基づく機序の解明は不十分です。",
    "Presumed high-potency GABA-A BZD-site positive allosteric modulator; loprazolam structural analog. Distinct from flualprazolam.": "高力価のGABA-A受容体ベンゾジアゼピン結合部位陽性アロステリック調節薬と推定されます。ロプラゾラムの構造類縁体であり、フルアルプラゾラムとは別の化合物です。",
    "Nonsteroidal SARM with among the highest AR affinity of characterized SARMs. Tissue-selective for muscle and bone. Investigated as male hormonal contraceptive in rodents due to spermatogenesis suppression. No human efficacy or safety data. Half-life measured in rats only.": "非ステロイド性SARMです。特性が調べられたSARMの中でもアンドロゲン受容体（AR）への親和性が特に高いです。筋肉および骨に対する組織選択性を示します。げっ歯類で精子形成を抑制することから、男性用ホルモン避妊薬として研究されました。ヒトでの有効性・安全性データはありません。半減期はラットでのみ測定されています。",
    "A small-molecule agonist of TrkB, the receptor for brain-derived neurotrophic factor (BDNF), that activates TrkB signaling directly, mimicking BDNF. A synthetic 7,8-DHF derivative with higher potency and longer action than the parent.": "脳由来神経栄養因子（BDNF）の受容体であるTrkBの低分子作動薬で、BDNFを模倣してTrkBシグナルを直接活性化します。合成7,8-DHF誘導体であり、親化合物より効力が高く作用時間が長いです。",
    "Tyr-hGH(177-191): the C-terminal lipolytic fragment of growth hormone with an added N-terminal Tyr. Stimulates lipolysis and inhibits lipogenesis via an HGH-fragment/β3-adrenergic pathway without raising IGF-1 or producing growth effects.": "Tyr-hGH(177-191)：成長ホルモンのC末端脂肪分解断片にN末端チロシンを付加したものです。HGH断片／β3アドレナリン受容体経路を介して脂肪分解を促進し、脂肪生成を抑制します。IGF-1を増加させず、成長作用も生じません。",
    # MDMA / メチレンジオキシメタンフェタミン
    "Serotonin-Predominant Monoamine Releasing Agent and Empathogen":
    "",
    # MDMA / メチレンジオキシメタンフェタミン
    "Enters serotonergic, dopaminergic, and noradrenergic nerve terminals via their respective transporters and reverses transporter function to release stored monoamines, with strongest action at SERT. The pronounced serotonin release distinguishes it from amphetamine. It also directly inhibits SERT, DAT, and NET reuptake. Downstream serotonergic signaling stimulates oxytocin release from the hypothalamus, contributing to prosocial and empathogenic effects.":
    "",
    # Cocaine / コカイン
    "Triple Monoamine Reuptake Inhibitor":
    "",
    # Bupropion / ブプロピオン
    "Weak inhibitor of the neuronal reuptake of norepinephrine and dopamine.":
    "",
    # Bupropion / ブプロピオン
    "Bupropion binds to and inhibits the norepinephrine transporter (NET) and the dopamine transporter (DAT), inhibiting the reuptake of both monoamines. It also binds to nicotinic acetylcholine receptors as an antagonist. Bupropion is extensively metabolized to hydroxybupropion, threohydrobupropion, and erythrohydrobupropion. By antagonizing nicotinic acetylcholine receptors (particularly the α3β2, α3β4, and α4β2 subtypes), it inhibits the action of acetylcholine, producing deliriant-like effects. It also very weakly antagonizes the α7 nicotinic acetylcholine receptor. This receptor antagonism is likely what causes the hallucinations and vivid dreams some users experience on bupropion.":
    "",
    # Fentanyl / フェンタニル
    "Fentanyl produces its recreational effects because opioids structurally mimic endogenous endorphins that occur naturally in the body and act on the μ-opioid receptor group. This mimicry produces physical euphoria, analgesia, and anxiety suppression, as endorphins are responsible for reducing pain, inducing sleep, and producing feelings of pleasure.\n\nFentanyl's extreme potency relative to morphine is primarily attributable to its high lipophilicity, which allows it to penetrate the central nervous system more readily than other opioids.":
    "",
    # Alcohol / エタノール
    "Non-Selective CNS Depressant (GABAergic/Anti-Glutamatergic)":
    "",
    # Alcohol / エタノール
    "Produces CNS depression through multiple mechanisms: positive allosteric modulation of GABA-A receptors, inhibition of NMDA glutamate receptors, enhancement of glycine receptor function, inhibition of voltage-gated calcium channels, and potentiation of 5-HT3 receptors. Acute exposure increases dopamine release in the mesolimbic pathway. Chronic use leads to GABA-A downregulation and NMDA receptor upregulation, causing excitotoxic withdrawal.":
    "",
    # Lisdexamfetamine / リスデキサンフェタミン
    "Prodrug of Dextroamphetamine (Monoamine Releasing Agent)":
    "",
    # Lisdexamfetamine / リスデキサンフェタミン
    "A pharmacologically inactive prodrug cleaved in red blood cells to release dextroamphetamine and L-lysine. Dextroamphetamine then acts as a monoamine releasing agent, reversing the dopamine (DAT) and norepinephrine (NET) transporters, redistributing vesicular stores via VMAT2, and activating TAAR1. The prodrug formulation provides gradual release of active drug, reducing abuse potential and producing smoother pharmacokinetics than immediate-release amphetamine.":
    "",
    # LSD
    "5-HT2A Partial Agonist (Long Receptor Residence)":
    "",
    # LSD
    "A partial agonist at 5-HT2A, the receptor whose activation on cortical pyramidal neurons accounts for the psychedelic effect, with additional activity across the serotonin family and at dopamine D2. Its crystal structure explains the duration that dose alone cannot: an extracellular loop folds shut over the bound molecule, so it leaves the receptor slowly and signaling continues long after plasma levels fall. Active at microgram amounts.":
    "",
    # DMT / ジメチルトリプタミン
    "Serotonin 5-HT2A Agonist and Sigma-1 Receptor Agonist":
    "",
    # DMT / ジメチルトリプタミン
    "Acts as an agonist at serotonin 5-HT2A receptors (the primary psychedelic mechanism) and also activates sigma-1 receptors, which may modulate ion channels, ER stress responses, and neuroplasticity. Also interacts with trace amine-associated receptors. Rapidly metabolized by monoamine oxidase (MAO), so oral activity requires an MAO inhibitor (as in ayahuasca).":
    "",
    # Methaqualone / メタカロン
    "GABA-A Positive Allosteric Modulator (Quinazolinone)":
    "",
    # Methaqualone / メタカロン
    "A quinazolinone sedative-hypnotic that acts as a positive allosteric modulator of GABA-A receptors, binding at the transmembrane β(+)/α(–) subunit interface, a site distinct from the benzodiazepine, barbiturate, and neurosteroid sites and overlapping the general-anesthetic (etomidate) site. Potentiation widens the ion-conducting pore and destabilizes the hydrophobic activation gate, enhancing GABAergic inhibition to produce sedative, hypnotic, anxiolytic, and muscle-relaxant effects. Functionality is subtype-dependent.":
    "",
    # Amitriptyline / アミトリプチリン、Nortriptyline / ノルトリプチリン、Clomipramine / クロミプラミン、Imipramine / イミプラミン ほか4件
    "Tricyclic Antidepressant (TCA)":
    "",
    # Amitriptyline / アミトリプチリン、Nortriptyline / ノルトリプチリン、Clomipramine / クロミプラミン、Imipramine / イミプラミン ほか4件
    "Inhibits the reuptake of serotonin and norepinephrine by blocking SERT and NET. Unlike SSRIs and SNRIs, TCAs also significantly antagonize histamine H1, muscarinic M1, and α1-adrenergic receptors, which accounts for their sedative, anticholinergic, and orthostatic hypotension side effects. The ratio of serotonin to norepinephrine reuptake inhibition varies between individual TCAs.":
    "",
    # Doxycycline、Minocycline / ミノサイクリン
    "Inhibits bacterial protein synthesis by binding the 30S ribosomal subunit.":
    "",
    # Creatine Monohydrate
    "Phosphocreatine Energy Buffer; ATP Regeneration Substrate":
    "",
    # Creatine Monohydrate
    "Creatine enters skeletal muscle and brain via the sodium-dependent creatine transporter (SLC6A8) and is phosphorylated by creatine kinase to phosphocreatine, which rapidly donates a phosphate group to ADP to regenerate ATP during brief high-intensity effort.":
    "",
    # Creatine Monohydrate
    "Creatine is an endogenous molecule that stores high-energy phosphate groups in the form of phosphocreatine (creatine phosphate). During periods of stress or intense physical exertion, phosphocreatine releases energy to help cells maintain function. This is the mechanism underlying the strength increases observed with creatine supplementation, and the same mechanism similarly benefits the brain, skeletal muscle, and liver. The majority of creatine's benefits are produced through this mechanism.":
    "",
    # Ondansetron / オンダンセトロン
    "Ondansetron is a selective 5-HT 3 receptor antagonist. While Ondansetron's mechanism of action has not been fully characterized, it is not a dopamine-receptor antagonist.":
    "",
    # Cannabis
    "Cannabinoid Mixture: Partial CB1 Agonism (THC)":
    "",
    # Cannabis
    "A plant, not a molecule. THC is the partial agonist at CB1 receptors responsible for intoxication; CB1 sits presynaptically throughout the cortex, hippocampus and basal ganglia, where its activation dampens neurotransmitter release. CBD is not intoxicating and behaves as a negative allosteric modulator at CB1, blunting some THC effects. Cultivars differ severalfold in THC:CBD ratio and in the minor cannabinoids and terpenes alongside them, so the same weight of two flowers is not the same exposure.":
    "",
    # Meloxicam / メロキシカム、Nabumetone / ナブメトン、Etodolac / エトドラク
    "Reversibly inhibits COX-1 and COX-2 enzymes, with greater selectivity for COX-2, reducing prostaglandin production and associated pain and inflammation.":
    "",
    # Psilocybin / シロシビン
    "Prodrug → Psilocin (5-HT2A Agonist)":
    "",
    # Psilocybin / シロシビン
    "A prodrug rapidly dephosphorylated to psilocin by alkaline phosphatase. Psilocin acts as an agonist at serotonin 5-HT2A receptors (the primary psychedelic target), with additional activity at 5-HT2C, 5-HT1A, and other serotonin subtypes. 5-HT2A activation on cortical pyramidal neurons increases glutamate release and enhances connectivity between brain networks that are normally segregated, producing altered perception and consciousness.":
    "",
    # Psilocybin mushrooms
    "Psilocybin-Bearing Fungi → Psilocin (5-HT2A)":
    "",
    # Psilocybin mushrooms
    "Fruiting bodies of Psilocybe and related genera, carrying psilocybin as the main constituent. Alkaline phosphatase dephosphorylates it to psilocin, the molecule that acts at 5-HT2A. Alkaloid content varies severalfold between species, between flushes of one culture, and between the cap and the stem of a single mushroom, so weight is a weak proxy for what a given amount contains. Baeocystin, norbaeocystin and aeruginascin occur alongside it in variable amounts, with unsettled contributions of their own.":
    "",
    # Ibogaine / イボガイン
    "Multimodal Psychoactive Alkaloid":
    "",
    # Ibogaine / イボガイン
    "Acts on multiple neurotransmitter systems simultaneously. Its highest-affinity interaction is potent non-competitive antagonism of α3β4 nicotinic acetylcholine receptors, a likely key contributor to its anti-addictive effects. It is also a serotonin transporter inhibitor, a κ-opioid receptor agonist, a moderate-affinity NMDA receptor antagonist, and a sigma (notably sigma-2) ligand. The active metabolite noribogaine has prolonged μ-opioid receptor activity. This complex profile may reduce opioid withdrawal and craving but carries significant cardiac risk via hERG potassium-channel inhibition.":
    "",
    # Cyclobenzaprine / シクロベンザプリン
    "Blocks serotonin 5-HT2A receptors and muscarinic acetylcholine receptors in the central nervous system, reducing muscle spasm activity.":
    "",
    # Lithium / リチウム
    "Mood Stabilizer with Multiple Intracellular Mechanisms":
    "",
    # Lithium / リチウム
    "Exact mechanism incompletely understood. Inhibits inositol monophosphatase (IMPase), depleting free inositol and dampening phosphoinositide second-messenger signaling. Inhibits glycogen synthase kinase-3β (GSK-3β), influencing neuroplasticity, circadian rhythm, and neuroprotection. Indirectly attenuates NMDA-receptor-mediated glutamate signaling, and also affects protein kinase C, cAMP, and arachidonic acid metabolism.":
    "",
    # Diclofenac / ジクロフェナク
    "Inhibits cyclooxygenase-1 and cyclooxygenase-2, lowering prostaglandin synthesis in peripheral tissues.":
    "",
    # Zinc Picolinate / 亜鉛
    "Essential Trace Element: Catalytic, Structural and Regulatory Cofactor (Essential Nutrient)":
    "",
    # Zinc Picolinate / 亜鉛
    "Zinc's roles fall into three groups. Hundreds of enzymes, among them alcohol dehydrogenase and carbonic anhydrase, need it for catalytic activity; it holds the folded shape of zinc finger proteins, some of them transcription factors such as the vitamin D and retinoic acid receptors, and of copper-zinc superoxide dismutase; and by binding the transcription factor MTF1 it switches on genes such as metallothionein. In the gut, extra zinc induces metallothionein in the lining cells, which binds copper and keeps it from passing into the blood. Zinc acetate treats Wilson disease this way, and the same effect is how long, high zinc intake lowers copper status.":
    "",
    # Nitrous
    "NMDA Antagonist, Endogenous Opioid Releaser, and GABA Modulator":
    "",
    # Nitrous
    "Produces analgesia and dissociative effects through multiple mechanisms: NMDA receptor antagonism, stimulation of endogenous opioid peptide release, positive modulation of GABA-A receptors, and inhibition of certain potassium channels. Separately, it inactivates vitamin B12 (cobalamin) by irreversibly oxidizing its cobalt ion, which disables methionine synthase and can cause functional B12 deficiency and neurological damage with repeated heavy use.":
    "",
    # Nitrous
    "More information: NMDA receptor antagonist drugs\n\nAlthough N2O affects a considerable number of receptors, its anesthetic, hallucinogenic, and euphoric actions are likely mediated primarily or entirely through its action as an NMDA receptor antagonist. NMDA receptors allow electrical signals to pass between neurons in the brain and spinal cord; for a signal to be transmitted, the receptor must be open. Dissociatives close NMDA receptors by blocking them. This disconnection of neurons results in loss of sensation, motor difficulty, and ultimately the well-known \"K-hole\" state.\n\nThe pharmacological mechanism of action of N2O in medicine is not fully understood. However, it has been shown to directly modulate a broad range of receptors, which may play an important role in its many effects. It moderately blocks nACh channels containing the β2 subunit, weakly inhibits AMPA, kainate, GABA-A-rho, and 5-HT3 receptors, and slightly enhances GABA-A and glycine receptors. It has also been shown to activate two-pore-domain K+ channels.":
    "",
    # Nicotine / ニコチン
    "Nicotinic Acetylcholine Receptor (nAChR) Agonist":
    "",
    # Nicotine / ニコチン
    "Acts as an agonist at nicotinic acetylcholine receptors (nAChRs), ligand-gated ion channels that open in response to acetylcholine. Primary targets include α4β2 nAChRs (high affinity; involved in reward and cognition) and α7 nAChRs (involved in cognitive enhancement). Activation of nAChRs in the ventral tegmental area drives dopamine release in the nucleus accumbens, mediating reinforcing effects and addiction.":
    "",
    # Nicotine / ニコチン
    "Nicotine produces its stimulant effects by acting as an agonist at nicotinic acetylcholine receptors, causing the liver to release glucose and the adrenal medulla to release epinephrine.\n\nUpon reaching the brain, nicotine stimulates the release of multiple neurotransmitters and hormones, including acetylcholine, norepinephrine, epinephrine, arginine vasopressin, serotonin, dopamine, and β-endorphin, which are responsible for most of its psychoactive effects.\n\nBy raising acetylcholine levels in the brain, nicotine enhances focus. The release of norepinephrine leads to increased alertness and arousal. At low doses, nicotine enhances the effects of norepinephrine and dopamine, producing the characteristic psychological stimulation. Nicotine also has sedative effects, caused by the release of β-endorphin (which reduces anxiety) and by the enhancement of serotonergic and opioid activity.\n\nOral bioavailability: 20–45%. Intranasal bioavailability: 53%. Transdermal bioavailability: 68%.\n\nFollowing a single dose, nicotine has a half-life of 1–2 hours; its active metabolite cotinine has a half-life of 20 hours. Nicotine and cotinine are further glucuronidated by UGT2B10.":
    "",
    # Buspirone
    "Partially activates serotonin 5-HT1A receptors and blocks dopamine D2 receptors.":
    "",
    # Azithromycin
    "Macrolide Antibiotic (Protein Synthesis Inhibitor)":
    "",
    # Azithromycin
    "Binds the 50S ribosomal subunit at the polypeptide exit tunnel, blocking translocation of peptidyl-tRNA and thereby inhibiting bacterial protein synthesis. Bacteriostatic at typical concentrations. Has a very long tissue half-life and accumulates within phagocytes, which transport it to sites of infection. Also exhibits anti-inflammatory and immunomodulatory properties.":
    "",
    # Magnesium / 水酸化マグネシウム、Polyethylene glycol、Lactulose / ラクツロース
    "Draws water into the colon, softening stool and promoting bowel movements.":
    "",
    # Duloxetine / デュロキセチン
    "Blocks the serotonin and norepinephrine transporters, increasing both neurotransmitters in the synapse.":
    "",
    # Duloxetine / デュロキセチン
    "Although the exact mechanisms of the antidepressant, central pain inhibitory and anxiolytic actions of duloxetine in humans are unknown, these actions are believed to be related to its potentiation of serotonergic and noradrenergic activity in the CNS.":
    "",
    # Metronidazole / メトロニダゾール、Tinidazole / チニダゾール
    "Is reduced inside anaerobic organisms to reactive intermediates that damage their DNA.":
    "",
    # Dextromethorphan / デキストロメトルファン
    "NMDA Antagonist, Sigma-1 Agonist, and Serotonin Reuptake Inhibitor":
    "",
    # Dextromethorphan / デキストロメトルファン
    "Produces dose-dependent effects through multiple targets. At therapeutic antitussive doses, acts primarily as a sigma-1 receptor agonist in brainstem cough centers. At higher (recreational) doses, the metabolite dextrorphan acts as an NMDA antagonist producing dissociative effects. The parent compound also inhibits serotonin reuptake (SERT), a basis for serotonin-syndrome risk with serotonergic drugs, and weakly activates μ-opioid receptors. CYP2D6 polymorphisms significantly affect metabolism and experience.":
    "",
    # Venlafaxine / ベンラファキシン、Desvenlafaxine / デスベンラファキシン、Milnacipran / ミルナシプラン
    "Serotonin-Norepinephrine Reuptake Inhibitor (SNRI)":
    "",
    # Venlafaxine / ベンラファキシン、Desvenlafaxine / デスベンラファキシン、Milnacipran / ミルナシプラン
    "Inhibits both the serotonin transporter (SERT) and the norepinephrine transporter (NET), blocking reuptake of both monoamines from the synaptic cleft. At lower doses, serotonin reuptake inhibition predominates; norepinephrine reuptake inhibition becomes more significant at higher doses. This dual mechanism provides antidepressant and analgesic effects.":
    "",
    # Aripiprazole / アリピプラゾール
    "Dopamine D2 Partial Agonist and Serotonin Modulator":
    "",
    # Aripiprazole / アリピプラゾール
    "A partial agonist at dopamine D2 receptors, acting as a functional antagonist in hyperdopaminergic states (mesolimbic pathway) and a functional agonist in hypodopaminergic states (mesocortical pathway). This 'dopamine stabilizer' mechanism reduces positive symptoms while potentially improving negative symptoms and cognition. Also a partial agonist at 5-HT1A and an antagonist at 5-HT2A receptors.":
    "",
    # Cephalexin、Cefdinir / セフジニル、Cefuroxime / セフロキシム、Cefadroxil / セファドロキシル ほか2件
    "Inhibits bacterial cell-wall synthesis by binding penicillin-binding proteins.":
    "",
    # Cephalexin
    "Cephalexin is a cephalosporin antibacterial drug.":
    "",
    # Naltrexone / ナルトレキソン
    "Long-Acting Opioid Receptor Antagonist":
    "",
    # Naltrexone / ナルトレキソン
    "Acts as a competitive antagonist at μ-, κ-, and δ-opioid receptors with good oral bioavailability and a long duration of action. Blocks the euphoric effects of exogenous opioids. Also used for alcohol use disorder, where it reduces alcohol-induced dopamine release and craving through opioid-system modulation.":
    "",
    # Vitamin B12 / シアノコバラミン
    "Cofactor for Methionine Synthase and Methylmalonyl-CoA Mutase (Essential Nutrient)":
    "",
    # Vitamin B12 / シアノコバラミン
    "Vitamin B12 (cobalamin) is a cofactor of two human enzymes: methionine synthase uses methylcobalamin to turn homocysteine into methionine, and L-methylmalonyl-CoA mutase uses adenosylcobalamin to turn methylmalonyl-CoA into succinyl-CoA. Cyanocobalamin and hydroxocobalamin act only after conversion to those forms: in a stable-isotope study swallowed cyanocobalamin was completely converted to methylcobalamin, and in vitro the MMACHC protein strips the upper ligand from cyano-, methyl- and adenosylcobalamin before the cofactors are rebuilt. Small amounts are absorbed bound to intrinsic factor in the ileum, and up to about 1% of a large dose without it. Transcobalamin II delivers it to tissues.":
    "",
    # Amoxicillin
    "β-Lactam Antibiotic (Cell Wall Synthesis Inhibitor)":
    "",
    # Amoxicillin
    "Binds penicillin-binding proteins (PBPs) on the bacterial cytoplasmic membrane, inhibiting transpeptidation, the final cross-linking step of peptidoglycan (cell wall) synthesis. The weakened cell wall undergoes osmotic lysis, producing bactericidal killing of susceptible organisms. Inactivated by bacterial β-lactamases, which is overcome by combining with the β-lactamase inhibitor clavulanate.":
    "",
    # Scopolamine / スコポラミン
    "Belladonna alkaloid acting as a competitive inhibitor at postganglionic muscarinic acetylcholine receptor sites.":
    "",
    # Pantoprazole / パントプラゾール
    "Irreversibly inhibits the proton pump in stomach parietal cells, reducing acid secretion.":
    "",
    # THC / テトラヒドロカンナビノール
    "Cannabinoid CB1 Partial Agonist":
    "",
    # THC / テトラヒドロカンナビノール
    "A partial agonist at central cannabinoid CB1 receptors, mimicking the endogenous cannabinoid anandamide. CB1 receptors sit presynaptically on GABAergic and glutamatergic terminals; their activation suppresses neurotransmitter release via retrograde endocannabinoid-like signaling, modulating synaptic plasticity, pain, appetite, memory consolidation, and motor coordination. Also a weak partial agonist at CB2 receptors.":
    "",
    # Ciprofloxacin / シプロフロキサシン
    "Inhibits bacterial DNA gyrase and topoisomerase IV, blocking DNA replication.":
    "",
    # Ciprofloxacin / シプロフロキサシン
    "The bactericidal action of Ciprofloxacin results from inhibition of the enzymes topoisomerase II (DNA gyrase) and topoisomerase IV (both Type II topoisomerases), which are required for bacterial DNA replication, transcription, repair, and recombination.":
    "",
    # Quinine / キニーネ
    "Quinine is an antimalarial agent.":
    "",
    # Atomoxetine / アトモキセチン
    "Selective inhibitor of the presynaptic norepinephrine transporter.":
    "",
    # Lamotrigine / ラモトリギン
    "Proposed to act on neuronal voltage-gated sodium channels.":
    "",
    # Pentobarbital / ペントバルビタール、Thiopental、Phenobarbital / フェノバルビタール、Secobarbital / セコバルビタール ほか1件
    "GABA-A Positive Allosteric Modulator (Barbiturate)":
    "",
    # Pentobarbital / ペントバルビタール、Thiopental、Phenobarbital / フェノバルビタール、Secobarbital / セコバルビタール ほか1件
    "Binds to a distinct site on the GABA-A receptor, acting as a positive allosteric modulator that increases the duration of chloride channel opening (unlike benzodiazepines which increase frequency). At higher concentrations, can directly activate GABA-A receptors even without GABA, accounting for their greater overdose lethality. Also inhibits AMPA/kainate glutamate receptors.":
    "",
    # Mephedrone / メフェドロン、3-MMC / 3-メチルメタカチノン、3-Chloromethcathinone、Methylone / メチロン ほか7件
    "Non-selective Monoamine Releaser (Substituted Cathinone)":
    "",
    # Mephedrone / メフェドロン、3-MMC / 3-メチルメタカチノン、3-Chloromethcathinone、Methylone / メチロン ほか7件
    "A β-keto amphetamine that enters dopamine, norepinephrine, and serotonin nerve terminals through their transporters (DAT/NET/SERT) and reverses them, releasing all three monoamines. The dopamine-to-serotonin release ratio sets the character: balanced (e.g. mephedrone) is entactogenic-stimulant, dopamine-dominant is more purely stimulating.":
    "",
    # Pseudoephedrine / プソイドエフェドリン
    "Releases noradrenaline from nerve endings and activates adrenergic receptors, narrowing blood vessels in the nasal lining.":
    "",
    # Pseudoephedrine / プソイドエフェドリン
    "Pseudoephedrine is a sympathomimetic amine with a mixed direct and indirect mechanism of action. It indirectly stimulates α-adrenergic receptors by causing the release of endogenous norepinephrine from neuronal granules, and it directly stimulates β-adrenergic receptors. It increases catecholamine activity at α, β1, and β2 adrenergic receptors.\n\nIt is very similar to ephedrine but considerably weaker, and less able to cause tachycardia or raise systolic blood pressure. Its central effects are weaker than those of amphetamine, while its peripheral effects resemble those of adrenaline.":
    "",
    # Oxytocin / オキシトシン
    "Oxytocin receptor (OXTR) agonist.":
    "",
    # Oxytocin / オキシトシン
    "Cyclic nonapeptide neurohypophyseal hormone (disulfide-bridged, C-amide). OXTR agonism drives uterine contraction and milk letdown peripherally and, via intranasal delivery, social/bonding effects in the CNS.":
    "",
    # Mescaline / メスカリン
    "Mescaline acts similarly to other psychedelics. It binds to and activates the serotonin 5-HT2A receptor with high affinity. How activation of the 5-HT2A receptor produces a psychedelic state is not fully understood, but it likely involves excitation of neurons in the prefrontal cortex. Mescaline is also known to bind to and activate the serotonin 5-HT2C receptor.":
    "",
    # Olanzapine / オランザピン
    "Blocks dopamine D2 and serotonin 5-HT2A receptors, with additional antagonism at other dopamine, serotonin, histamine, muscarinic, and alpha-1 adrenergic receptors.":
    "",
    # Olanzapine / オランザピン
    "Olanzapine antagonizes dopamine D2 and serotonin 5-HT2A receptors, with additional antagonism at histamine H1, muscarinic acetylcholine, and alpha-1 adrenergic receptors. Its H1 and muscarinic activity accounts for sedation and dry mouth, and its H1 and 5-HT2C activity for appetite and weight change. Compared with typical antipsychotics it produces less extrapyramidal motor disturbance and less tardive dyskinesia.":
    "",
    # Naloxone / ナロキソン
    "Competitive μ-Opioid Receptor Antagonist (Short-Acting)":
    "",
    # Naloxone / ナロキソン
    "Acts as a competitive antagonist at μ-opioid receptors (MOR), with lower affinity for κ and δ receptors. Rapidly displaces opioid agonists from MOR, reversing respiratory depression, sedation, and analgesia. Has poor oral bioavailability due to extensive first-pass metabolism, necessitating parenteral or intranasal administration. The short duration of action (30-90 minutes) may require repeat dosing for long-acting opioids.":
    "",
    # Methocarbamol / メトカルバモール、Metaxalone
    "Depresses central nervous system activity; its molecular target is not established.":
    "",
    # Risperidone / リスペリドン
    "Blocks serotonin 5-HT2A and dopamine D2 receptors.":
    "",
    # 2C-B、4-HO-MET、Psilocin / シロシン、4-AcO-DMT ほか16件
    "Serotonin 5-HT2A Receptor Agonist (Classical Psychedelic)":
    "",
    # 2C-B、4-HO-MET、Psilocin / シロシン、4-AcO-DMT ほか16件
    "Primarily acts as an agonist or partial agonist at serotonin 5-HT2A receptors, particularly on layer V pyramidal neurons in the prefrontal cortex. 5-HT2A activation increases glutamate release and enhances cortical excitability, leading to altered perception, cognition, and consciousness. Most classical psychedelics also interact with 5-HT2C, 5-HT1A, and other serotonin receptor subtypes.":
    "",
    # Nitrofurantoin / ニトロフラントイン
    "Forms reactive intermediates inside susceptible bacteria that damage ribosomal proteins and block protein, DNA, RNA, and cell-wall synthesis.":
    "",
    # Mupirocin / ムピロシン
    "Mupirocin is an antibacterial drug.":
    "",
    # Somatropin recombinant
    "Growth hormone acting at growth hormone receptors directly and through local or systemic IGF-1.":
    "",
    # 7-Hydroxymitragynine
    "μ-Opioid Receptor Agonist (Kratom Alkaloid)":
    "",
    # 7-Hydroxymitragynine
    "Activates μ-opioid receptors, producing analgesia, euphoria, respiratory depression and slowed gastrointestinal transit. It is also what mitragynine becomes: CYP3A isoforms convert mitragynine to 7-OH, and the brain concentrations reached that way account for most or all of mitragynine's opioid-mediated analgesia, while mitragynine itself accumulates far above its own binding affinity without appearing to activate the receptor directly (Kruegel et al.). So kratom's opioid effect runs through a conversion step, and depends on CYP3A activity; 7-OH taken directly does not. In the leaf it is a trace alkaloid: under 0.05% of dry mass, against mitragynine's 1–2%.":
    "",
    # Buprenorphine / ブプレノルフィン
    "Buprenorphine is a partial agonist at the mu-opioid receptor and an antagonist at the kappaopioid receptors, an agonist at delta-opioid receptors, and a partial agonist at ORL-1 (nociceptin) receptors. The contributions of these actions to its analgesic profile are unclear.":
    "",
    # Citalopram / エスシタロプラム
    "The mechanism of antidepressant action of escitalopram, the S-enantiomer of racemic citalopram, is presumed to be linked to potentiation of serotonergic activity in the central nervous system (CNS) resulting from its inhibition of CNS neuronal reuptake of serotonin (5-HT).":
    "",
    # Haloperidol / ハロペリドール
    "Blocks central dopamine D2 receptors, and alpha-1 adrenergic receptors with lower affinity.":
    "",
    # Haloperidol / ハロペリドール
    "As a typical antipsychotic, haloperidol has a highly diverse pharmacological profile. It acts primarily as an antagonist at dopamine D receptors and also as an inverse agonist at D receptors. Haloperidol is similarly an antagonist at serotonin 5-HT receptors, though this action is less pronounced than that of quetiapine. Unlike many antipsychotics, haloperidol has little affinity for muscarinic acetylcholine receptors or histamine receptors, and therefore less commonly causes sedation, weight gain, or hypotension.":
    "",
    # Celecoxib / セレコキシブ
    "Inhibits prostaglandin synthesis primarily through cyclooxygenase-2, sparing cyclooxygenase-1 at concentrations reached in humans.":
    "",
    # Methadone
    "Mu-opioid receptor agonist that also antagonizes the NMDA receptor.":
    "",
    # Tizanidine / チザニジン
    "Short-acting central alpha-2 agonist, structurally a short-duration clonidine analogue. Extensively metabolized by hepatic CYP1A2 to inactive metabolites, so CYP1A2 inhibitors (e.g. fluvoxamine, ciprofloxacin) markedly raise tizanidine exposure and are contraindicated.":
    "",
    # CBD
    "Multimodal Modulator (Non-Intoxicating Cannabinoid)":
    "",
    # CBD
    "Does not directly activate CB1 or CB2 receptors at physiological concentrations. Acts as a negative allosteric modulator of CB1, reducing the efficacy of orthosteric agonists such as THC and 2-AG. Agonist at 5-HT1A (anxiolytic), TRPV1 vanilloid channels (analgesic/antipsychotic-linked), and PPARγ nuclear receptors (anti-inflammatory). Inhibits fatty acid amide hydrolase (FAAH), raising endogenous anandamide. Antagonizes the orphan receptor GPR55.":
    "",
    # Famotidine / ファモチジン、Ranitidine / ラニチジン、Cimetidine / シメチジン
    "Blocks histamine H2 receptors on stomach parietal cells, reducing acid secretion.":
    "",
    # Ezetimibe / エゼチミブ
    "Blocks cholesterol absorption in the small intestine, lowering blood cholesterol levels.":
    "",
    # Chlorpromazine、Droperidol / ドロペリドール、Fluphenazine、Trifluoperazine / トリフルオペラジン ほか5件
    "Dopamine D2 Receptor Antagonist (First-Generation Antipsychotic)":
    "",
    # Chlorpromazine、Droperidol / ドロペリドール、Fluphenazine、Trifluoperazine / トリフルオペラジン ほか5件
    "Blocks dopamine D2 receptors in the mesolimbic pathway, reducing dopaminergic neurotransmission associated with positive psychotic symptoms. Also blocks D2 receptors in the nigrostriatal pathway (causing extrapyramidal symptoms), tuberoinfundibular pathway (causing hyperprolactinemia), and mesocortical pathway. Most also antagonize histamine H1, muscarinic, and α1-adrenergic receptors to varying degrees.":
    "",
    # Clopidogrel / クロピドグレル、Prasugrel / プラスグレル
    "Irreversibly blocks the P2Y12 receptor on platelets, reducing platelet activation and aggregation.":
    "",
    # Tadalafil / タダラフィル
    "Selectively inhibits PDE5, preventing degradation of cGMP in smooth muscle. Has a substantially longer half-life than sildenafil, permitting daily dosing and a wider window of efficacy. Also weakly inhibits PDE11, though the clinical significance is unclear.":
    "",
    # Baclofen / バクロフェン
    "Selective GABA-B Receptor Agonist":
    "",
    # Baclofen / バクロフェン
    "Selectively activates GABA-B receptors, Gi/Go-coupled GPCRs that lower neuronal excitability by opening potassium channels and inhibiting voltage-gated calcium channels. Produces antispasticity/muscle relaxation by reducing excitatory transmission at spinal motoneurons. Unlike benzodiazepines and barbiturates, has no action at GABA-A receptors.":
    "",
    # Clindamycin / クリンダマイシン
    "Binds the bacterial 50S ribosomal subunit, blocking protein synthesis.":
    "",
    # Guanfacine / グアンファシン
    "Activates central alpha-2A adrenergic receptors, reducing sympathetic outflow from the brain and lowering heart rate and blood pressure.":
    "",
    # Benzonatate / ベンゾナテート
    "Numbs stretch receptors in the lungs and airways, reducing the cough reflex.":
    "",
    # Atropine / アトロピン
    "Reversible antagonist at muscarinic acetylcholine receptors, without distinguishing the M1, M2 and M3 subgroups.":
    "",
    # Vortioxetine / ボルチオキセチン
    "Multimodal Serotonergic Antidepressant":
    "",
    # Vortioxetine / ボルチオキセチン
    "Combines SERT inhibition with direct modulation of multiple serotonin receptors: agonist at 5-HT1A, partial agonist at 5-HT1B, antagonist at 5-HT1D, 5-HT3, and 5-HT7 receptors. This multimodal mechanism enhances downstream release of serotonin, norepinephrine, dopamine, histamine, and acetylcholine. The 5-HT3 and 5-HT7 antagonism may contribute to procognitive effects.":
    "",
    # CoQ10 / ユビキノン
    "Mitochondrial Electron Carrier and Membrane Antioxidant (Endogenous Role)":
    "",
    # CoQ10 / ユビキノン
    "The body makes coenzyme Q10 itself. In mitochondria it carries electrons from complexes I and II to complex III; reduced, as ubiquinol, it is an antioxidant in cell membranes, directly and by regenerating vitamin E. By mouth it raises blood levels: in volunteers it enriched ubiquinol about fourfold in plasma and LDL, which then resisted oxidation longer in vitro. Uptake elsewhere is less settled: it raised plasma but not muscle levels in young men; in cardiac surgery it raised heart levels and mitochondrial efficiency, but hemodynamics and troponin release did not differ; in rats only liver and plasma rose. No cited work shows a supplement changing energy production in a healthy person.":
    "",
    # Doxylamine / ドキシラミン
    "Doxylamine acts primarily as an inverse agonist at H1 histamine receptors, an action responsible for its antihistaminic and sedative properties. To a lesser extent, doxylamine also acts as an antagonist at muscarinic acetylcholine receptors, an action that underlies its deliriant effects.\n\nDoxylamine is broken down in the liver by the cytochrome P450 enzymes CYP2D6, CYP1A2, and CYP2C9. Its primary metabolites are N-desmethyldoxylamine, N,N-didesmethyldoxylamine, and doxylamine N-oxide. Doxylamine reaches peak plasma concentration 1.5–2.5 hours after administration and has a half-life of 10–12 hours.\n\nAt sufficiently high doses, doxylamine may cause a false positive result on methadone screening tests.\n\nThe oral bioavailability of doxylamine is 24.7% and the intranasal bioavailability is 70.8%.":
    "",
    # Colchicine / コルヒチン
    "Inhibits beta-tubulin polymerization into microtubules, reducing neutrophil activation and migration.":
    "",
    # 5-MeO-DMT / 5-メトキシ-N,N-ジメチルトリプタミン
    "Potent 5-HT1A and 5-HT2A Receptor Agonist":
    "",
    # 5-MeO-DMT / 5-メトキシ-N,N-ジメチルトリプタミン
    "A potent agonist at serotonin 5-HT1A receptors with weaker activity at 5-HT2A (roughly 300-fold 5-HT1A selectivity). The dominant 5-HT1A activation distinguishes it from most classical psychedelics and contributes to its characteristic intense, ego-dissolving effects with relatively less visual distortion. Rapidly metabolized by MAO. The 5-HT1A component may produce cardiovascular effects including hypotension.":
    "",
    # Oseltamivir / オセルタミビル、Zanamivir / ザナミビル
    "Inhibits influenza neuraminidase, blocking release of new viral particles from infected cells.":
    "",
    # Oseltamivir / オセルタミビル
    "Oseltamivir is an antiviral drug with activity against influenza virus.":
    "",
    # Phentermine / フェンテルミン
    "Sympathomimetic amine with pharmacologic activity similar to amphetamine.":
    "",
    # Loperamide / ロペラミド
    "Peripheral μ-Opioid Receptor Agonist":
    "",
    # Loperamide / ロペラミド
    "Acts as a μ-opioid receptor agonist on myenteric plexus neurons in the gastrointestinal tract, reducing peristalsis and intestinal secretion. Does not cross the blood-brain barrier at therapeutic doses due to P-glycoprotein efflux, so it produces antidiarrheal effects without central opioid effects. At very high (supratherapeutic) doses, the efflux mechanism can be overwhelmed, producing central opioid effects and cardiotoxicity.":
    "",
    # Loperamide / ロペラミド
    "Loperamide is an opioid receptor agonist that acts on μ-opioid receptors in the myenteric plexus of the large intestine. Loperamide works similarly to morphine, reducing the activity of the myenteric plexus and thereby reducing the tone of the longitudinal and circular smooth muscle of the intestinal wall. It is considered to have low abuse potential due to its significant first-pass metabolism and P-glycoprotein-mediated efflux at the level of the blood-brain barrier. At ordinary oral exposures, low bioavailability and minimal CNS penetration keep central nervous system opioid effects from appearing; they do occur at far higher oral exposures.\n\nCo-administration of P-glycoprotein inhibitors such as quinidine may allow loperamide to cross the blood-brain barrier and produce central morphine-like effects. Studies have found that loperamide combined with quinidine produces respiratory depression, indicating its central opioid action.\n\nLoperamide is metabolized through the cytochrome P450 (CYP) system and is a substrate of the CYP3A4 isoenzyme. Co-administration of CYP3A4 inhibitors may increase loperamide concentrations.":
    "",
    # Topiramate / トピラマート
    "Multimodal Anticonvulsant":
    "",
    # Topiramate / トピラマート
    "Acts through several mechanisms: blocks voltage-gated sodium channels; potentiates GABA-A receptor activity at a benzodiazepine-independent site; antagonizes AMPA/kainate glutamate receptors; and inhibits carbonic anhydrase (isoenzymes II and IV). Combined GABAergic enhancement and glutamatergic reduction give broad-spectrum anticonvulsant activity, while carbonic-anhydrase inhibition underlies appetite suppression, paresthesia, and a tendency to metabolic acidosis.":
    "",
    # Clozapine / クロザピン
    "Multi-Receptor Antagonist (Atypical Antipsychotic)":
    "",
    # Clozapine / クロザピン
    "Distinguished by high 5-HT2A affinity relative to D2, with uniquely rapid D2 dissociation ('fast-off' theory). Has significant affinity for D1, D3, D4, muscarinic M1/M4, histamine H1, and α1/α2-adrenergic receptors. This broad receptor profile underlies its efficacy in treatment-resistant schizophrenia. Risk of agranulocytosis necessitates blood monitoring.":
    "",
    # Clozapine / クロザピン
    "Clozapine is classified as, and was the first, atypical antipsychotic. It binds to a wide range of central nervous system receptors and exhibits a distinctive pharmacological profile. It is a serotonin antagonist with strong binding affinity for the 5-HT and 5-HT receptor subtypes. Clozapine has clinically significant anticholinergic activity, which may make it one of the very few — possibly the only — antipsychotic that carries an extremely low probability of inducing tardive dyskinesia.\n\nIt also shows strong antagonist affinity at several dopaminergic receptors, but only weak antagonism at the dopamine D2 receptor, which is generally considered to be associated with neuroleptic activity.\n\nAgranulocytosis (severely reduced white blood cell count) is a major adverse reaction associated with the administration of this drug.":
    "",
    # Hydromorphone / ヒドロモルフォン
    "The hydromorphone molecule exerts its effects by binding to and activating μ-opioid receptors as a receptor agonist. This occurs because opioids are structurally similar to endogenous endorphins. Endorphins are associated with analgesia, sedation, cognitive euphoria, and physical euphoria. They can be released in response to pain, intense exercise, orgasm, or excitement. This mimicry of natural endorphins produces the euphoric, analgesic, and anxiolytic effects characteristic of the drug.\n\nThe recreational effects of this compound, including cognitive euphoria and physical euphoria, arise because opioids structurally mimic the endogenous endorphins that are naturally produced in the body and that similarly act on μ-opioid receptor clusters in the brain. Synthetic opioids such as heroin mimic these natural endorphins in a structural manner, thereby producing euphoric, analgesic, and anxiolytic effects. This is because natural endorphins are responsible for reducing pain, inducing sedation, and producing a sense of pleasure. Natural endorphins can be released in response to pain, intense exercise, orgasm, or general excitement.":
    "",
    # Estradiol / エストラジオール
    "Estrogen Receptor Agonist (ERα / ERβ)":
    "",
    # Estradiol / エストラジオール
    "The principal endogenous estrogen. It activates both estrogen receptor subtypes with similar preference; the subtypes sit in different tissues, which could contribute to tissue-selective action (Kuiper 1997). An injected ester is a prodrug released from its oil depot: enzymatic hydrolysis splits the valerate into 17β-estradiol and its fatty acid, handled thereafter as estradiol is after injection (Düsterberg 1985). The depot sets the time course: the cypionate peaks later and lasts longer than the valerate (Oriowo 1980); subcutaneous and intramuscular cypionate give similar exposure (Sierra-Ramírez 2011). Swallowed valerate is mostly lost to first-pass metabolism (Düsterberg 1985).":
    "",
    # Naratriptan / ナラトリプタン、Sumatriptan / スマトリプタン、Frovatriptan / フロバトリプタン、Almotriptan / アルモトリプタン
    "Activates 5-HT1B and 5-HT1D receptors, narrowing cranial blood vessels and reducing pain signaling.":
    "",
    # GHB / 4-ヒドロキシ酪酸ナトリウム
    "GHB Receptor and GABA-B Receptor Agonist":
    "",
    # GHB / 4-ヒドロキシ酪酸ナトリウム
    "Acts as an agonist at the GHB receptor (a distinct Gi/Go-coupled GPCR, GPR172A) and at GABA-B receptors. At lower concentrations, GHB-receptor activation modulates dopamine and glutamate release, producing a stimulatory/euphoric phase; at higher concentrations GABA-B agonism predominates, producing sedation, deep sleep, and anesthesia. An endogenous brain substance synthesized from GABA. The steep dose-response curve makes the margin between recreational and overdose doses dangerously narrow.":
    "",
    # Progesterone / プロゲステロン
    "Steroid that transforms a proliferative endometrium into a secretory endometrium in the presence of estrogen.":
    "",
    # Montelukast / モンテルカスト
    "Leukotriene Receptor Antagonist":
    "",
    # Montelukast / モンテルカスト
    "Selectively antagonizes the cysteinyl leukotriene receptor CysLT1, blocking the bronchoconstrictive and pro-inflammatory effects of the cysteinyl leukotrienes C4, D4, and E4, potent inflammatory mediators released by mast cells, eosinophils, and other immune cells. Reduces bronchospasm, mucus secretion, and eosinophilic airway inflammation in asthma.":
    "",
    # RK-0202
    "Acetylcysteine maintains or restores hepatic glutathione and acts as an alternate conjugation substrate for acetaminophen's reactive metabolite.":
    "",
    # Carisoprodol / カリソプロドール
    "GABA-A Modulator (via Meprobamate Metabolite)":
    "",
    # Carisoprodol / カリソプロドール
    "A carbamate muscle relaxant that is partly metabolized to meprobamate, itself a positive allosteric modulator at GABA-A receptors with barbiturate-like activity. The parent compound also acts directly at GABA-A receptors, allosterically potentiating and, at higher concentrations, directly gating the channel in a barbiturate-like manner (blocked by bemegride but not flumazenil) via a site distinct from the benzodiazepine, barbiturate, and neurosteroid sites; this direct action is partly independent of meprobamate. Produces muscle relaxation, sedation, and anxiolysis. The meprobamate metabolite has a long half-life and contributes to dependence potential.":
    "",
    # Carisoprodol / カリソプロドール
    "The mechanism of action of Carisoprodol in relieving discomfort associated with acute painful musculoskeletal conditions has not been clearly identified. In animal studies, muscle relaxation induced by Carisoprodol is associated with altered interneuronal activity in the spinal cord and in the descending reticular formation of the brain.":
    "",
    # Carisoprodol / カリソプロドール
    "Carisoprodol is a prodrug: besides having some effects of its own, it is metabolized to meprobamate. The precise mechanism of action of meprobamate is not fully understood. It is generally thought to act like benzodiazepines and barbiturates, as a positive allosteric modulator of the GABA receptor. Unlike barbiturates and benzodiazepines, meprobamate has been shown in animal studies to retain most of its effects even in the absence of gamma-aminobutyric acid. Other sources state that meprobamate is also an adenosine reuptake inhibitor, which makes it unusual among hypnotics.\n\nCarisoprodol is metabolized in the liver by the cytochrome P450 2C19 enzyme and has a biological half-life of about two hours. Carisoprodol and its metabolites are excreted by the kidneys in urine.":
    "",
    # Amiodarone / アミオダロン
    "Blocks potassium, calcium, and sodium channels in heart tissue, prolonging the cardiac action potential; also blocks alpha and beta-adrenergic receptors.":
    "",
    # Fluconazole / フルコナゾール
    "Inhibits fungal cytochrome P450 14-alpha-demethylase, blocking ergosterol synthesis in the cell membrane.":
    "",
    # Fluconazole / フルコナゾール
    "Fluconazole is a highly selective inhibitor of fungal cytochrome P-450 dependent enzyme lanosterol 14-α-demethylase. This enzyme functions to convert lanosterol to ergosterol. The subsequent loss of normal sterols correlates with the accumulation of 14-α-methyl sterols in fungi and may be responsible for the fungistatic activity of Fluconazole. Mammalian cell demethylation is much less sensitive to Fluconazole inhibition.":
    "",
    # Pethidine / ペチジン
    "Opioids produce their effects by binding to and activating μ-opioid receptors. This occurs because opioids structurally mimic endogenous endorphins that are naturally present in the body and that likewise act on the μ-opioid receptor system. This structural mimicry accounts for the physical euphoria, analgesia, and anxiolytic effects of opioids. This is because endorphins are responsible for reducing pain, inducing drowsiness, and producing pleasure. They can be released during pain, vigorous exercise, orgasm, or general excitement. The oral bioavailability of pethidine can range from 50% to approximately 60%.\n\nCompared to traditional opioids, pethidine has a highly distinctive pharmacological profile. In addition to being an opioid, pethidine is a muscarinic acetylcholine receptor antagonist. Pethidine is also a dopamine reuptake inhibitor and a norepinephrine reuptake inhibitor. Pethidine is a κ-opioid receptor agonist, and its metabolite norpethidine is a potent serotonin reuptake inhibitor.":
    "",
    # Carbamazepine / カルバマゼピン、Oxcarbazepine / オクスカルバゼピン
    "Voltage-Gated Sodium Channel Blocker":
    "",
    # Carbamazepine / カルバマゼピン
    "Primarily blocks voltage-gated sodium channels by binding their inactivated state, reducing sustained repetitive firing and limiting seizure spread; reduced glutamate release follows secondarily from this sodium-channel blockade. Has additional minor effects on adenosine receptors and voltage-gated calcium channels. The active metabolite carbamazepine-10,11-epoxide contributes to both therapeutic and adverse effects.":
    "",
    # Salbutamol / サルブタモール
    "β2-Adrenergic Receptor Agonist (Short-Acting Bronchodilator)":
    "",
    # Salbutamol / サルブタモール
    "Selectively activates β2-adrenergic receptors on airway smooth muscle, coupling through Gs to stimulate adenylyl cyclase and raise intracellular cAMP. The resulting protein kinase A activation relaxes bronchial smooth muscle, providing rapid bronchodilation. Raised cAMP also inhibits mast cell degranulation and stimulates mucociliary clearance.":
    "",
    # Salbutamol / サルブタモール
    "In vitro studies and in vivo pharmacologic studies have demonstrated that albuterol has a preferential effect on beta 2 -adrenergic receptors compared with isoproterenol. While it is recognized that beta 2 -adrenergic receptors are the predominant receptors in bronchial smooth muscle, data indicate that there is a population of beta 2 -receptors in the human heart existing in a concentration between 10% and 50% of cardiac beta-adrenergic receptors. The precise function of these receptors has not been established. Activation of beta 2 -adrenergic receptors on airway smooth muscle leads to the activation of adenylcyclase and to an increase in the intracellular concentration of cyclic-3′,5′-adenosine monophosphate (cyclic AMP). This increase of cyclic AMP leads to the activation of protein kinase A, which inhibits the phosphorylation of myosin and lowers intracellular ionic calcium concentrations, resulting in relaxation.":
    "",
    # Allopurinol / アロプリノール、Febuxostat / フェブキソスタット
    "Inhibits xanthine oxidase, reducing uric acid production.":
    "",
    # Bismuth subsalicylate / 次サリチル酸ビスマス
    "Coats the stomach lining and has mild antacid, anti-inflammatory, and antimicrobial actions.":
    "",
    # Heparin
    "Binds antithrombin III to enhance its serine protease activity, inactivating coagulation factors Xa and IIa.":
    "",
    # L-Theanine / テアニン
    "Glutamate Analogue with GABAergic and Serotonergic Effects":
    "",
    # L-Theanine / テアニン
    "An amino-acid analogue of glutamate found in tea leaves that crosses the blood-brain barrier. Its receptor pharmacology is poorly characterized: the best-supported direct interaction is low-affinity (micromolar) binding at ionotropic glutamate receptors (NMDA, AMPA, kainate) by structural mimicry of glutamate, which may produce weak antagonism. Animal studies report downstream increases in brain GABA, serotonin, and dopamine and modulation of EEG alpha-wave activity, though these are not established direct receptor actions. Promotes relaxation without sedation and may attenuate the anxiogenic effects of caffeine when co-administered.":
    "",
    # Digoxin / ジゴキシン
    "Inhibits the sodium-potassium ATPase pump in heart cells, increasing intracellular calcium and boosting cardiac contraction; also slows conduction through the AV node.":
    "",
    # Doxepin
    "Blocks the serotonin and norepinephrine transporters, and blocks histamine H1, alpha-1 adrenergic, and muscarinic receptors.":
    "",
    # Doxepin
    "Doxepin binds with high affinity to the histamine H 1 receptor (Ki < 1 nM) where it functions as an antagonist. The exact mechanism by which doxepin exerts its sleep maintenance effect is unknown but is believed due to its antagonism of the H 1 receptor.":
    "",
    # Memantine / メマンチン
    "Low-to-moderate affinity uncompetitive open-channel NMDA receptor antagonist.":
    "",
    # Tapentadol / タペンタドール
    "μ-Opioid Receptor Agonist and Norepinephrine Reuptake Inhibitor":
    "",
    # Tapentadol / タペンタドール
    "Combines μ-opioid receptor (MOR) agonism with norepinephrine reuptake inhibition (NET blockade) in a single molecule. Unlike tramadol, does not require metabolic activation and does not significantly affect serotonin. The dual mechanism provides synergistic analgesia with a lower opioid burden and reduced gastrointestinal side effects relative to equianalgesic classical opioids.":
    "",
    # Phenibut
    "GABA-B Receptor Agonist and α2δ Calcium Channel Ligand":
    "",
    # Phenibut
    "A synthetic phenyl derivative of GABA that, unlike GABA, crosses the blood-brain barrier. Acts as a GABA-B receptor agonist (anxiolytic, sedative) and binds the α2δ subunit of voltage-gated calcium channels in a gabapentinoid manner, reducing excitatory neurotransmitter release; the R-enantiomer's α2δ affinity is comparable to or greater than its GABA-B affinity. At high doses may weakly potentiate GABA-A receptors.":
    "",
    # Phenibut
    "Phenibut has a more complex pharmacological profile than many other depressants. Unlike benzodiazepines, phenibut acts as a full agonist at GABAB receptors, similar to baclofen and high-dose GHB. At higher doses, phenibut loses its selectivity for GABAB and gains additional activity as a GABAA agonist. Phenibut's action at GABAB receptors is responsible for its sedative effects.\n\nPhenibut also binds to and blocks voltage-dependent calcium channels (VDCCs) containing alpha-2-delta subunits, analogously to gabapentinoid drugs such as gabapentin and pregabalin. Both enantiomers of phenibut exhibit this action with similar potency. The R-enantiomer displays fivefold greater affinity for alpha-2-delta-containing voltage-gated calcium channels relative to GABAB receptors, while the S-enantiomer has no activity at GABAB receptors.\n\nThe analgesic effects of phenibut in rodents are mediated not by GABAB receptors but by blockade of voltage-gated calcium channels containing alpha-2-delta subunits.":
    "",
    # Triamcinolone / トリアムシノロン、Budesonide / ブデソニド、Betamethasone / ベタメタゾン、Mometasone ほか18件
    "Activates glucocorticoid receptors, reducing local inflammation and immune activity.":
    "",
    # Sumatriptan / スマトリプタン
    "Sumatriptan is an agonist for a vascular 5-hydroxytryptamine 1 receptor subtype (probably a member of the 5-HT 1D family) having only a weak affinity for 5-HT 1A, 5-HT 5A, and 5-HT 7 receptors and no significant affinity (as measured using standard radioligand binding assays) or pharmacological activity at 5-HT 2, 5-HT 3, or 5-HT 4 receptor subtypes or at alpha 1-, alpha 2-, or beta-adrenergic; dopamine 1; dopamine 2; muscarinic; or benzodiazepine receptors. The vascular 5-HT 1 receptor subtype that sumatriptan activates is present on cranial arteries in both dog and primate, on the human basilar artery, and in the vasculature of human dura mater and mediates vasoconstriction. This action in humans correlates with the relief of migraine headache. In addition to causing vasoconstriction, experimental data from animal studies show that sumatriptan also activates 5-HT 1 receptors on peripheral terminals of the trigeminal nerve innervating cranial blood vessels.":
    "",
    # Mitragynine / ミトラギニン、Kratom
    "Partial μ-Opioid Agonist and Adrenergic/Serotonergic Modulator":
    "",
    # Mitragynine / ミトラギニン
    "The primary alkaloid in kratom. Acts as a partial agonist at μ-opioid receptors (MOR), producing dose-dependent analgesic and euphoric effects. At lower doses, stimulant-like effects are attributed to α2-adrenergic agonism and 5-HT2A antagonism. The metabolite 7-hydroxymitragynine has substantially higher MOR potency. Also acts as a κ-opioid receptor antagonist.":
    "",
    # Phenylephrine / フェニレフリン、Oxymetazoline / オキシメタゾリン
    "An alpha-adrenergic agonist that constricts blood vessels in the nasal lining, shrinking swollen nasal tissue.":
    "",
    # Acyclovir / アシクロビル
    "Blocks viral DNA polymerase and terminates the growing viral DNA chain after incorporation as a nucleoside analog.":
    "",
    # Valacyclovir / バラシクロビル
    "Converts to acyclovir, which blocks viral DNA polymerase and terminates the growing viral DNA chain.":
    "",
    # Chlordiazepoxide / クロルジアゼポキシド
    "Binds the benzodiazepine site of GABA-A receptors, enhancing GABA's inhibitory effect on neurons.":
    "",
    # Chlordiazepoxide / クロルジアゼポキシド
    "Chlordiazepoxide is a prodrug of nordazepam. Nordazepam acts as a partial agonist at ω1 and ω2 benzodiazepine receptors, which are allosteric sites on GABA-A receptors. Conformational changes caused by van der Waals forces increase GABA-A receptor activation by about 300%. Nordazepam is a metabolite of many benzodiazepines and is slowly metabolized to oxazepam (which has full agonist activity), followed by conjugation.":
    "",
    # Levofloxacin / レボフロキサシン半水和物
    "Bacterial DNA Gyrase and Topoisomerase IV Inhibitor":
    "",
    # Levofloxacin / レボフロキサシン半水和物
    "Inhibits bacterial DNA gyrase (topoisomerase II) and topoisomerase IV, enzymes essential for DNA replication, transcription, repair, and recombination. DNA gyrase inhibition prevents supercoil relaxation; topoisomerase IV inhibition prevents daughter chromosome separation. These actions are bactericidal. Human topoisomerases are structurally different, providing selectivity.":
    "",
    # Valproate / バルプロ酸
    "Multimodal Anticonvulsant and Mood Stabilizer":
    "",
    # Valproate / バルプロ酸
    "Acts through several mechanisms: raises brain GABA by inhibiting GABA transaminase and enhancing GABA synthesis; blocks voltage-gated sodium channels to reduce repetitive neuronal firing; inhibits T-type calcium channels in thalamic neurons; and inhibits histone deacetylases (HDACs).":
    "",
    # Carvedilol / カルベジロール
    "Non-Selective β-Blocker with α1 Antagonism and Antioxidant Properties":
    "",
    # Carvedilol / カルベジロール
    "Blocks β1-, β2-, and α1-adrenergic receptors, combining cardiac output reduction with arterial vasodilation. The α1 blockade produces direct vasodilation, distinguishing it from pure β-blockers. Also exhibits antioxidant and anti-proliferative properties that may contribute additional cardiovascular protection beyond blood-pressure lowering.":
    "",
    # Carvedilol / カルベジロール
    "Carvedilol is a racemic mixture in which nonselective β‑adrenoreceptor blocking activity is present in the S(-) enantiomer and α 1 ‑adrenergic blocking activity is present in both R(+) and S(-) enantiomers at equal potency. Carvedilol has no intrinsic sympathomimetic activity.":
    "",
    # Dicyclomine / ジサイクロミン
    "Blocks acetylcholine receptors and acts directly on smooth muscle, relieving gastrointestinal spasms.":
    "",
    # Tamsulosin / タムスロシン、Silodosin / シロドシン
    "Selectively blocks alpha-1A adrenergic receptors in the prostate, relaxing smooth muscle around the bladder neck.":
    "",
    # Amantadine / アマンタジン
    "Amantadine is a weak NMDA receptor antagonist (Ki = 10 µM) that increases dopamine release and blocks dopamine reuptake. It also inhibits nicotinic acetylcholine receptors (nAChRs).\n\nAmantadine has been found to bind to and act as an agonist at the σ1 receptor (Ki = 7.44 µM), and activation of the σ1 receptor has been implicated in the dopaminergic effects.\n\nThe antiviral and psychoactive mechanisms of action of amantadine are unrelated. The mechanism underlying amantadine's antiviral activity involves interference with the viral protein M2, a proton channel.":
    "",
    # Ipratropium、Glycopyrrolate、Tiotropium / チオトロピウム、Umeclidinium ほか1件
    "Blocks muscarinic receptors in the airways, relaxing airway smooth muscle.":
    "",
    # Vitamin D3 / コレカルシフェロール
    "Prohormone of Calcitriol, the Vitamin D Receptor Ligand (Essential Nutrient)":
    "",
    # Vitamin D3 / コレカルシフェロール
    "Cholecalciferol is inactive itself and needs two hydroxylations. In the liver it becomes 25-hydroxyvitamin D (25(OH)D), mainly through CYP2R1, a step with little if any feedback regulation; CYP27B1, chiefly in the kidney, then makes 1,25-dihydroxyvitamin D (calcitriol). Calcitriol binds the vitamin D receptor, a nuclear receptor that usually pairs with RXR to regulate gene transcription. Parathyroid hormone stimulates CYP27B1, while FGF23 and calcitriol itself inhibit it, and calcitriol induces CYP24A1, which breaks down both 25(OH)D and calcitriol. The result is greater calcium absorption from the gut and the calcium and phosphate levels that bone mineralization needs.":
    "",
    # Zidovudine / ジドブジン
    "Zidovudine is an antiRetroviral agent.":
    "",
    # Valsartan / バルサルタン、Olmesartan / オルメサルタン
    "Angiotensin II Receptor Blocker (ARB)":
    "",
    # Valsartan / バルサルタン、Olmesartan / オルメサルタン
    "Selectively blocks angiotensin II type 1 (AT1) receptors, preventing the vasoconstrictive, aldosterone-secreting, and growth-promoting effects of angiotensin II. Unlike ACE inhibitors, ARBs do not affect bradykinin metabolism and therefore do not cause cough. Provides similar hemodynamic effects to ACE inhibitors through a different mechanism.":
    "",
    # Tianeptine / チアネプチン
    "μ-Opioid Receptor Agonist (Atypical Antidepressant)":
    "",
    # Tianeptine / チアネプチン
    "Historically classified as a serotonin reuptake enhancer, but now understood to act primarily as a full agonist at μ-opioid receptors (MOR) and, more weakly, δ-opioid receptors. MOR activation in the mesolimbic system produces antidepressant, anxiolytic, and analgesic effects. Also modulates glutamatergic neurotransmission and neuroplasticity in the hippocampus and amygdala.":
    "",
    # Meprobamate / メプロバメート
    "The precise mechanism of action of meprobamate has not been fully worked out. It is generally thought to act like benzodiazepines and barbiturates, as a positive allosteric modulator of the GABA receptor. Unlike barbiturates and benzodiazepines, animal studies show that meprobamate retains most of its effects even in the absence of gamma-aminobutyric acid, so it may also be a direct agonist of the GABA receptor. Other research indicates that meprobamate is also an adenosine reuptake inhibitor, which makes it quite unusual among hypnotics.":
    "",
    # Prazosin / プラゾシン
    "Blocks alpha-1 adrenergic receptors, relaxing blood vessel smooth muscle and lowering vascular resistance.":
    "",
    # Levetiracetam / レベチラセタム
    "Binds the synaptic vesicle protein SV2A, modulating neurotransmitter release.":
    "",
    # Diltiazem / ジルチアゼム、Verapamil / ベラパミル
    "Blocks L-type calcium channels in blood vessels and heart muscle, causing vasodilation and reduced heart contractility.":
    "",
    # Amoxicillin-Clavulanate
    "Amoxicillin blocks bacterial cell-wall synthesis, and clavulanate inhibits the beta-lactamase enzymes that break amoxicillin down.":
    "",
    # Cariprazine / カリプラジン
    "D3-Preferring Dopamine Partial Agonist":
    "",
    # Cariprazine / カリプラジン
    "Partial agonist at dopamine D3 and D2 receptors with preferential affinity for D3 (roughly 5- to 10-fold). D3 occupancy in the mesolimbic pathway may particularly benefit negative symptoms, cognitive deficits, and anhedonia. Also a partial agonist at 5-HT1A and an antagonist at 5-HT2B (high affinity) and 5-HT2A receptors. An active metabolite has a very long half-life.":
    "",
    # Phenazopyridine / フェナゾピリジン
    "Acts locally on the urinary tract lining as it is excreted; its molecular target is not established.":
    "",
    # Agomelatine / アゴメラチン
    "Melatonin Receptor Agonist and 5-HT2C Antagonist":
    "",
    # Agomelatine / アゴメラチン
    "Agonizes melatonin MT1 and MT2 receptors, resynchronizing circadian rhythms and improving sleep architecture. Simultaneously antagonizes serotonin 5-HT2C receptors, which disinhibits norepinephrine and dopamine release in the prefrontal cortex. This dual mechanism provides antidepressant effects without the sexual dysfunction, weight gain, or discontinuation syndrome associated with serotonin reuptake inhibitors.":
    "",
    # Levonorgestrel / レボノルゲストレル、Norgestimate / ノルゲスチマート
    "Progestin that suppresses ovulation, thickens cervical mucus and alters the endometrium.":
    "",
    # Budesonide / ブデソニド
    "Budesonide is an anti-inflammatory corticosteroid that exhibits potent glucocorticoid activity and weak mineralocorticoid activity. In standard in vitro and animal models, budesonide has approximately a 200-fold higher affinity for the glucocorticoid receptor and a 1000-fold higher topical anti-inflammatory potency than cortisol (rat croton oil ear edema assay). As a measure of systemic activity, budesonide is 40 times more potent than cortisol when administered subcutaneously and 25 times more potent when administered orally in the rat thymus involution assay. The clinical significance of these findings is unknown. The activity of Pulmicort Respules is due to the parent drug, budesonide. In glucocorticoid receptor affinity studies, the 22R form was two times as active as the 22S epimer. In vitro studies indicated that the two forms of budesonide do not interconvert. The precise mechanism of corticosteroid actions on inflammation in asthma is not well known.":
    "",
    # Cathinone
    "Cathinone is transported into the neuron by DAT/NET and reverses the transporter, driving dopamine and noradrenaline efflux in the same manner as amphetamine. The β-keto substituent raises polarity and lowers blood-brain-barrier permeability, which is why the same intrinsic releasing potency reads as a weaker, shorter subjective effect. Serotonergic release is minor, so the profile is stimulant rather than entactogenic. Natural khat contains the (S)-(−) enantiomer, the more active of the two.":
    "",
    # 3,4-Methylenedioxyamphetamine / 3,4-メチレンジオキシアンフェタミン
    "Serotonin-Predominant Monoamine Releasing Agent":
    "",
    # 3,4-Methylenedioxyamphetamine / 3,4-メチレンジオキシアンフェタミン
    "A monoamine releasing agent with strong serotonergic predominance, releasing serotonin, dopamine, and norepinephrine via transporter reversal. Also a direct agonist at 5-HT2A (and 5-HT2B/5-HT2C) receptors; this direct 5-HT2A agonism gives it more pronounced psychedelic effects than MDMA, alongside empathogenic effects from serotonin release.":
    "",
    # Clarithromycin / クラリスロマイシン
    "Inhibits bacterial protein synthesis by binding the 50S ribosomal subunit.":
    "",
    # Sulfamethoxazole-Trimethoprim
    "Sulfamethoxazole blocks bacterial folic acid synthesis by competing with PABA, and trimethoprim inhibits the enzyme dihydrofolate reductase in the same pathway.":
    "",
    # A-pvp、MDPV / メチレンジオキシピロバレロン、MDPHP、Pyrovalerone / ピロバレロン ほか1件
    "Dopamine–Norepinephrine Reuptake Inhibitor (Pyrovalerone Cathinone)":
    "",
    # A-pvp、MDPV / メチレンジオキシピロバレロン、MDPHP、Pyrovalerone / ピロバレロン ほか1件
    "A pyrrolidine cathinone that potently blocks the dopamine and norepinephrine transporters (DAT/NET) without releasing monoamines and with little serotonergic activity. The strong, long-lasting rise in dopamine and norepinephrine is intensely stimulating and carries a high risk of compulsive redosing.":
    "",
    # Pramipexole / プラミペキソール
    "Activates dopamine D2 and D3 receptors in the brain.":
    "",
    # Fluorouracil / フルオロウラシル
    "Converted to FdUMP, FUTP and FdUTP, inhibiting thymidylate synthase and incorporating into RNA and DNA.":
    "",
    # Varenicline
    "Partially activates alpha-4-beta-2 nicotinic acetylcholine receptors while blocking nicotine from binding there.":
    "",
    # Phenytoin / フェニトイン
    "Blocks voltage-gated sodium channels in neurons, limiting repetitive firing.":
    "",
    # Nifedipine / ニフェジピン
    "Blocks calcium channels in vascular and heart muscle, causing blood vessels to widen.":
    "",
    # 5-Hydroxytryptophan / 5-ヒドロキシトリプトファン
    "Serotonin Precursor":
    "",
    # 5-Hydroxytryptophan / 5-ヒドロキシトリプトファン
    "The immediate biosynthetic precursor to serotonin (5-HT). Crosses the blood-brain barrier and is converted to serotonin by aromatic L-amino acid decarboxylase (AADC), bypassing the rate-limiting tryptophan hydroxylase step that gates serotonin synthesis from tryptophan. Increases central serotonin synthesis. Should not be combined with serotonergic agents due to serotonin syndrome risk.":
    "",
    # Yohimbine / ヨヒンビン
    "Yohimbine mainly blocks alpha-2 adrenergic receptors, raising norepinephrine release by removing the presynaptic autoreceptor brake on it. Blockade of alpha-2 adrenergic receptors raises blood pressure, releases insulin, and lowers blood glucose levels. Yohimbine also blocks alpha-1 adrenergic receptors, albeit with lower affinity. It also weakly inhibits monoamine oxidase.\n\nAt higher concentrations, yohimbine acts as an antagonist at dopamine D2 and D3 receptors, serotonin 5-HT1A, 5-HT1B, and 5-HT2A receptors, and as a partial agonist at 5-HT1A receptors.":
    "",
    # Dexmedetomidine / デクスメデトミジン
    "Relatively selective alpha-2 adrenergic receptor agonist with sedative properties.":
    "",
    # 1,4-Butanediol / 1,4-ブタンジオール、GBL / γ-ブチロラクトン
    "Prodrug → GHB (GABA-B Agonist)":
    "",
    # 1,4-Butanediol / 1,4-ブタンジオール
    "A prodrug converted to GHB via alcohol dehydrogenase and aldehyde dehydrogenase. The active form acts on GHB and GABA-B receptors. Onset and duration depend on hepatic enzyme activity; co-ingestion with ethanol competitively inhibits ADH-mediated conversion, unpredictably delaying and prolonging effects.":
    "",
    # Piracetam / ピラセタム
    "The mechanism of action of piracetam, like that of racetams in general, is not yet fully understood. The drug affects neuronal and vascular function and influences cognitive function, but does not act as a sedative or stimulant. Piracetam is a positive allosteric modulator of AMPA receptors. It is hypothesized to act on ion channels or ion carriers, resulting in increased neuronal excitability. GABA brain metabolism and GABA receptors are not affected by piracetam.\n\nAmong its other effects, it has been found to increase blood flow and oxygen consumption in certain brain regions, though this may be a secondary consequence of increased brain activity rather than the drug's primary action or mechanism. Piracetam also improves the function of the neurotransmitter acetylcholine via muscarinic cholinergic (ACh) receptors, which are associated with memory processes.\n\nAlthough the precise mechanism remains incompletely understood, it is this combination of multiple complex actions that accounts for piracetam's nootropic effects.":
    "",
    # Clomiphene / クロミフェン
    "Competes with estrogen for estrogen-receptor binding sites, raising the release of pituitary gonadotropins.":
    "",
    # Brexpiprazole / ブレクスピプラゾール
    "Serotonin-Dopamine Activity Modulator (D2 Partial Agonist)":
    "",
    # Brexpiprazole / ブレクスピプラゾール
    "A partial agonist at dopamine D2 and serotonin 5-HT1A receptors and an antagonist at 5-HT2A receptors. Relative to aripiprazole, has lower intrinsic activity at D2 (more antagonist-like) and stronger 5-HT1A partial agonism, which may reduce akathisia and improve tolerability.":
    "",
    # Oxcarbazepine / オクスカルバゼピン
    "A keto derivative of carbamazepine that blocks voltage-gated sodium channels in their inactivated state. Largely a prodrug, rapidly reduced to its active metabolite licarbazepine (monohydroxy derivative, MHD), which carries most of the activity. Compared with carbamazepine it has a more favorable interaction profile owing to weaker hepatic enzyme induction and no epoxide metabolite.":
    "",
    # Oxycodone-Acetaminophen
    "Oxycodone activates mu-opioid receptors, and acetaminophen reduces prostaglandin synthesis in the brain.":
    "",
    # Letrozole / レトロゾール
    "Nonsteroidal (type II/triazole) aromatase inhibitor; competitive and reversible CYP19 inhibitor.":
    "",
    # Letrozole / レトロゾール
    "Competitively and reversibly inhibits CYP19 (aromatase), reducing estradiol synthesis by 75–95% at 2.5 mg/day. No effect on adrenal steroidogenesis at therapeutic doses. Selectivity >10,000× for aromatase over other CYPs. FDA-approved for breast cancer. WADA S4.1 prohibited in sport. CYP3A4 and CYP2A6 metabolism.":
    "",
    # 25I-NBOMe
    "Full 5-HT2A Receptor Agonist (High Potency)":
    "",
    # 25I-NBOMe
    "An N-benzylmethoxy (NBOMe) phenethylamine that acts as a highly potent full agonist at serotonin 5-HT2A receptors. Its very high 5-HT2A potency is associated with a steep dose-response curve and a narrow margin of safety, with risk of seizures and vasoconstriction that exceeds that of classical psychedelics.":
    "",
    # Selegiline / セレギリン
    "Selective MAO-B Inhibitor":
    "",
    # Selegiline / セレギリン
    "Selectively inhibits monoamine oxidase B (MAO-B), which preferentially metabolizes dopamine and phenylethylamine in the brain. At selective doses, increases dopamine availability without significantly affecting serotonin or norepinephrine metabolism, and without requiring dietary tyramine restriction. At higher doses, selectivity is lost and MAO-A is also inhibited.":
    "",
    # Ropinirole / ロピニロール
    "Activates dopamine D2 receptors in the brain.":
    "",
    # Flibanserin / フリバンセリン
    "Activates serotonin 5-HT1A receptors while blocking 5-HT2A receptors.":
    "",
    # Alpha-Lipoic Acid / α-リポ酸
    "Mitochondrial Enzyme Cofactor; Lipoic/Dihydrolipoic Acid Redox Pair":
    "",
    # Alpha-Lipoic Acid / α-リポ酸
    "As lipoamide on mitochondrial enzymes, R-lipoic acid is the cofactor of pyruvate and 2-oxoglutarate dehydrogenases and of glycine cleavage; the body seems to make enough itself. Supplements are free lipoic acid, usually racemic, which cells reduce to dihydrolipoic acid; taken by mouth it may not serve as the cofactor. The pair scavenges oxidants in chemical and cell systems, but free lipoic acid leaves tissues quickly, so a direct antioxidant role is questioned; cell and animal work points to Nrf2, AMPK and PI3K signaling. In type 2 diabetes a small pilot found 27% more insulin-stimulated glucose disposal than placebo; pooled trials found glucose-marker changes below clinical importance.":
    "",
    # Thujone / ツジョン
    "Thujone is a GABAA receptor antagonist — more specifically, a competitive GABAA receptor antagonist. Because it inhibits the activation of GABA receptors, neurons fire more readily, which can trigger muscle spasms and convulsions. This interaction with GABAA receptors is specific to α-thujone.":
    "",
    # Vilazodone / ビラゾドン
    "SSRI and 5-HT1A Partial Agonist":
    "",
    # Vilazodone / ビラゾドン
    "Combines serotonin reuptake inhibition (SERT blockade) with partial agonism at serotonin 5-HT1A receptors. The 5-HT1A partial agonism may accelerate the onset of action by partially bypassing the delayed desensitization of presynaptic autoreceptors required by pure SSRIs, and may produce fewer sexual side effects.":
    "",
    # Norethisterone / ノルエチステロン
    "Progestin that suppresses ovulation, thickens cervical mucus, lowers the midcycle LH and FSH peaks, and alters the endometrium.":
    "",
    # Cefuroxime / セフロキシム
    "Cefuroxime is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis. Cefuroxime has activity in the presence of some beta-lactamases, both penicillinases and cephalosporinases, of Gram-negative and Gram-positive bacteria.":
    "",
    # Dextropropoxyphene / プロポキシフェン
    "Opioids produce their effects by binding to and activating μ-opioid receptors. This occurs because opioids structurally mimic endogenous endorphins that are naturally present in the body and that likewise act on the μ-opioid receptor system. This structural mimicry of natural endorphins accounts for opioids' physical euphoria, analgesia, and anxiolytic effects. This is because endorphins are responsible for reducing pain, inducing drowsiness, and producing pleasure. They are released during pain, vigorous exercise, orgasm, or general excitement.\n\nUnlike most opioids, dextropropoxyphene is also a weak serotonin reuptake inhibitor and a potent nicotinic acetylcholine receptor antagonist. Dextropropoxyphene has a bioavailability of approximately 40% and is metabolized by the cytochrome P450 3A4 enzyme. The enantiomer levopropoxyphene lacks analgesic activity but retains cough suppressant effects.":
    "",
    # GBL / γ-ブチロラクトン
    "A prodrug rapidly converted to GHB (gamma-hydroxybutyrate) by peripheral lactonases. The active form acts as an agonist at GHB receptors and GABA-B receptors. Faster onset than oral GHB owing to more rapid absorption and conversion, but carries the same steep dose-response curve and overdose risk.":
    "",
    # Pioglitazone / ピオグリタゾン、Rosiglitazone / ロシグリタゾン
    "Activates PPAR-gamma receptors, increasing peripheral insulin sensitivity.":
    "",
    # Azelastine / アゼラスチン
    "Blocks histamine at peripheral H1 receptors, reducing nasal allergy symptoms.":
    "",
    # Phenylpiracetam、Aniracetam / アニラセタム、Oxiracetam / オキシラセタム、Fasoracetam / ファソラセタム ほか2件
    "Racetam Nootropic (Glutamatergic/Cholinergic Modulator)":
    "",
    # Phenylpiracetam、Aniracetam / アニラセタム、Oxiracetam / オキシラセタム、Fasoracetam / ファソラセタム ほか2件
    "Exact mechanism not fully established. Modulates AMPA-type glutamate receptors (positive allosteric modulation), enhancing glutamatergic neurotransmission and synaptic plasticity. May also increase acetylcholine turnover and improve cerebral blood flow. Individual racetams vary in their receptor selectivity and additional mechanisms.":
    "",
    # Lacosamide / ラコサミド
    "Enhances slow inactivation of voltage-gated sodium channels, stabilizing overactive neurons; also binds CRMP2.":
    "",
    # Bisacodyl / ビサコジル、Senna
    "Stimulates colon muscle contractions and increases water content in the stool.":
    "",
    # Ticagrelor / チカグレロル
    "Reversibly blocks the P2Y12 receptor on platelets, reducing platelet activation and aggregation.":
    "",
    # Rizatriptan / リザトリプタン、Eletriptan / エレトリプタン
    "Serotonin 5-HT1B/1D Receptor Agonist (Triptan)":
    "",
    # Rizatriptan / リザトリプタン、Eletriptan / エレトリプタン
    "Selectively activates serotonin 5-HT1B receptors on cranial blood vessels (causing vasoconstriction of dilated meningeal arteries) and 5-HT1D receptors on trigeminal nerve terminals (inhibiting release of vasoactive neuropeptides including CGRP and substance P). This dual action reverses the pathophysiology of migraine: vasodilation and neurogenic inflammation.":
    "",
    # Sitagliptin / シタグリプチン、Linagliptin / リナグリプチン、Saxagliptin、Alogliptin / アログリプチン
    "Inhibits the enzyme DPP-4, raising incretin hormone levels and increasing insulin secretion.":
    "",
    # SLU-PP-332
    "Pan-ERR agonist (ERRα/ERRβ/ERRγ); recruits PGC-1α → mitochondrial biogenesis and fatty acid oxidation.":
    "",
    # SLU-PP-332
    "Small molecule pan-estrogen-related receptor agonist with highest potency at ERRα; recruits PGC-1α coactivator to increase mitochondrial biogenesis, fatty acid oxidation, and OXPHOS gene expression. Increases Type IIa muscle fibers and exercise endurance in mice. ERRα-dependent mechanism confirmed by knockout. No human studies; poor drug-like properties (no published oral bioavailability in humans).":
    "",
    # Enalapril / エナラプリル
    "Hydrolyzed to enalaprilat, which inhibits angiotensin-converting enzyme and lowers plasma angiotensin II and aldosterone.":
    "",
    # Bicalutamide / ビカルタミド
    "Non-steroidal androgen receptor inhibitor, competitively binding cytosolic androgen receptors in target tissue.":
    "",
    # Mesalazine / メサラジン
    "Acts locally on intestinal mucosa, blocking production of cyclooxygenase and lipoxygenase arachidonic acid metabolites.":
    "",
    # CDP-Choline / CDP-コリン
    "Cholinergic Precursor and Membrane Phospholipid Source":
    "",
    # CDP-Choline / CDP-コリン
    "An endogenous intermediate in phosphatidylcholine synthesis. Supplies both choline (for acetylcholine synthesis) and cytidine (converted to uridine, which supports synaptic membrane phospholipid formation via the Kennedy pathway). Chronic exposure is associated with modest, indirect increases in striatal dopamine receptor density and dopamine release, in addition to cholinergic effects. Supports neuronal membrane integrity and repair.":
    "",
    # CDP-Choline / CDP-コリン
    "CDP-choline breaks down into two key components: choline and cytidine. Choline and its metabolites are primarily used for three important physiological purposes: maintaining the structural integrity of cell membranes, participating in cell membrane signaling, and supporting cholinergic neurotransmission (i.e., the synthesis of acetylcholine). This process essentially allows acetylcholine to accumulate to higher levels than would otherwise occur. Because acetylcholine is involved in memory function, this may partly explain the compound's nootropic effects.\n\nCytidine is the second metabolite and is a key intermediate in the synthesis of uridine, which in turn increases the efficiency of phosphatidylcholine synthesis. Uridine supplementation also appears to enhance dopamine release from activated neurons without meaningfully affecting baseline dopamine levels. This may explain the improvements in spatial short-term memory, recognition, recall, attention, and executive function observed with long-term supplementation.":
    "",
    # Dabigatran / ダビガトラン
    "Directly inhibits thrombin, blocking a step in the blood clotting cascade.":
    "",
    # Orphenadrine / オルフェナドリン
    "Blocks muscarinic acetylcholine receptors and NMDA receptors in the central nervous system, and blocks histamine H1 receptors.":
    "",
    # Salvinorin A
    "Selective κ-Opioid Receptor Agonist (Salvinorin A)":
    "",
    # Salvinorin A
    "The active compound, salvinorin A, is a structurally unique non-nitrogenous terpenoid that acts as a highly potent and selective agonist at κ-opioid receptors (KOR). Unlike virtually all other known psychoactive compounds, it has no significant activity at serotonin 5-HT2A receptors. KOR activation in the claustrum and prefrontal cortex produces intensely dissociative and hallucinatory effects.":
    "",
    # Cefazolin / セファゾリン
    "Cefazolin is an antibacterial drug.":
    "",
    # Docusate
    "Reduces stool surface tension, letting water and fat mix in to soften the stool.":
    "",
    # Tocilizumab / トシリズマブ
    "Binds soluble and membrane-bound IL-6 receptors, inhibiting IL-6-mediated signaling.":
    "",
    # Methcathinone / メトカチノン
    "Norepinephrine–Dopamine Releasing Agent (Substituted Cathinone)":
    "",
    # Methcathinone / メトカチノン
    "A β-keto amphetamine that enters norepinephrine and dopamine nerve terminals through their transporters and reverses them, releasing both catecholamines with equal potency. Release at the serotonin transporter takes four orders of magnitude more drug, so the effect is a catecholamine-dominant stimulant rather than an entactogen.":
    "",
    # Ramelteon / ラメルテオン
    "Activates melatonin MT1 and MT2 receptors.":
    "",
    # JWH-018、Nabilone / ナビロン、分類 Cannabinoid
    "Cannabinoid CB1/CB2 Receptor Agonist":
    "",
    # JWH-018、Nabilone / ナビロン、分類 Cannabinoid
    "Acts as an agonist at cannabinoid CB1 receptors in the central nervous system and CB2 receptors in immune tissues. CB1 activation inhibits adenylyl cyclase and modulates ion channels via Gi/Go proteins, reducing neurotransmitter release (particularly GABA and glutamate) in brain regions involved in reward, memory, coordination, and pain perception.":
    "",
    # Pravastatin / プラバスタチンナトリウム、Pitavastatin / ピタバスタチン、Fluvastatin / フルバスタチン
    "Inhibits HMG-CoA reductase, reducing cholesterol synthesis in the liver.":
    "",
    # Pravastatin / プラバスタチンナトリウム
    "Pravastatin is a reversible inhibitor of 3-hydroxy-3-methylglutaryl-coenzyme A (HMG-CoA) reductase, the enzyme that catalyzes the conversion of HMG-CoA to mevalonate, an early and rate limiting step in the biosynthetic pathway for cholesterol. In addition, pravastatin reduces VLDL and TG and increases HDL-C.":
    "",
    # Insulin glargine / インスリングラルギン、Insulin aspart、Insulin lispro / インスリンリスプロ、Insulin degludec / インスリン デグルデク ほか2件
    "Binds insulin receptors, increasing glucose uptake into muscle and fat and reducing glucose production by the liver.":
    "",
    # Lenalidomide / レナリドミド
    "Binds cereblon in a cullin-RING E3 ubiquitin ligase complex, targeting Aiolos, Ikaros and CK1-alpha for degradation.":
    "",
    # Oxymorphone / オキシモルホン、Sufentanil / スフェンタニル
    "μ-Opioid Receptor (MOR) Full Agonist":
    "",
    # Oxymorphone / オキシモルホン、Sufentanil / スフェンタニル
    "Acts as a full agonist at μ-opioid receptors (MOR), G-protein coupled receptors distributed throughout the central and peripheral nervous system. MOR activation inhibits adenylyl cyclase, opens inwardly rectifying potassium channels, and closes voltage-gated calcium channels, reducing neuronal excitability and neurotransmitter release. Produces analgesia, euphoria, respiratory depression, and decreased gastrointestinal motility.":
    "",
    # Zaleplon / ザレプロン
    "Zaleplon's pharmacology resembles that of the benzodiazepines but is more selective: it binds preferentially to the benzodiazepine site on GABAA receptors containing the α1 subunit (formerly called BZ1 or ω1 receptors), which mainly mediate the sedative effects of benzodiazepines.\n\nUnlike zolpidem, zaleplon also has considerable affinity for the benzodiazepine site on some GABAA receptors containing α2 and α3 subunits, which are associated with the anxiolytic and muscle-relaxant effects of benzodiazepines. Zaleplon is more selective at these sites than lorazepam or zopiclone.\n\nZaleplon increases EEG power density in the δ band and decreases energy in the θ band. Unlike non-selective benzodiazepines and zopiclone, it does not increase power in the β band.\n\nThe pharmacology behind the bizarre hallucinations this compound can cause is unclear and appears not to have been studied directly.":
    "",
    # Phenelzine / フェネルジン、Tranylcypromine / トラニルシプロミン、Isocarboxazid / イソカルボキサジド
    "Irreversible Monoamine Oxidase Inhibitor (MAOI)":
    "",
    # Phenelzine / フェネルジン、Tranylcypromine / トラニルシプロミン、Isocarboxazid / イソカルボキサジド
    "Irreversibly inhibits monoamine oxidase enzymes (MAO-A and MAO-B), which are responsible for the oxidative deamination of monoamine neurotransmitters. MAO-A primarily metabolizes serotonin, norepinephrine, and dopamine; MAO-B primarily metabolizes phenylethylamine and dopamine. Inhibition increases synaptic levels of all monoamines. Requires dietary tyramine restriction due to risk of hypertensive crisis.":
    "",
    # Moclobemide / モクロベミド
    "Reversible Inhibitor of Monoamine Oxidase A (RIMA)":
    "",
    # Moclobemide / モクロベミド
    "Selectively and reversibly inhibits MAO-A, increasing synaptic serotonin and norepinephrine. Unlike irreversible MAOIs, the reversible binding allows dietary tyramine to compete for the enzyme, significantly reducing the risk of hypertensive crisis and eliminating the need for strict dietary restrictions.":
    "",
    # GW-501516
    "Peroxisome proliferator-activated receptor delta (PPARδ/PPARβ) agonist; does not bind the androgen receptor. Upregulates genes for fatty acid oxidation and mitochondrial biogenesis. Human PK is sparse. GSK discontinued development in 2007 due to multi-organ carcinogenicity in 2-year rodent studies at human-equivalent doses. WADA issued a specific safety warning.":
    "",
    # Remifentanil / レミフェンタニル
    "Mu-opioid receptor agonist rapidly hydrolyzed by nonspecific blood and tissue esterases.":
    "",
    # Progesterone Oral Contraceptive - Drospirenone、Progesterone Oral Contraceptive - Norethindrone
    "A progestin that blocks ovulation, thickens cervical mucus, and thins the uterine lining.":
    "",
    # Rimegepant、Ubrogepant、Erenumab
    "Blocks the CGRP receptor, stopping CGRP from binding and activating it.":
    "",
    # Anastrozole / アナストロゾール
    "Selective non-steroidal aromatase inhibitor, lowering conversion of adrenal androgens to estrone and estradiol.":
    "",
    # Evolocumab / エボロクマブ
    "Monoclonal IgG2 that binds PCSK9 and blocks PCSK9-mediated degradation of the LDL receptor.":
    "",
    # Vardenafil、Avanafil
    "Inhibits phosphodiesterase type 5, increasing cGMP to relax smooth muscle and increase blood flow to the penis.":
    "",
    # Tesofensine
    "SNDRI; inhibits DAT, NET, and SERT → appetite suppression via hypothalamic circuits. Possible GLP-1 pathway potentiation. Active metabolite M1 via CYP3A4. t½ ~9 days (220 h): extremely long, requires weeks to reach steady state; dose titration essential. Approved in Mexico as Tesomet (tesofensine + metoprolol 25 mg to offset HR increase). WADA S6 in-competition.":
    "",
    # Carbidopa-Levodopa
    "Levodopa is converted to dopamine in the brain, replacing dopamine lost in Parkinson's disease, while carbidopa blocks its breakdown outside the brain.":
    "",
    # Methylcellulose / メチルセルロース
    "Absorbs water in the intestine as a fiber, softening and bulking the stool.":
    "",
    # Exenatide / エキセナチド
    "Incretins, such as glucagon-like peptide-1 (GLP-1), enhance glucose-dependent insulin secretion and exhibit other antihyperglycemic actions following their release into the circulation from the gut. Bydureon is a GLP-1 receptor agonist that enhances glucose-dependent insulin secretion by the pancreatic beta-cell, suppresses inappropriately elevated glucagon secretion, and slows gastric emptying. The amino acid sequence of exenatide partially overlaps that of human GLP-1. Exenatide is a GLP-1 receptor agonist that has been shown to bind and activate the human GLP-1 receptor in vitro. This leads to an increase in both glucose-dependent synthesis of insulin and in vivo secretion of insulin from pancreatic beta cells, by mechanisms involving cyclic AMP and/or other intracellular signaling pathways. Exenatide promotes insulin release from pancreatic beta-cells in the presence of elevated glucose concentrations.":
    "",
    # Sugammadex
    "Modified gamma cyclodextrin that complexes rocuronium and vecuronium, lowering the amount free to bind nicotinic cholinergic receptors.":
    "",
    # Ribavirin / リバビリン
    "May act as an analog of the cellular metabolites guanosine and xanthosine.":
    "",
    # Dantrolene / ダントロレン
    "Blocks ryanodine receptors on the sarcoplasmic reticulum, reducing calcium release and muscle contraction.":
    "",
    # Huperzine A / フペルジンA
    "Huperzine A is a reversible acetylcholinesterase inhibitor and an NMDA receptor antagonist.":
    "",
    # Primidone / プリミドン
    "Is partly converted to phenobarbital, which prolongs the opening of GABA-A receptor chloride channels.":
    "",
    # Irbesartan / イルベサルタン
    "Angiotensin II is a potent vasoconstrictor formed from angiotensin I in a reaction catalyzed by angiotensin-converting enzyme (ACE, kininase II). Angiotensin II is the principal pressor agent of the renin-angiotensin system (RAS) and also stimulates aldosterone synthesis and secretion by adrenal cortex, cardiac contraction, renal resorption of sodium, activity of the sympathetic nervous system, and smooth muscle cell growth. Irbesartan blocks the vasoconstrictor and aldosterone-secreting effects of angiotensin II by selectively binding to the AT 1 angiotensin II receptor. There is also an AT 2 receptor in many tissues, but it is not involved in cardiovascular homeostasis. Irbesartan is a specific competitive antagonist of AT 1 receptors with a much greater affinity (more than 8500-fold) for the AT 1 receptor than for the AT 2 receptor and no agonist activity.":
    "",
    # Delta-8-THC
    "Cannabinoid CB1 Partial Agonist (Lower Potency)":
    "",
    # Delta-8-THC
    "A positional isomer of Δ9-THC with the ring double bond at the 8-carbon rather than the 9-carbon position. Acts as a CB1 partial agonist with lower binding affinity than Δ9-THC, producing qualitatively similar but generally milder psychoactive effects (euphoria, relaxation, altered perception). Also a weak CB2 partial agonist.":
    "",
    # Methoxetamine / メトキセタミン、3-MeO-PCP、3-HO-PCP、Diphenidine / ジフェニジン ほか2件
    "NMDA Receptor Antagonist (Dissociative)":
    "",
    # Methoxetamine / メトキセタミン、3-MeO-PCP、3-HO-PCP、Diphenidine / ジフェニジン ほか2件
    "Blocks N-methyl-D-aspartate (NMDA) glutamate receptors, typically by binding within the ion channel pore as a non-competitive antagonist. NMDA receptor blockade reduces excitatory glutamatergic neurotransmission, producing dissociative anesthesia, analgesia, and altered states of consciousness characterized by feelings of detachment from body and environment.":
    "",
    # Noopept / オムベラセタム
    "Neuropeptide-Derived Cognitive Enhancer":
    "",
    # Noopept / オムベラセタム
    "A dipeptide nootropic structurally related to the racetams but with distinct pharmacology. Acts largely as a prodrug to the endogenous dipeptide cycloprolylglycine, a positive allosteric modulator of AMPA receptors; this potentiation of fast glutamatergic transmission is associated with enhanced long-term potentiation (LTP) and synaptic plasticity. NMDA-receptor involvement is reported but weaker. Downstream, chronic exposure increases expression of brain-derived neurotrophic factor (BDNF) and nerve growth factor (NGF) mRNA in the hippocampus. Active at much lower doses than piracetam.":
    "",
    # Tilidine / 2α-(ジメチルアミノ)-1-フェニル-3-シクロヘキセン-1β-カルボン酸エチル
    "Tilidine itself is only a weak μ-opioid receptor agonist. Its pharmacological activity following administration is mediated by its primary active metabolite nortilidine, which is further metabolized to the equally active bisnortilidine. Tilidine is therefore a prodrug. The N-demethylation of tilidine to nortilidine and bisnortilidine occurs in the liver and is catalyzed by the cytochrome P450 enzyme family, primarily CYP3A4, CYP2D6, and CYP2C19.":
    "",
    # Acetyl-L-Carnitine / アセチルカルニチン
    "Acetyl Ester of L-Carnitine; Acetyl-Group Carrier":
    "",
    # Acetyl-L-Carnitine / アセチルカルニチン
    "Acetyl-L-carnitine is the acetyl ester of L-carnitine and the body's most abundant carnitine ester. Mitochondrial carnitine acetyltransferase makes and breaks it, storing acetyl groups that can return to CoA; carnitine itself carries long-chain fatty acids into mitochondria. In the one study to estimate it, little of an oral dose was absorbed: most ended up as carnitine or, after gut bacteria broke it down, as TMAO. In Alzheimer's disease, oral and intravenous dosing raised it in cerebrospinal fluid in step with plasma. Its acetyl group fed acetylcholine synthesis in rat brain preparations and it raised acetylcholine release in rats; its label's neurotrophic effects come from animal work.":
    "",
    # Doxazosin / ドキサゾシン、Terazosin / テラゾシン
    "Blocks alpha-1 adrenergic receptors, relaxing vascular and bladder-neck smooth muscle.":
    "",
    # Chlorzoxazone / クロルゾキサゾン
    "Depresses central nervous system activity, inhibiting the multisynaptic reflexes in the spinal cord that cause muscle spasms.":
    "",
    # Agmatine / アグマチン
    "Agmatine functions as an NMDA receptor antagonist, an alpha-2 adrenergic receptor antagonist, and an imidazoline receptor agonist.":
    "",
    # Tenofovir
    "Phosphorylated to tenofovir diphosphate, which inhibits HIV-1 and HBV reverse transcriptase and terminates the DNA chain.":
    "",
    # Zolmitriptan / ゾルミトリプタン
    "Activates 5-HT1B, 5-HT1D, and 5-HT1F receptors, narrowing cranial blood vessels and reducing pain signaling.":
    "",
    # IGF-1 LR3
    "Modified recombinant IGF-1 (83-aa analog): IGF-1R agonist.":
    "",
    # IGF-1 LR3
    "Human IGF-1 with an Arg3→Glu substitution and a 13-residue N-terminal extension that sharply reduce IGF-binding-protein affinity, increasing potency and duration. Agonism of IGF-1R drives anabolic hyperplasia/hypertrophy; hypoglycemia is a key risk.":
    "",
    # Olopatadine / オロパタジン
    "Blocks histamine H1 receptors.":
    "",
    # Olopatadine / オロパタジン
    "Olopatadine is a mast cell stabilizer and a histamine H 1 antagonist. Decreased chemotaxis and inhibition of eosinophil activation has also been demonstrated.":
    "",
    # Quinidine / キニジン
    "Depresses the rapid inward sodium current in cardiac muscle and Purkinje fibers, slowing conduction and reducing automaticity.":
    "",
    # RAD-140
    "Potent oral androgen receptor full agonist with tissue selectivity.":
    "",
    # RAD-140
    "Nonsteroidal SARM; high AR binding affinity, tissue-selective for muscle and bone over prostate; does not bind ERα/ERβ/PR/GR significantly; no aromatization. Long half-life leads to accumulation on daily dosing.":
    "",
    # Irinotecan / イリノテカン
    "Irinotecan and its metabolite SN-38 bind the topoisomerase I-DNA complex, blocking religation of single-strand breaks.":
    "",
    # Zoledronic acid
    "Bisphosphonate binding mineralized bone and inhibiting the osteoclast enzyme farnesyl pyrophosphate synthase.":
    "",
    # Desipramine
    "Blocks the noradrenaline transporter, and to a lesser degree the serotonin transporter.":
    "",
    # Desipramine
    "Available evidence suggests that many depressions have a biochemical basis in the form of a relative deficiency of neurotransmitters such as norepinephrine and serotonin. Norepinephrine deficiency may be associated with relatively low urinary 3-methoxy-4-hydroxyphenyl glycol (MHPG) levels, while serotonin deficiencies may be associated with low spinal fluid levels of 5-hydroxyindoleacetic acid. While the precise mechanism of action of the tricyclic antidepressants is unknown, a leading theory suggests that they restore normal levels of neurotransmitters by blocking the re-uptake of these substances from the synapse in the central nervous system. Evidence indicates that the secondary amine tricyclic antidepressants, including desipramine, may have greater activity in blocking the re-uptake of norepinephrine. Tertiary amine tricyclic antidepressants, such as amitriptyline, may have greater effect on serotonin re-uptake.":
    "",
    # YK-11
    "Steroidal SARM with dual mechanism: partial AR agonism plus functional myostatin inhibition via follistatin upregulation.":
    "",
    # YK-11
    "5α-DHT C17-methyl ester derivative; partial AR agonist (does not induce full N/C-terminal AR interaction unlike DHT) plus functional myostatin inhibitor via follistatin (FST) upregulation, the only characterized SARM with this dual mechanism. FST induction more potent than DHT in C2C12 myoblasts. CAS discrepancy: 1370003-76-1 confirmed by PubChem CID 119058028; 431579-34-9 is an unverified alternate.":
    "",
    # Estrogens, Conjugated / 結合型エストロゲン
    "Estrogens bind nuclear estrogen receptors in estrogen-responsive tissues.":
    "",
    # Alfuzosin
    "Blocks post-synaptic alpha-1 adrenergic receptors in the prostate and bladder neck, relaxing smooth muscle.":
    "",
    # Amiloride / アミロライド、Triamterene / トリアムテレン
    "Blocks epithelial sodium channels in the kidney's collecting duct, reducing sodium reabsorption and potassium loss.":
    "",
    # Cathine / カチン
    "Cathine is (1S,2S)-2-amino-1-phenylpropan-1-ol: cathinone with the ketone reduced to an alcohol. That reduction costs most of the potency. Releasing activity is retained but roughly 7–10× weaker, and skewed toward noradrenaline over dopamine, giving a peripheral sympathomimetic and anorectic profile rather than a euphoriant one. Its much longer half-life is why khat's tail outlasts its peak.":
    "",
    # 6-APB、5-APB
    "Benzofuran Empathogen (Monoamine Releasing Agent)":
    "",
    # 6-APB
    "A benzofuran analogue of MDA that acts as a serotonin-predominant monoamine releasing agent, releasing serotonin, dopamine, and norepinephrine. Also a potent agonist at 5-HT2B receptors, raising cardiovascular (valvulopathy) safety concerns with repeated use. Produces empathogenic effects similar to MDMA with a longer duration of action.":
    "",
    # RU58841
    "Topical nonsteroidal competitive AR antagonist; designed for scalp application with minimal systemic exposure.":
    "",
    # RU58841
    "Competitive androgen receptor antagonist targeting scalp follicle ARs to block DHT-mediated miniaturization in androgenetic alopecia. Designed for minimal systemic absorption and rapid systemic clearance when absorbed, to reduce systemic antiandrogen effects. Development abandoned; no completed randomized controlled trials.":
    "",
    # SS-31
    "Mitochondria-targeting tetrapeptide; binds cardiolipin to stabilize cristae.":
    "",
    # SS-31
    "Cell-permeable tetrapeptide that concentrates on the inner mitochondrial membrane and binds cardiolipin, stabilizing cristae architecture, improving electron-transport efficiency, increasing ATP synthesis and reducing reactive oxygen species.":
    "",
    # Zafirlukast / ザフィルルカスト
    "Blocks leukotriene CysLT1 receptors, reducing airway inflammation and smooth muscle contraction.":
    "",
    # Everolimus / エベロリムス
    "Binds FKBP-12 to form a complex that inhibits mTOR, blocking p70S6K phosphorylation and cell proliferation.":
    "",
    # Liothyronine / トリヨードサイロニン
    "Activates nuclear thyroid hormone receptors, changing the gene transcription that sets metabolic rate.":
    "",
    # Alpha-GPC
    "Cholinergic Precursor":
    "",
    # Alpha-GPC
    "A choline-containing phospholipid and acetylcholine precursor. Crosses the blood-brain barrier and supplies free choline for central acetylcholine synthesis, and glycerophosphate for membrane phospholipid synthesis. Supports cholinergic neurotransmission, which is involved in memory formation, attention, and learning.":
    "",
    # Cromolyn / クロモグリク酸
    "Stabilizes mast cells by blocking calcium influx, reducing release of histamine and other inflammatory mediators.":
    "",
    # Asenapine
    "Blocks dopamine D2 and serotonin 5-HT2A receptors, with additional activity at other dopamine, serotonin, histamine, and alpha-adrenergic receptors.":
    "",
    # Alendronate / アレンドロン酸、Ibandronate / イバンドロン酸、Risedronate
    "Binds bone hydroxyapatite and inhibits osteoclast activity, reducing bone breakdown.":
    "",
    # Gaboxadol / ガボクサドール
    "Gaboxadol acts on the GABA system, but in a different way from benzodiazepines and other GABAergic depressants. Lundbeck has stated that gaboxadol also increases deep (stage 4) sleep.":
    "",
    # CagriSema
    "Co-formulation: long-acting amylin analog (cagrilintide) + GLP-1 receptor agonist (semaglutide).":
    "",
    # CagriSema
    "Fixed-ratio combination of the amylin/calcitonin-receptor agonist cagrilintide and the GLP-1R agonist semaglutide, combining complementary satiety pathways for enhanced weight loss. Under Phase 3 evaluation (REDEFINE program).":
    "",
    # AOD-9604
    "Modified C-terminal HGH fragment: lipolytic, no growth effect.":
    "",
    # Pancrelipase/Pancrelipase/Pancrelipase
    "Pancreatic lipases, proteases and amylases hydrolyzing fats, protein and starch in the duodenum and proximal small intestine.":
    "",
    # Fenoprofen / フェノプロフェン、Sulindac / スリンダク
    "Reversibly inhibits COX-1 and COX-2 enzymes, reducing prostaglandin production and associated pain and inflammation.":
    "",
    # Benazepril
    "Inhibits the angiotensin-converting enzyme, reducing formation of the vasoconstrictor angiotensin II.":
    "",
    # Benazepril
    "Benazepril and benazeprilat inhibit angiotensin-converting enzyme (ACE) in human subjects and animals. Benazeprilat has much greater ACE inhibitory activity than does benazepril. ACE is a peptidyl dipeptidase that catalyzes the conversion of angiotensin I to the vasoconstrictor substance, angiotensin II. Angiotensin II also stimulates aldosterone secretion by the adrenal cortex. Inhibition of ACE results in decreased plasma angiotensin II, which leads to decreased vasopressor activity and to decreased aldosterone secretion. The latter decrease may result in a small increase of serum potassium. Removal of angiotensin II negative feedback on renin secretion leads to increased plasma renin activity. In animal studies, benazepril had no inhibitory effect on the vasopressor response to angiotensin II and did not interfere with the hemodynamic effects of the autonomic neurotransmitters acetylcholine, epinephrine, and norepinephrine.":
    "",
    # HGH Fragment 176-191
    "C-terminal HGH fragment: lipolytic, no growth/IGF effect.":
    "",
    # HGH Fragment 176-191
    "hGH(176-191), a 15-residue C-terminal fragment of growth hormone (parent of AOD-9604 minus the added Tyr). Promotes lipolysis via a fat-cell β3 pathway without growth or IGF-1 effects.":
    "",
    # Tiotropium-Olodaterol
    "Tiotropium blocks muscarinic receptors and olodaterol activates beta-2 adrenergic receptors in the airways, relaxing airway smooth muscle.":
    "",
    # Flmodafinil
    "Bisfluoromodafinil is a dopamine reuptake inhibitor. Its affinity for the dopamine transporter is lower than that of modafinil.":
    "",
    # Baloxavir / バロキサビルマルボキシル
    "Inhibits the influenza polymerase acidic endonuclease, blocking viral gene transcription and replication.":
    "",
    # Salmeterol / サルメテロール、Indacaterol / インダカテロール、Olodaterol / オロダテロール
    "Activates beta-2 adrenergic receptors in the airways, relaxing airway smooth muscle.":
    "",
    # Insulin aspart
    "The primary activity of Fiasp is the regulation of glucose metabolism. Insulins, including insulin aspart, the active ingredient in Fiasp, exert their specific action through binding to insulin receptors. Receptor-bound insulin lowers blood glucose by facilitating cellular uptake of glucose into skeletal muscle and adipose tissue and by inhibiting the output of glucose from the liver. Insulin inhibits lipolysis in the adipocyte, inhibits proteolysis, and enhances protein synthesis.":
    "",
    # Budesonide-Formoterol
    "Budesonide activates glucocorticoid receptors, reducing airway inflammation, and formoterol activates beta-2 adrenergic receptors, relaxing airway smooth muscle.":
    "",
    # Triptorelin
    "GnRH receptor superagonist (decapeptide, D-Trp6).":
    "",
    # Triptorelin
    "GnRH agonist decapeptide with a D-Trp6 substitution. Produces an initial LH/FSH flare followed by receptor downregulation and gonadotropin suppression with continuous (depot) dosing.":
    "",
    # Epoprostenol / プロスタサイクリン
    "Directly dilates pulmonary and systemic arterial vascular beds and inhibits platelet aggregation.":
    "",
    # Dalbavancin
    "Dalbavancin is an antibacterial drug.":
    "",
    # Xanomeline / キサノメリン
    "Muscarinic acetylcholine receptor agonist functionally selective for the M1 and M4 subtypes. It is the CNS-active component of Cobenfy, paired with trospium, a peripheral antimuscarinic that blunts cholinergic side effects without entering the brain. The first antipsychotic that works without blocking dopamine D2 receptors.":
    "",
    # Xanomeline / キサノメリン
    "Xanomeline binds M1–M5 with comparable affinity (Kᵢ ≈ 10, 12, 17, 7, 22 nM at M1–M5) but drives agonist signaling preferentially at M1 and M4, which is the basis of its antipsychotic effect. It is marketed only as the fixed-dose combination Cobenfy (xanomeline + trospium chloride), approved for schizophrenia in adults; trospium is a quaternary antimuscarinic confined to the periphery, added to curb the nausea and other cholinergic effects xanomeline causes alone. Oral, twice daily: xanomeline Tₘₐₓ ≈ 2 h, t½ ≈ 5 h, cleared mainly by CYP2D6.":
    "",
    # Pindolol / ピンドロール
    "Blocks beta-1 and beta-2 adrenergic receptors, reducing heart rate and contraction force.":
    "",
    # Asparaginase / アスパラギナーゼ
    "Catalyzes deamidation of asparagine to aspartic acid and ammonia, lowering circulating asparagine.":
    "",
    # Phentolamine / フェントラミン
    "Produces a short-duration alpha-adrenergic block, relaxing vascular smooth muscle.":
    "",
    # Flualprazolam / フルアルプラゾラム
    "Flualprazolam can be described as the 2'-fluoro derivative of alprazolam, or as a fluoro-substituted (rather than chloro-substituted) analogue of triazolam, with similar sedative and anxiolytic properties.":
    "",
    # Picamilon / ピカミロン
    "Picamilon is able to cross the blood-brain barrier (BBB), an effect attributed primarily to niacin's vasodilatory properties. Once inside the brain, the molecule is hydrolyzed into GABA and niacin.\n\nOnce in the brain, GABA activates GABA receptors (including GABAA and GABAB), potentially producing relaxing and anxiolytic effects, while niacin increases cerebral blood flow through vasodilation. This additional cerebral blood flow is generally considered to account for picamilon's neuroprotective and nootropic benefits. Fresh blood entering the brain delivers new oxygen and enhances the delivery and uptake of glucose and other nutrients, which may improve alertness and overall brain energy.\n\nResearch indicates that the combination of niacin and GABA affects the regulation of neurotransmitters in the brain. One study on Parkinson's disease found that picamilon can normalize levels of serotonin and dopamine in the brain, as well as dopamine uptake.":
    "",
    # Ganciclovir / ガンシクロビル
    "Valganciclovir is an antiviral drug with activity against CMV.":
    "",
    # Ariadne / 4-メチル-2,5-ジメトキシ-α-エチルフェネチルアミン
    "The psychedelic effects of 4C-D are believed to arise from its activity as a partial agonist at 5-HT receptors. How they produce the psychedelic experience is not yet known.\n\nIn a forum discussion, users have proposed that 4C-D may function as a monoamine oxidase inhibitor (MAOI), based on its structural resemblance to 5-MeO-7-Me-AET or 7-Me-AET, the latter of which has been demonstrated to be a potent MAOI and serotonin releasing agent. No evidence supports this property for 4C-D.":
    "",
    # Galcanezumab、Fremanezumab
    "Binds and neutralizes the CGRP ligand, blocking it from activating its receptor.":
    "",
    # Fluticasone-Salmeterol
    "Fluticasone activates glucocorticoid receptors, reducing airway inflammation, and salmeterol activates beta-2 adrenergic receptors, relaxing airway smooth muscle.":
    "",
    # Acalabrutinib / アカラブルチニブ
    "Covalent inhibitor of Bruton's tyrosine kinase, blocking B-cell antigen receptor and cytokine receptor signaling.":
    "",
    # Choline bitartrate / 重酒石酸コリン
    "Choline and its metabolites serve three primary physiological functions:\n\nPhospholipid synthesis. Choline is necessary for the production of various phospholipids, which form cell membranes and signaling lipid rafts. Neural lipid rafts are receiving increasing attention in the field of psychiatry. Cholinergic neurotransmission, as a precursor to acetylcholine synthesis. Choline supplementation may allow acetylcholine to accumulate to higher levels than would otherwise occur. Since acetylcholine is involved in memory function, this may explain the nootropic effects. Production of trimethylamine (betaine). Trimethylamine is necessary for osmoregulation and is also involved in the synthesis of SAM-e.":
    "",
    # Ivacaftor / イヴァカフトール
    "Potentiator of the CFTR chloride channel, raising its open probability at the epithelial cell surface.":
    "",
    # Alirocumab / アリロクマブ
    "Binds PCSK9, blocking it from breaking down LDL receptors and lowering LDL cholesterol levels.":
    "",
    # Desirudin
    "Direct inhibitor of free and clot-bound thrombin, one molecule binding one thrombin molecule.":
    "",
    # Famciclovir / ファムシクロビル
    "Converts to penciclovir, which inhibits viral DNA polymerase, blocking viral DNA replication.":
    "",
    # Rotigotine / ロチゴチン
    "Non-ergoline dopamine agonist stimulating dopamine receptors within the caudate-putamen.":
    "",
    # 5-APB
    "A benzofuran analogue that releases serotonin, dopamine, and norepinephrine via transporter reversal, and acts as an agonist at 5-HT2B receptors. Produces empathogenic and mildly psychedelic effects with a profile between MDMA and MDA.":
    "",
    # S4
    "Oral androgen receptor partial agonist (Ki ~4 nM); tissue-selective; notable ocular AR binding.":
    "",
    # S4
    "Nonsteroidal SARM; AR partial agonist, weaker androgenic activity at prostate vs full agonists. Also binds ocular ARs, causing reversible yellow-tint vision and night-vision impairment at higher doses. Short half-life requires split dosing.":
    "",
    # Levalbuterol / レボサルブタモール
    "Rapidly activates beta-2 adrenergic receptors in the airways, relaxing airway smooth muscle.":
    "",
    # Dermorphin / デルモルフィン
    "Highly selective μ-opioid receptor agonist (heptapeptide, D-Ala2).":
    "",
    # Dermorphin / デルモルフィン
    "Naturally occurring heptapeptide containing a D-Ala residue. Highly selective and potent μ-opioid receptor agonist (~30–40× morphine), with poor CNS penetration when given peripherally.":
    "",
    # Eutylone
    "MDNEB acts simultaneously as a reuptake inhibitor and releasing agent for the neurotransmitters serotonin, norepinephrine, and dopamine. MDNEB modulates these neurotransmitters, which are responsible for pleasure, reward, motivation, and focus. By inhibiting the reuptake and reabsorption of these neurotransmitters following completion of neural impulse transmission, it allows them to accumulate extracellularly and be re-utilized, producing stimulant and euphoric effects.\n\nCompared to MDMC, MDNEB has a substantially lower affinity for the norepinephrine transporter, while its affinity for the serotonin and dopamine transporters is similar. Despite this lower affinity, MDNEB remains a more potent reuptake inhibitor than MDMA, though with lower overall potency and a more balanced catecholaminergic profile. As a substance with both releasing and reuptake-inhibiting properties, it also possesses relatively robust releasing activity.":
    "",
    # Prolintane
    "Prolintane is believed to act primarily as a mild norepinephrine-dopamine reuptake inhibitor. Reducing the reuptake of norepinephrine and dopamine leads to elevated concentrations of both catecholamine neurotransmitters in the synaptic cleft (the gap between neurons). This reduction in reuptake activity enhances and prolongs dopaminergic and noradrenergic signaling at dopamine and norepinephrine receptors on receiving neurons. This acute increase in neurotransmitter concentrations in the brain is believed to be responsible for the pharmacological effects of prolintane at high doses.\n\nBecause it acts primarily as a catecholamine reuptake inhibitor, prolintane is pharmacologically closer to cocaine or methylphenidate than to amphetamine. By contrast, amphetamine acts primarily as an agonist that indirectly releases dopamine and norepinephrine by activating TAAR1 receptors.":
    "",
    # Fluocinolone Acetonide / フルオシノロンアセトニド
    "Corticosteroid that induces lipocortins, inhibiting phospholipase A2 and the release of arachidonic acid.":
    "",
    # Ifosfamide / イホスファミド
    "Prodrug activated by hepatic cytochrome P450 to isophosphoramide mustard, which crosslinks DNA at guanine N-7.":
    "",
    # Almotriptan / アルモトリプタン
    "Almotriptan binds with high affinity to 5-HT 1D, 5-HT 1B, and 5-HT 1F receptors. Almotriptan has weak affinity for 5-HT 1A and 5-HT 7 receptors, but has no significant affinity or pharmacological activity at 5-HT 2, 5-HT 3, 5-HT 4, 5-HT 6; alpha or beta adrenergic; adenosine (A 1, A 2 ); angiotensin (AT 1, AT 2 ); dopamine (D 1, D 2 ); endothelin (ET A, ET B ); or tachykinin (NK 1, NK 2, NK 3 ) binding sites.":
    "",
    # Bemethyl
    "Actoprotector/antihypoxant; activates genomic pathways increasing RNA synthesis and gluconeogenic enzyme induction.":
    "",
    # Bemethyl
    "Benzimidazole actoprotector; activates PEPCK and G6Pase (gluconeogenic enzymes) via RNA synthesis induction; increases mitochondrial ATP production; antioxidant (reduces lipid peroxidation); antihypoxant (improves cellular oxygen utilization efficiency). BBB-penetrant. Accumulates with repeated doses. Mechanism distinct from classical monoaminergic stimulants. Russian/CIS registered pharmaceutical (Metaprot); not FDA/EMA approved.":
    "",
    # S-23
    "High-affinity androgen receptor full agonist (Ki ~1.7 nM); tissue-selective SARM.":
    "",
    # Thozalinone / トザリノン
    "NE and DA releaser (amphetamine-like mechanism); milder stimulant profile than amphetamine with minimal serotonergic activity.":
    "",
    # Thozalinone / トザリノン
    "Oxazolinone CNS stimulant/antidepressant developed by Lederle Laboratories in the 1960s. Mechanism: norepinephrine and dopamine release (amphetamine-like), minimal serotonergic activity. Clinical antidepressant effect demonstrated in historical trials. Discontinued. DEA controlled substance status indicated by multiple secondary sources (exact schedule unconfirmed in primary DEA sources).":
    "",
    # Bivalirudin
    "Reversibly inhibits thrombin by binding both its catalytic site and its anion-binding exosite.":
    "",
    # Granisetron / グラニセトロン
    "Selective 5-HT3 receptor antagonist with little affinity for other serotonin, adrenergic, dopamine or histamine receptors.":
    "",
    # Pyrazolam / ピラゾラム
    "Benzodiazepines produce their effects by binding to the benzodiazepine receptor site and acting on γ-aminobutyric acid (GABA) receptors, thereby amplifying the efficiency and potency of the neurotransmitter GABA. Because this site is the most prolific inhibitory receptor complex in the brain, its modulation accounts for the sedative (or depressant) effects of pyrazolam on the nervous system.\n\nThe anticonvulsant properties of benzodiazepines may be attributable in part or in full to binding at voltage-dependent sodium channels rather than at benzodiazepine receptors.\n\nPyrazolam is most selective for the α2 and α3 receptor subtypes. It is excreted unchanged and therefore does not interact with hepatic enzymes in the way other benzodiazepines do.\n\nPyrazolam is structurally similar to alprazolam and bromazepam.":
    "",
    # Bretazenil / ブレタゼニル
    "Non-selective GABA-A BZD-site partial agonist (~35–58% intrinsic activity vs full agonist), with reduced tolerance and dependence potential compared to full agonists.":
    "",
    # Bretazenil / ブレタゼニル
    "Imidazo[1,2-a]-pyrrolo[2,3-d]-benzodiazepine; partial agonist at BZD binding site across α1–α6 subunit-containing GABA-A receptors (~35–58% maximal efficacy). Can precipitate withdrawal in BZD-tolerant users by occupying the site without full agonism. Never marketed. Potency: 0.5 mg ≈ 10 mg diazepam (psychomotor impairment studies). t½ ~2–4.5 h across multiple human PK studies.":
    "",
    # Busulfan / ブスルファン
    "Bifunctional alkylating agent that hydrolyzes to reactive carbonium ions which alkylate DNA.":
    "",
    # Panitumumab / パニツムマブ
    "The EGFR is a transmembrane glycoprotein that is a member of a subfamily of type I receptor tyrosine kinases, including EGFR, HER2, HER3, and HER4. EGFR is constitutively expressed in normal epithelial tissues, including the skin and hair follicle. EGFR is overexpressed in certain human cancers, including colon and rectum cancers. Interaction of EGFR with its normal ligands (e.g., EGF, transforming growth factor-alpha) leads to phosphorylation and activation of a series of intracellular proteins, which in turn regulate transcription of genes involved with cellular growth and survival, motility, and proliferation. KRAS (Kirsten rat sarcoma 2 viral oncogene homologue) and NRAS (Neuroblastoma RAS viral oncogene homologue) are highly related members of the RAS oncogene family.":
    "",
    # AC-262536
    "Nonsteroidal AR partial agonist (Ki ~5 nM, ~64% of the maximal DHT response); anabolic:androgenic ratio ~2.45:1 in rat.":
    "",
    # AC-262536
    "Bicyclic azabicyclooctane scaffold SARM; potent AR partial agonist in cell-based assays, selective over other nuclear receptors. Never tested in humans: all data from rat studies. No published PK in any species.":
    "",
    # Eptifibatide
    "Reversibly blocks platelet GP IIb/IIIa, keeping fibrinogen and von Willebrand factor from binding.":
    "",
    # 4'-DMA-7,8-DHF
    "4'-DMA-7,8-DHF is a synthetic derivative of 7,8-dihydroxyflavone (7,8-DHF), the small-molecule TrkB agonist. A 4'-dimethylamino substituent gives it higher TrkB agonistic activity than the parent and a more robust, longer-lasting TrkB activation in animals, along with greater antiapoptotic activity; chronic oral dosing promotes hippocampal neurogenesis and produces marked antidepressant effects in mice. In the Huntington's-disease mouse model, chronic low-dose 4'-DMA-7,8-DHF improved motor deficits, reduced brain atrophy, preserved striatal DARPP32, and extended survival. All evidence is preclinical (rodent); no human pharmacokinetic, dose, or safety data exist.":
    "",
    # Niraparib / ニラパリブ
    "Inhibitor of the poly(ADP-ribose) polymerase enzymes PARP-1 and PARP-2, raising formation of PARP-DNA complexes.":
    "",
    # Decitabine / デシタビン
    "Incorporates into DNA after phosphorylation and inhibits DNA methyltransferase, causing DNA hypomethylation.":
    "",
    # Topotecan / トポテカン
    "Binds the topoisomerase I-DNA complex and blocks religation of single-strand DNA breaks.":
    "",
    # 25C-NBOMe
    "5-HT2A Receptor Agonist (High Potency)":
    "",
    # 25C-NBOMe
    "An N-benzylmethoxy (NBOMe) phenethylamine reported as a partial agonist at 5-HT2A receptors, with very high potency: it is active at microgram doses. Overdose risk is high, and acute toxicity and fatalities are reported.":
    "",
    # 4-Chloroamphetamine
    "4-Chloroamphetamine acts as a releasing agent for the monoamine neurotransmitter serotonin. At higher doses it depletes serotonin in the brain.\n\nAdditionally, a reduction in tryptophan hydroxylase activity has been observed.":
    "",
    # Naphyrone
    "Serotonin–Norepinephrine–Dopamine Reuptake Inhibitor (Pyrovalerone Cathinone)":
    "",
    # Naphyrone
    "A pyrrolidine cathinone derived from pyrovalerone that blocks all three monoamine transporters: a triple reuptake inhibitor, with high affinity at the serotonin transporter as well as the norepinephrine and dopamine transporters. The serotonergic component separates it from the dopamine-norepinephrine-selective pyrovalerone cathinones such as α-PVP and MDPV.":
    "",
    # Mitotane / ミトタン
    "Adrenal cytotoxic agent that modifies peripheral steroid metabolism and directly suppresses the adrenal cortex.":
    "",
    # Darifenacin / ダリフェナシン
    "Competitive muscarinic antagonist with 9- to 59-fold greater affinity for M3 than for other muscarinic subtypes.":
    "",
    # Rasburicase / ラスブリカーゼ
    "Catalyzes enzymatic oxidation of uric acid to the more soluble metabolite allantoin.":
    "",
    # Verteporfin / ベルテポルフィン
    "Light-activated porphyrin generating singlet oxygen and oxygen radicals that damage neovascular endothelium and occlude vessels.":
    "",
    # Tolbutamide / トルブタミド
    "Stimulates the release of insulin from pancreatic beta cells.":
    "",
    # Trimethobenzamide
    "Thought to act at the chemoreceptor trigger zone in the medulla oblongata.":
    "",
    # Diclazepam / ジクラゼパム
    "Benzodiazepines produce their effects by binding to the benzodiazepine receptor site and acting on GABA receptors, amplifying the efficiency and effects of the neurotransmitter gamma-aminobutyric acid (GABA). Because this site is the most prolific inhibitory receptor system in the brain, its modulation produces diclazepam's sedative (or anxiolytic) effects on the nervous system.\n\nDiclazepam has an elimination half-life of about 42 hours and is metabolized in the body by N-demethylation to delorazepam, which can be detected in urine for up to 6 days after administration. Other metabolites detected in urine include lorazepam and lormetazepam, detectable for up to 19 and 11 days respectively, which indicates that hydroxylation by cytochrome P450 enzymes occurs alongside N-demethylation.\n\nThe anticonvulsant properties of benzodiazepines may be partly or wholly due to binding at voltage-dependent sodium channels rather than at benzodiazepine receptors.":
    "",
    # Flubromazepam / フルブロマゼパム
    "Flubromazepam has been shown to be both risky and of value to humans, as it can be used as a pain reliever: its muscle-relaxant effect can ease pain. Although its exact pharmacological activity has not been confirmed, existing research appears to show some potential for anxiety suppression, sedation, and muscle relaxation.\n\nBenzodiazepines produce their effects by binding to the benzodiazepine receptor site and acting on the receptor to amplify the efficiency and effects of the neurotransmitter gamma-aminobutyric acid (GABA). Because this site is the most abundant inhibitory receptor system in the brain, its modulation produces flubromazepam's sedative effects on the nervous system.\n\nThe anticonvulsant properties of benzodiazepines may be partly or wholly due to binding at voltage-dependent sodium channels rather than at benzodiazepine receptors.":
    "",
    # 5-MeO-AMT
    "The psychedelic effects of 5-MeO-αMT are believed to arise from its activity as a partial agonist at 5-HT receptors. The precise role of these interactions and how they produce the psychedelic experience remain poorly understood.\n\n5-MeO-αMT also inhibits the reuptake of monoamines (dopamine, serotonin, and norepinephrine) and stimulates their release.":
    "",
    # Rifabutin / リファブチン
    "Inhibits DNA-dependent RNA polymerase in susceptible bacterial strains.":
    "",
    # Meprylcaine / メプリルカイン
    "Sodium channel blocker (local anesthetic) + relatively potent monoamine transporter inhibition (DA/NE/5-HT reuptake). Its stimulant properties distinguish it from purely local-anesthetic benzoates.":
    "",
    # Meprylcaine / メプリルカイン
    "Aminoester (benzoate) local anesthetic; dimethocaine-related (4-aminobenzoate scaffold). Historical dental anesthetic. Unlike purely local-anesthetic benzoates, meprylcaine also inhibits DA, NE, and 5-HT reuptake transporters, generating stimulant properties. Aminoester structure → rapid hydrolysis; short-acting. No recreational dose ranges established.":
    "",
    # 1D-LSD
    "LSD prodrug: its strained cyclobutane ring hydrolyzes to release LSD → 5-HT2A partial agonist.":
    "",
    # 1D-LSD
    "N1-acyl LSD prodrug bearing a 1,2-dimethylcyclobutane-1-carbonyl group. The strained cyclobutane ring reportedly accelerates ester hydrolysis relative to most acyl-LSD prodrugs, producing faster onset. Pharmacological activity is attributed entirely to released LSD. Prodrug conversion half-life has not been formally measured. All LSD-class risks apply: serotonin syndrome with MAOIs/SSRIs/lithium/tramadol, HPPD, full 5-HT2A cross-tolerance.":
    "",
    # Fluvastatin / フルバスタチン
    "Fluvastatin sodium is a competitive inhibitor of HMG-CoA reductase, the rate limiting enzyme that converts 3-hydroxy-3-methylglutaryl-coenzyme A (HMG-CoA) to mevalonate, a precursor of sterols, including cholesterol. The inhibition of cholesterol biosynthesis reduces the cholesterol in hepatic cells, which stimulates the synthesis of LDL receptors and thereby increases the uptake of LDL particles. The end result of these biochemical processes is a reduction of the plasma cholesterol concentration.":
    "",
    # Paricalcitol / パリカルシトール
    "Vitamin D analog binding the vitamin D receptor, inhibiting parathyroid hormone synthesis and secretion.":
    "",
    # Pentylone
    "Virtually no data exist on the pharmacokinetics and pharmacodynamics of MDNMP and other substituted cathinones in humans. Similarly to amphetamines, synthetic cathinones produce their stimulant and sympathomimetic effects by increasing the concentration of catecholamines — such as dopamine, serotonin, and norepinephrine — in the synaptic cleft. These molecules inhibit monoamine reuptake transporters, thereby slowing the clearance of these neurotransmitters from the synapse. They may additionally promote the release of biogenic amines from intracellular stores.\n\nCompared to amphetamines, synthetic cathinones generally cross the blood-brain barrier less readily, as the β-keto group increases the polarity of the molecule. Unlike other synthetic cathinones, pyrrolidine derivatives cross the blood-brain barrier more easily because the pyrrolidine ring confers lower polarity on these molecules. Research on the metabolism of synthetic cathinones indicates that they undergo N-demethylation, reduction of the keto group to a hydroxyl group, and oxidation of the alkyl substituents on the ring.":
    "",
    # Bexarotene / ベキサロテン
    "Selectively binds and activates the retinoid X receptors RXR-alpha, RXR-beta and RXR-gamma, which act as transcription factors.":
    "",
    # Arformoterol / アルフォルモテロール
    "The (R,R)-enantiomer of formoterol, a selective long-acting beta-2 adrenergic receptor agonist.":
    "",
    # Fluoprazolam
    "Designer imidazobenzodiazepine; fluorinated analog of loprazolam (NOT flualprazolam, a distinct compound). Described as very high potency in NPS literature; no published Ki/EC50. No validated human dosing data. Loprazolam's half-life cannot be reliably extrapolated to this compound.":
    "",
    # DMNPC
    "Piperidine-based stimulant synthesized from arecoline. The 3S,4S enantiomer is most active; the 3R,4S enantiomer has the highest SERT selectivity. Acts by monoamine reuptake inhibition with no releasing-agent activity and no opioid receptor activity. No human pharmacological data. Significant serotonin syndrome risk in combination with MAOIs or other serotonergic agents.":
    "",
    # Tropacocaine
    "Sodium channel blocker (local anesthesia) + weaker DAT inhibitor than cocaine; tropane alkaloid naturally occurring in some Erythroxylum species.":
    "",
    # Tropacocaine
    "Descarbomethoxycocaine; pseudotropine benzoate. Na-channel block provides local anesthetic activity. DAT inhibition weaker than cocaine. Naturally occurs in some Erythroxylum species; documented as a street-cocaine cutting agent and contaminant. Ester structure → rapid hydrolysis by plasma esterases; short-acting. No formal human PK study. Cocaine analogue control applies in most jurisdictions.":
    "",
    # Defibrotide Sodium / デフィブロチドナトリウム
    "Enhances plasmin's hydrolysis of fibrin clots and raises endothelial t-PA and thrombomodulin expression.":
    "",
    # Travoprost / トラボプロスト
    "Selective FP prostanoid receptor agonist believed to raise uveoscleral outflow.":
    "",
    # Deferiprone / デフェリプロン
    "Chelating agent binding ferric iron in neutral 3:1 complexes stable across a wide pH range.":
    "",
    # Escaline / エスカリン
    "Escaline is known to possess agonist activity at the serotonin 5-HT2A receptor approximately 5–8 times more potent than that of mescaline. The effects of this compound are believed to derive from its activity as a partial agonist at 5-HT2 receptors. However, the precise mechanism by which these interactions produce the psychedelic experience remains poorly understood.":
    "",
    # 1BP-LSD
    "Presumed LSD prodrug via boronate ester hydrolysis → 5-HT2A partial agonist; boron toxicology completely unstudied.":
    "",
    # 1BP-LSD
    "First boron-containing LSD prodrug (distinct from 1B-LSD which is 1-butanoyl-LSD). Boronate ester hydrolysis rate unknown; potency vs LSD empirically uncharacterized (mass-ratio claims of ≈100 µg LSD-equivalents are unvalidated). Emerged Dec 2025 as successor to banned 1S-LSD. Boron-specific toxicological profile is entirely unstudied.":
    "",
    # NBOC-DMT
    "N1-Boc thermolabile prodrug of DMT; inactive until pyrolysis (~150–200 °C) or acid conditions cleave the Boc group, releasing DMT (5-HT2A agonist, σ1 ligand).":
    "",
    # NBOC-DMT
    "'NB-' prefix denotes N1-tert-butoxycarbonyl (NOT N-benzyl). The intact molecule is not itself active; the Boc group must be cleaved (pyrolysis/smoking or acid) to release DMT. Oral administration is inactive with or without an MAOI, because any absorbed intact compound must still be cleaved to DMT. Claimed oral activity is unvalidated. Because the Boc-protected form is unscheduled, it is a common legal precursor form of DMT. No pharmacokinetic study or validated human dosing for the Boc compound.":
    "",
    # Flephedrone / フレフェドロン
    "Given its chemical structure, flephedrone most likely acts as a releasing agent and reuptake inhibitor of the monoamine neurotransmitters dopamine, serotonin, and norepinephrine. The pharmacological profile of flephedrone is likely similar to that of mephedrone.":
    "",
    # Emylcamate
    "Carbamate ester anxiolytic and muscle relaxant developed by Merck (1961). Former brand names: Striatran, Striatal. Fast-onset CNS depression; meprobamate-class mechanism (GABAergic/barbiturate-like). Discontinued/obsolete. Additive CNS and respiratory depression with alcohol, benzodiazepines, and opioids. Overdose risk. Meprobamate-class control in many countries.":
    "",
    # Combined Ring Contraceptive、Combined Patch Contraceptive、Combined Oral Contraceptive
    "Combines an estrogen and progestin to block ovulation, thicken cervical mucus, and thin the uterine lining.":
    "",
    # Deschloroetizolam / デスクロロエチゾラム
    "Thienodiazepines produce their effects by binding to the benzodiazepine receptor site and amplifying the efficiency and effects of the neurotransmitter gamma-aminobutyric acid (GABA) at its receptor. Because this site is the most prolific inhibitory receptor system in the brain, its modulation produces deschloroetizolam's sedative effects on the nervous system.":
    "",
    # 3-Me-PCP / 3-メチル-PCP
    "Piperidine-substituted arylcyclohexylamine; 3-methyl substitution on the phenyl ring (meta). Confirmed NMDA antagonist by class pharmacology. Structurally distinct from 3-MeO-PCP (methoxy vs methyl), so do not transfer doses. First reported to UK forensic services. PCP-family dissociatives carry high psychosis/mania risk, bladder toxicity with chronic use, and dangerous respiratory depression with CNS depressants/opioids.":
    "",
    # 3-Me-PCP / 3-メチル-PCP
    "3-Me-PCP acts as an NMDA receptor antagonist. NMDA (N-methyl-D-aspartate) receptors are a specific subtype of glutamate receptor that regulate the transmission of electrical signals between neurons in the brain and spinal cord; signals can only pass through when the receptor is in an open state.\n\nDissociatives suppress the normal function of NMDA receptors by binding to and blocking them. This disruption of neural network activity leads to a loss of normal cognitive and emotional processing, psychomotor dysfunction, anesthesia, and ultimately a state analogous to a \"K-hole.\"\n\nThe closely related compound 3-Me-PCPy is known to be a triple reuptake inhibitor, and 3-Me-PCP may share this pharmacological property.":
    "",
    # Miglustat / ミグルスタット
    "Competitive reversible inhibitor of glucosylceramide synthase, lowering glycosphingolipid synthesis.":
    "",
    # Idarubicin / イダルビシン
    "DNA-intercalating anthracycline that inhibits nucleic acid synthesis and interacts with topoisomerase II.":
    "",
    # Salsalate / サルサレート
    "Weakly inhibits COX enzymes and blocks NF-kB activation, reducing prostaglandin production and inflammation.":
    "",
    # Cilastatin / シラスタチン
    "Renal dehydropeptidase inhibitor that limits the renal metabolism of imipenem.":
    "",
    # Rolicyclidine
    "PCPy is an NMDA receptor antagonist. NMDA receptors allow electrical signals to pass between neurons in the brain and spinal cord; for a signal to pass, the receptor must remain open. Dissociatives act by blocking NMDA receptors and forcing them closed. This disconnection of neurons results in loss of sensation, difficulty moving, and ultimately a state nearly equivalent to the well-known K-hole.\n\nPCPy likely shares biochemical properties with PCP, including antagonism at NMDA receptors and PCP2 glutamate receptors, activity as a sigma-1 receptor agonist, and modulation of the serotonin transporter; the latter may account for some of its pupil-dilating effects.\n\nIn animals, PCPy induces ataxia at a potency roughly equivalent to that of PCP.":
    "",
    # 2C-EF
    "The psychedelic effects of 2C-EF are believed to stem from its activity as a partial agonist at 5-HT receptors. The precise role of these interactions, and how they give rise to the psychedelic experience, remains an active area of scientific investigation.":
    "",
    # IHCH-7113
    "IHCH-7113 is a 5-HT2A receptor agonist. In mouse studies it induces a head-twitch response comparable to that of DOI or LSD, and this response is blocked by the 5-HT2A receptor antagonist volinanserin.":
    "",
    # CL-218,872
    "α1(BZ1)-selective partial agonist at the GABA-A benzodiazepine binding site; triazolopyridazine scaffold (NOT a benzodiazepine structurally). Historical tool compound for dissecting α1-mediated sedation from α2-mediated anxiolysis.":
    "",
    # CL-218,872
    "Triazolopyridazine (not a benzodiazepine). Historically used as a research tool to pharmacologically dissect α1 (BZ1)-mediated sedation/amnesia from α2 (BZ2)-mediated anxiolysis, preceding zolpidem as a selective α1 tool. Zolpidem-like selectivity profile but lower maximal efficacy (partial agonism). No human studies.":
    "",
    # Miglitol / ミグリトール
    "Reversible inhibitor of membrane-bound intestinal alpha-glucosidase enzymes, slowing hydrolysis of oligosaccharides to glucose.":
    "",
    # Balsalazide
    "A prodrug of mesalamine acting locally on colonic mucosa, blocking production of arachidonic acid metabolites.":
    "",
    # Doripenem
    "Doripenem is an antibacterial drug.":
    "",
    # Retapamulin / レタパムリン
    "Altabax is an antibacterial agent.":
    "",
    # Polycarbophil
    "Absorbs water in the intestine as an insoluble fiber, softening and bulking the stool.":
    "",
    # Methylnaphthidate
    "Methylnaphthidate is believed to act primarily as a monoamine triple reuptake inhibitor: it binds to and partially blocks the transporter proteins normally responsible for clearing dopamine, norepinephrine, and serotonin from the synaptic cleft. The resulting rise, particularly in reward pathways, produces stimulant and euphoric effects.":
    "",
    # Nelarabine / ネララビン
    "Prodrug converted to ara-GTP, which incorporates into DNA and inhibits DNA synthesis.":
    "",
    # Pynazolam
    "GABA-A positive allosteric modulator (triazolobenzodiazepine); in-silico QSAR suggests high potency. First described 1970s (Sternbach); never marketed.":
    "",
    # Pynazolam
    "Triazolo-fused 1,4-benzodiazepine; enhances GABA-A chloride currents at the benzodiazepine site. In-silico QSAR indicates triazolobenzodiazepines are among the most potent BZD subclass. No published binding affinity data; no human pharmacokinetic data. First described by Sternbach in the 1970s; never developed or marketed.":
    "",
    # VIP / 血管作動性腸管ペプチド
    "VPAC1/VPAC2 GPCR agonist.":
    "",
    # VIP / 血管作動性腸管ペプチド
    "28-residue neuropeptide of the secretin/glucagon family. Agonism of the VPAC1 and VPAC2 G-protein-coupled receptors produces vasodilation, bronchodilation, immune modulation and neuroprotection.":
    "",
    # Belinostat / ベリノスタット
    "Histone deacetylase inhibitor, causing accumulation of acetylated histones at nanomolar concentrations.":
    "",
    # Vorapaxar / ボラパキサル
    "Reversible antagonist of the platelet protease-activated receptor-1, blocking thrombin-induced platelet aggregation.":
    "",
    # Indacaterol-Glycopyrrolate
    "Indacaterol activates beta-2 adrenergic receptors and glycopyrrolate blocks muscarinic receptors in the airways, relaxing airway smooth muscle.":
    "",
    # Eliglustat / エリグルスタット
    "Specific inhibitor of glucosylceramide synthase (IC50 = 10 ng/mL).":
    "",
    # Tetrofosmin / テトロホスミン
    "Lipophilic cationic complex that diffuses through the cell membrane and is retained by intact mitochondria.":
    "",
    # 3-Me-PCE
    "NMDA receptor antagonist (arylcyclohexylamine class); ethyl-substituted N-substituent vs piperidine ring of 3-Me-PCP.":
    "",
    # 3-Me-PCE
    "N-ethyl-substituted arylcyclohexylamine with 3-methyl phenyl ring substitution. NMDA antagonism confirmed by Wallach et al. 2015. Secondary pharmacology unstudied. First reported to EUDA March 2024. Structurally distinct from 3-MeO-PCE, so do not transfer doses. Same arylcyclohexylamine risk profile as 3-Me-PCP.":
    "",
    # Urofollitropin
    "Follicle-stimulating hormone preparation that drives ovarian follicular growth and maturation.":
    "",
    # MPT
    "Presumed 5-HT2A partial agonist (no published binding affinity data); may be inactive orally based on Shulgin self-trials.":
    "",
    # MPT
    "Substituted tryptamine; N-methyl, N-propyl disubstitution. Crystal structure solved (Chadeayne et al. 2019). Shulgin (TiHKAL #34) reported no effect at oral doses tested; threshold and dose ranges undocumented. Human psychedelic activity unconfirmed. Cross-tolerance with 5-HT2A psychedelics would be expected if psychedelic effects are confirmed.":
    "",
    # Becaplermin / ベカプレミン
    "Recombinant platelet-derived growth factor, driving chemotaxis and proliferation of cells involved in wound repair.":
    "",
    # Cortisone acetate / 酢酸コルチゾン
    "Binds nuclear corticosteroid receptors, altering gene expression to reduce inflammatory cytokine production and immune cell activity.":
    "",
    # 1Bz-LSD
    "Presumed LSD prodrug via sequential deethylation (→ 1Bz-LAE) then hydrolysis → LSD; full chain characterized in vitro only.":
    "",
    # 1Bz-LSD
    "N1-benzoyl LSD (benzoyl = aromatic acyl group; distinct from 1B-LSD which is 1-butanoyl). In vitro: deethylation to 1Bz-LAE confirmed (Azuma et al. 2026, Drug Test Anal); further hydrolysis to LSD presumed. No validated human potency or dose range established.":
    "",
    # LAE-32
    "LAE-32 most likely produces its effects by binding to serotonin receptors in the brain. Like LSD, it may also bind to dopamine receptors.":
    "",
    # Eloralintide
    "Long-acting selective amylin (calcitonin/amylin) receptor agonist.":
    "",
    # Eloralintide
    "Proprietary acylated amylin analog under investigation for obesity; selective agonism of the amylin receptor promotes satiety and weight loss. Sequence unpublished.":
    "",
    # 2-FXiPr
    "Tentative IUPAC: 2-(2-fluorophenyl)-2-(isopropylamino)cyclohexan-1-one. The ortho-fluoro isomer replaces the methoxy group of MXE's pharmacophore. NMR-confirmed as ortho-F isomer. Sibling: 2-FXPr (n-propyl variant). Only a single anecdotal intranasal report exists (nervewing blog, 2025). It is not a validated dose source; it notes rapid tolerance. No CAS/CID available.":
    "",
    # 2-Me-PiHP
    "Synthetic cathinone, pyrovalerone subgroup (β-keto pyrrolidinophenone). Ortho ring-methyl isomer of α-PiHP. Peer-reviewed DAT IC50 = 7.6 nM (Forensic Sci Int 2025, PMID 40992254). NET not significantly inhibited. Documented in 113 Swedish seizures 2022–2025 and 5 forensic autopsy detections. No established human dose; strong 'no dose / high addiction potential' warning applies.":
    "",
    # Acetaminophen-Codeine
    "Codeine, largely through its metabolite morphine, activates mu-opioid receptors, and acetaminophen reduces prostaglandin synthesis in the brain.":
    "",
    # Adipotide
    "Pro-apoptotic peptidomimetic targeting white-fat vasculature.":
    "",
    # Adipotide
    "Homing peptide (CKGGRAKDC) fused via a GG linker to a pro-apoptotic D-amino-acid KLA domain [D(KLAKLAK)2]. Binds prohibitin/ANXA2 on white-adipose endothelium and induces apoptosis of the vasculature supplying fat tissue. Nephrotoxic.":
    "",
    # Amiloride-Hydrochlorothiazide
    "Amiloride blocks epithelial sodium channels in the kidney's collecting duct, and hydrochlorothiazide inhibits the sodium-chloride cotransporter in the distal tubule.":
    "",
    # Apigenin / アピゲニン
    "Low-Affinity GABA-A Benzodiazepine-Site Ligand":
    "",
    # Apigenin / アピゲニン
    "Apigenin competitively displaces flunitrazepam from the benzodiazepine site of bovine cortical membranes, weakly, and leaves muscarinic, α1-adrenergic and muscimol binding untouched. Which way it pushes the receptor is unresolved: in mice it was anxiolytic-like without muscle relaxation or anticonvulsant action, while in cultured rat neurons it reduced GABA-activated chloride currents, an effect flumazenil blocked, and its sedative effect in rats was not reversed by flumazenil, pointing to another system. All of these measurements come from animal tissue and animals.":
    "",
    # Ashwagandha
    "![](/文件/Withanolide_series.png)\n\nChemical structure of withanolides found in ashwagandha":
    "",
    # Azelastine-Fluticasone
    "Azelastine blocks histamine H1 receptors, and fluticasone reduces inflammation by acting on corticosteroid receptors in nasal tissue.":
    "",
    # BAM-15
    "Selective mitochondrial uncoupler; transports protons across the inner mitochondrial membrane without depolarizing the plasma membrane.":
    "",
    # BAM-15
    "Lipophilic weak acid protonophore; dissipates the inner mitochondrial membrane proton-motive force, increasing energy expenditure. Key distinction from DNP: does not depolarize the plasma membrane at therapeutic concentrations in mice, and does not raise body temperature. Oral bioavailability and short half-life measured in mice only; no human PK. Community dosing speculation is based on allometric scaling from mouse and is highly speculative.":
    "",
    # BOD
    "BOD most likely acts as a 5-HT2A receptor agonist.":
    "",
    # BPC-157 + TB-500
    "Co-administered tissue-repair stack (BPC-157 + Thymosin β4 fragment).":
    "",
    # BPC-157 + TB-500
    "Combination of the pentadecapeptide BPC-157 and the Thymosin β4 fragment TB-500, commonly stacked for soft-tissue and connective-tissue repair. Effects derive from each component's individual healing/angiogenic activity.":
    "",
    # Benadryl Cough Formula
    "An Indian cough syrup of diphenhydramine, ammonium chloride and sodium citrate: the diphenhydramine blocks H1 and muscarinic receptors, and the two salts thin and loosen airway secretions.":
    "",
    # Blue Lotus
    "Aporphine is considered the primary active constituent; it is a dopamine receptor agonist acting at both D1 and D2 receptors. Nuciferine is another important alkaloid: it acts as an antagonist at 5-HT2A, 5-HT, and 5-HT receptors while simultaneously acting as a partial agonist at D2, D5, and 5-HT receptors, and as a full agonist at 5-HT and D4 receptors. It also inhibits the dopamine transporter (DAT).\n\nThe effects of blue lotus are produced by a group of alkaloids known as the aporphines. This class contains numerous dopamine agonists, a broad range of serotonin antagonists and agonists, and various reuptake inhibitors. Apomorphine, the active metabolite of aporphine, shares a catechol structure similar to that of dopamine.":
    "",
    # Botulinum Toxin Type A / A型ボツリヌス毒素
    "Cleaves SNAP25 inside peripheral cholinergic nerve endings, blocking acetylcholine release at the neuromuscular junction.":
    "",
    # Chlorprothixene / クロルプロチキセン
    "Dopamine D2 and alpha-adrenergic receptor antagonist (thioxanthene)":
    "",
    # Chlorprothixene / クロルプロチキセン
    "According to its label, chlorprothixene acts against psychosis by blocking postsynaptic dopamine receptors in the brain and alpha-adrenergic receptors, and it inhibits the release of most hypothalamic and pituitary hormones. It raises prolactin and has antihistamine and antiemetic effects. The label attributes its strong sedation to damping input to the brainstem reticular formation.":
    "",
    # Clotrimazole / クロトリマゾール
    "Imidazole antifungal; inhibits fungal sterol 14α-demethylase (CYP51), blocking ergosterol synthesis":
    "",
    # Clotrimazole / クロトリマゾール
    "Clotrimazole binds the heme iron of fungal cytochrome P450 sterol 14α-demethylase (CYP51 / Erg11p) with 1:1 stoichiometry, blocking the demethylation of lanosterol to ergosterol. Depleting ergosterol and accumulating methylated sterol intermediates disrupts fungal cell membrane integrity and permeability, causing leakage of intracellular phosphorus compounds and potassium efflux.":
    "",
    # Cocoa / カカオ豆
    "The primary psychoactive constituents of cacao are theobromine, caffeine, and phenethylamine. Caffeine and theobromine are metabolized by xanthine oxidase, while phenethylamine is metabolized primarily by monoamine oxidase B.\n\nTheobromine has a half-life of 10 hours; however, more than 16% may remain unmetabolized 48 hours after a single 10 mg/kg ingestion.\n\nFor regular users, a 4–8 week caffeine-free period may be required for tolerance to reset.":
    "",
    # Codeine-Guaifenesin
    "Codeine, largely through its metabolite morphine, activates mu-opioid receptors, and guaifenesin thins airway mucus.":
    "",
    # Dextroamphetamine-Amphetamine
    "Releases dopamine and noradrenaline from nerve terminals and blocks their reuptake.":
    "",
    # Dutasteride-Tamsulosin
    "Dutasteride blocks conversion of testosterone to dihydrotestosterone via 5-alpha-reductase inhibition, and tamsulosin blocks prostate alpha-1A receptors, relaxing bladder-neck muscle.":
    "",
    # Emergency Contraceptive - Levonorgestrel
    "A progestin that delays or blocks ovulation and thickens cervical mucus.":
    "",
    # Emergency Contraceptive - Ulipristal
    "A selective progesterone receptor modulator that blocks progesterone receptors, delaying ovulation.":
    "",
    # Emtricitabine / エムトリシタビン
    "Emtricitabine is a synthetic analog of cytidine. Cellular enzymes phosphorylate it to emtricitabine 5'-triphosphate, which inhibits HIV-1 reverse transcriptase by competing with the natural substrate deoxycytidine 5'-triphosphate and, once incorporated into new viral DNA, ends the chain. It is a weak inhibitor of human DNA polymerases α, β and ε and of mitochondrial DNA polymerase γ.":
    "",
    # Emtricitabine-Tenofovir Alafenamide
    "Emtricitabine, a cytidine analog, is phosphorylated in cells to emtricitabine 5'-triphosphate. Tenofovir alafenamide is hydrolyzed inside cells to tenofovir, which is phosphorylated to tenofovir diphosphate. Both triphosphate-level forms compete with natural nucleotides for HIV-1 reverse transcriptase and end the viral DNA chain once incorporated.":
    "",
    # Emtricitabine-Tenofovir Disoproxil
    "Emtricitabine, a cytidine analog, and tenofovir, an adenosine monophosphate analog, are phosphorylated inside cells to their active forms, emtricitabine 5'-triphosphate and tenofovir diphosphate. Both compete with natural nucleotides for HIV-1 reverse transcriptase and end the viral DNA chain once incorporated.":
    "",
    # FOXO4-DRI
    "Senolytic D-retro-inverso peptide that disrupts FOXO4-p53 binding.":
    "",
    # FOXO4-DRI
    "FOXO4 DNA-binding-domain fragment synthesized as an all-D, reversed (D-retro-inverso) peptide fused to a TAT cell-penetrating sequence, conferring proteolytic resistance. Disrupts FOXO4-p53 interaction in senescent cells, causing p53 nuclear exclusion and selective apoptosis (senolysis). Renal-clearance concerns; mouse data only.":
    "",
    # Fluticasone-Umeclidinium-Vilanterol
    "Fluticasone activates glucocorticoid receptors reducing airway inflammation, umeclidinium blocks muscarinic receptors, and vilanterol activates beta-2 adrenergic receptors, relaxing airway smooth muscle.":
    "",
    # Fluticasone-Vilanterol
    "Fluticasone activates glucocorticoid receptors, reducing airway inflammation, and vilanterol activates beta-2 adrenergic receptors, relaxing airway smooth muscle.":
    "",
    # Follistatin 315
    "Activin/myostatin-binding glycoprotein isoform (circulating form).":
    "",
    # Follistatin 315
    "Follistatin splice isoform lacking the acidic C-terminal tail, predominantly circulating. Binds and neutralizes activin and myostatin (GDF-8), relieving inhibition of muscle growth. Human evidence is from AAV gene therapy, not injected peptide; injectable gray-market form has no human PK.":
    "",
    # Follistatin 344
    "Activin/myostatin-binding glycoprotein isoform (cell-surface form).":
    "",
    # Follistatin 344
    "Follistatin splice isoform with the acidic C-terminal tail, associating with the cell surface/heparan sulfate. Binds and neutralizes activin and myostatin (GDF-8). Human evidence is from AAV gene therapy, not injected peptide; injectable gray-market form has no human PK.":
    "",
    # Galsulfase
    "Recombinant N-acetylgalactosamine 4-sulfatase taken into lysosomes by mannose-6-phosphate receptors to catabolize dermatan sulfate.":
    "",
    # Glycopyrrolate-Formoterol
    "Glycopyrrolate blocks muscarinic receptors and formoterol activates beta-2 adrenergic receptors in the airways, relaxing airway smooth muscle.":
    "",
    # Green Tea Extract / 緑茶
    "Catechin Polyphenol Mixture (EGCG); Caffeine Unless Decaffeinated":
    "",
    # Green Tea Extract / 緑茶
    "Its pharmacology is that of its constituents: catechins, chiefly epigallocatechin gallate (EGCG), and, unless decaffeinated, caffeine. Little EGCG reaches the blood, with a half-life of a few hours; fasting gave over 3.5-fold the peak free EGCG of a dose taken with food. EGCG inhibits COMT in liver extracts, but a high single dose did not inhibit it in 24 volunteers' red cells. Green tea and EGCG-rich extract sharply lower some drugs' blood levels, possibly by blocking the gut transporter OATP1A2. An extract with caffeine raised daily energy use 4% in a one-day chamber study where the same caffeine alone did not; over 12 weeks one changed neither resting energy use nor body composition.":
    "",
    # Humanin
    "Mitochondrial-derived peptide; cytoprotective and anti-apoptotic.":
    "",
    # Humanin
    "24-aa mitochondrial-derived peptide encoded in the 16S rRNA region. Binds Bax and IGFBP3 to inhibit apoptosis; exerts neuroprotective and metabolic effects. The [Gly14] analog (HNG) is markedly more potent.":
    "",
    # Hyaluronidase / ヒアルロニダーゼ
    "Hydrolyzes hyaluronic acid at the glucosaminidic bond, lowering the viscosity of connective tissue.":
    "",
    # IGF-1 DES
    "Truncated IGF-1 (DES 1-3): IGF-1R agonist.":
    "",
    # IGF-1 DES
    "Native IGF-1 lacking its first three N-terminal residues (Gly-Pro-Glu), giving ~10× lower IGF-binding-protein affinity and short, potent, localized action at IGF-1R.":
    "",
    # Ipratropium-Albuterol
    "Ipratropium blocks muscarinic receptors and albuterol activates beta-2 adrenergic receptors in the airways, relaxing airway smooth muscle.":
    "",
    # JYI-73
    "Benzodiazepines produce their effects by binding to the benzodiazepine receptor site and acting on the receptor to amplify the efficiency and effects of the neurotransmitter gamma-aminobutyric acid (GABA). Because this site is the most abundant inhibitory receptor system in the brain, its modulation produces flubromazolam's sedative effects on the nervous system. The anticonvulsant properties of benzodiazepines may be partly or wholly due to binding at voltage-dependent sodium channels rather than at benzodiazepine receptors.\n\nLife-threatening adverse reactions have been observed at doses of flubromazolam as low as 3 mg.":
    "",
    # KPV
    "PepT1-Transported Anti-Inflammatory Tripeptide":
    "",
    # KPV
    "Taken up into intestinal epithelial and immune cells by the PepT1 transporter, where it inhibits NF-κB and MAP kinase inflammatory signaling (cell and mouse data). Its anti-colitis effect persists in MC1R-deficient mice, so it does not depend solely on the melanocortin-1 receptor that its parent hormone acts on.":
    "",
    # Kratom
    "The primary alkaloid mitragynine acts as a partial agonist at μ-opioid receptors (MOR), producing dose-dependent analgesic and euphoric effects. At lower doses, stimulant-like effects are attributed to α2-adrenergic agonism and 5-HT2A antagonism. The metabolite 7-hydroxymitragynine has substantially higher MOR potency. Unlike classical opioids, mitragynine also acts as a κ-opioid receptor antagonist.":
    "",
    # L-Arginine / L－アルギニン
    "Nitric Oxide Synthase Substrate; Urea Cycle Amino Acid":
    "",
    # L-Arginine / L－アルギニン
    "L-arginine is the amino acid that nitric oxide synthase converts into nitric oxide and citrulline. Taken by mouth, much of it is broken down by arginase in the gut wall and liver before it reaches the circulation. Its normal plasma level is already about 25 times the Michaelis constant of purified endothelial nitric oxide synthase; that supplements have still improved vascular function in some patients, the \"L-arginine paradox\", may be explained by raised ADMA, the body's own inhibitor of the enzyme. In healthy men, 6 g of the hydrochloride by mouth did not significantly change blood pressure or urinary nitrate, while 30 g by vein lowered blood pressure in step with plasma arginine.":
    "",
    # L-Citrulline / シトルリン
    "Arginine Precursor; Nitric Oxide Cycle Intermediate":
    "",
    # L-Citrulline / シトルリン
    "L-citrulline is an amino acid the body makes, mainly in the small intestine, and turns into arginine in two enzymatic steps, mainly in the kidney; nitric oxide synthase gives it back when it makes nitric oxide from arginine. Much of oral arginine is broken down in the gut wall and liver, while oral citrulline passes through: in healthy volunteers selected for high plasma ADMA, 0.75 g twice daily raised plasma arginine about as much as twice that dose of arginine, and 3 g twice daily also raised urinary nitrate and cGMP, markers of nitric oxide production, without improving flow-mediated dilation after one week. Its route through the organs was mapped in rats.":
    "",
    # Lemon Balm
    "GABA Transaminase Inhibition by Rosmarinic Acid (In Vitro)":
    "",
    # Lemon Balm
    "In vitro, a methanol extract of lemon balm leaf inhibited rat brain GABA transaminase, the enzyme that breaks GABA down; rosmarinic acid, about 1.5% of the dry leaf, accounted for most of the activity, with ursolic and oleanolic acids also active. Whether this happens after oral use is not known. Some leaf samples also displace ligands from human cortical nicotinic and muscarinic receptors, but the standardized extract that raised calmness in volunteers binds there only weakly, so cholinergic binding is unlikely to explain that effect.":
    "",
    # Lumateperone
    "5-HT2A-Preferring Antagonist with Weaker D2 and SERT Binding":
    "",
    # Lumateperone
    "Lumateperone is a potent 5-HT2A antagonist with sixty-fold weaker affinity for dopamine D2, moderate affinity for D1 and the serotonin transporter, and little at histamine H1 or muscarinic receptors. At D2 it blocks dopamine in cell assays; in rodents it blocked postsynaptic receptors but acted as a partial agonist at presynaptic ones. The FDA's 2019 review and first label accepted only the antagonism; in 2025, after a new animal study, the FDA accepted the presynaptic partial agonism and the label changed. Its N-desmethyl metabolite binds 5-HT2A and D2 much like the parent; the reduced-ketone metabolite, which circulates at several times the parent's level, binds 5-HT2A far more weakly.":
    "",
    # MMDA / 3-メトキシ-4,5-メチレンジオキシアンフェタミン
    "MMDA likely acts as a releasing agent and reuptake inhibitor of the key monoamine neurotransmitters serotonin, dopamine, and norepinephrine.\n\nIt has also been proposed to act as a 5-HT2A receptor agonist. However, the precise mechanism by which it produces its psychedelic and hallucinogenic effects is not yet fully understood.\n\nAlexander Shulgin noted that MMDA is responsible for some of the effects of myristicin.":
    "",
    # MXPr / メトキシプロパミン
    "Very little is known about the pharmacology of this substance. As an arylcyclohexylamine, however, it can reasonably be assumed to act as an NMDA receptor antagonist. NMDA receptors allow electrical signals to pass between neurons in the brain and spinal cord; for a signal to pass, the receptor must remain open. Dissociatives act by blocking NMDA receptors and forcing them closed. This disconnection of neurons results in loss of sensation, difficulty moving, and ultimately an experience analogous to the well-known \"K-hole.\"":
    "",
    # Methoxyflurane
    "Volatile Halogenated Ether Analgesic & General Anesthetic; GABA-A / Glycine Positive Allosteric Modulator":
    "",
    # Methoxyflurane
    "Methoxyflurane is a volatile fluorinated ether that potentiates inhibitory GABA-A and glycine receptors and inhibits excitatory ion channels in the central nervous system. At sub-anesthetic inhaled concentrations (3 mL handheld inhaler), it produces rapid somatic analgesia with minimal hemodynamic depression; hepatic CYP-mediated O-demethylation releases inorganic fluoride ions.":
    "",
    # Mexedrone
    "4-MMC-MeO acts as a releasing agent for serotonin and as a reuptake inhibitor of the monoamine neurotransmitters serotonin, dopamine, and norepinephrine. Despite its structural similarity to 4-MMC, it lacks the dopamine- and norepinephrine-releasing properties of the parent compound, and its reuptake inhibition and serotonin-releasing activity are approximately 10–20-fold weaker.\n\nThis elevation of neurotransmitter levels can account for the cognitive euphoria and the stimulant effects noted in anecdotal reports. Its serotonergic activity without significant dopaminergic or noradrenergic activity is analogous to MDAI, which is consistent with numerous user reports describing 4-MMC-MeO as sedating rather than stimulating.\n\nBecause its potency relative to 4-MMC is substantially lower (approximately 1/7 to 1/20 across different monoamine transporters), considerably higher doses are typically required to produce noticeable effects.":
    "",
    # Mometasone-Formoterol
    "Mometasone activates glucocorticoid receptors, reducing airway inflammation, and formoterol activates beta-2 adrenergic receptors, relaxing airway smooth muscle.":
    "",
    # Morning Glory
    "Lysergamide and/or isolysergamide (its epimer) are commonly cited as the primary sources of psychedelic activity. This theory remains contested, however, as anecdotal reports suggest that synthetic LSA and iso-LSA produce only mildly psychedelic effects; for a summary of human trials, see the section on Ergine below, and for further discussion see chapters 17 and entry 26 of TiHKAL: The Continuation.":
    "",
    # N-Methyl-Cyclazodone
    "N-methyl cyclazodone is an N,N-methylcyclopropyl derivative of pemoline, with approximately 4- to 6-fold greater potency. Pemoline is believed to have dopaminergic activity, although its precise mechanism has not been fully established. Pemoline has very low affinity for norepinephrine receptors, resulting in relatively mild sympathomimetic side effects (although increased dopamine release is thought to secondarily drive increased norepinephrine release, producing sympathomimetic effects).":
    "",
    # NB-5-MeO-DALT
    "N1-Boc thermolabile prodrug of 5-MeO-DALT; inactive until pyrolysis (~150–200°C) or acid conditions cleave the Boc group, releasing the 5-HT1A/2A agonist 5-MeO-DALT.":
    "",
    # NB-5-MeO-DALT
    "'NB-' prefix denotes N1-tert-butoxycarbonyl (NOT N-benzyl as sometimes assumed). Boc group cleaves at high temperature (pyrolysis/smoking route) or under acid conditions. Parent 5-MeO-DALT: 5-HT1A and 5-HT2A agonist with rapid onset and short duration. Delivered parent dose from the Boc compound is unpredictable. No validated dosing for the Boc form itself.":
    "",
    # NB-5-MeO-MiPT
    "N1-Boc thermolabile prodrug of 5-MeO-MiPT ('moxy'); inactive until Boc cleavage releases the potent 5-HT1A/2A agonist.":
    "",
    # NB-5-MeO-MiPT
    "'NB-' prefix denotes N1-tert-butoxycarbonyl (NOT N-benzyl). Parent 5-MeO-MiPT is a 5-HT1A and 5-HT2A agonist with moderate duration, metabolized by CYP2D6. Delivered parent dose from the Boc form is unpredictable. No validated dosing exists for the Boc compound.":
    "",
    # NMH
    "Due to the scarcity of research on this substance, discussion of its pharmacology is largely based on its chemical structure and its subjective similarity to other cathinone-class substances such as alpha-methylaminopentiophenone. NMH likely acts as both a dopamine and norepinephrine reuptake inhibitor, causing dopamine and norepinephrine to accumulate in the brain and producing effects such as stimulation and physical euphoria.\n\nCompared to alpha-methylaminopentiophenone and ethyl-hexedrone, NMH has lower potency, which is relatively straightforward to explain. It bears a larger non-polar side chain than alpha-methylaminopentiophenone, while ethyl-hexedrone carries an ethyl rather than a methyl group, producing a notable shift in electronegativity.":
    "",
    # PCP / フェンサイクリジン
    "Non-Competitive NMDA Antagonist and Dopamine Reuptake Inhibitor":
    "",
    # PCP / フェンサイクリジン
    "Blocks NMDA glutamate receptors as a non-competitive (open-channel) antagonist. Also raises synaptic dopamine (largely through indirect/allosteric effects on monoamine transport rather than high-affinity direct DAT blockade), which distinguishes it from other dissociatives and contributes to its stimulant properties and higher psychosis risk. Also interacts with sigma receptors, nicotinic receptors, and voltage-gated sodium channels.":
    "",
    # PE-22-28
    "TREK-1 (K2P) potassium channel blocker; fast antidepressant candidate.":
    "",
    # PE-22-28
    "Seven-residue fragment derived from spadin (sortilin/neurotensin-receptor-3 propeptide). Inhibits the TREK-1 background potassium channel, producing fast antidepressant-like and neurogenic effects in preclinical models.":
    "",
    # PGPIPN
    "Casein-derived immunomodulatory hexapeptide.":
    "",
    # PGPIPN
    "Bovine β-casein-derived hexapeptide (Pro-Gly-Pro-Ile-Pro-Asn) reported to have immunomodulatory and anti-inflammatory/antitumor activity in preclinical studies.":
    "",
    # PNC-27
    "Membrane-disrupting anticancer peptide; p53(12-26) MDM2-binding domain plus penetratin leader.":
    "",
    # PNC-27
    "Fuses the p53 residues 12-26 (HDM-2/MDM2-binding domain) to a penetratin membrane-leader sequence. Selectively forms transmembrane pores in cancer cells that present HDM-2 at the membrane, causing necrosis while sparing normal cells. No human data.":
    "",
    # Passionflower
    "GABA-System Binding by Whole Extract (In Vitro)":
    "",
    # Passionflower
    "In rat brain membranes, a passionflower dry extract displaced ligands from the GABA-A agonist site and from GABA-B receptors, inhibited GABA uptake into synaptosomes and acted as a GABA-B antagonist in a GTPγS assay, while the benzodiazepine and ethanol sites of GABA-A were essentially unaffected. Applied to hippocampal slices, extract evoked GABA-A currents directly, but those came from GABA contained in the extract itself and disappeared once its amino acids were removed. How these findings relate to effects after a person swallows passionflower has not been established.":
    "",
    # Promethazine-Codeine
    "Codeine, largely through its metabolite morphine, activates mu-opioid receptors, and promethazine blocks histamine H1 receptors.":
    "",
    # Psyllium
    "Absorbs water in the intestine as a soluble fiber, softening and bulking the stool.":
    "",
    # RAD-150
    "Presumed AR agonist prodrug: benzoate ester hydrolysis releases RAD-140-like moiety.":
    "",
    # RAD-150
    "Nonsteroidal SARM; benzoate ester prodrug of a RAD-140 structural analog. Carboxylesterase hydrolysis presumed to yield active AR-agonist metabolite. No published receptor binding data for RAD-150 itself. Distinct molecule from RAD-140 (CAS 1208070-53-4 vs 1182367-47-0).":
    "",
    # SR-9011
    "REV-ERBα/β agonist; represses Bmal1/Clock gene expression to alter circadian rhythms and metabolic gene programs.":
    "",
    # SR-9011
    "Nuclear receptor REV-ERB (NR1D1/NR1D2) dual agonist. Represses clock gene Bmal1 expression; upregulates fatty acid oxidation genes; reduces inflammatory gene expression. Better oral bioavailability than SR9009. Human PK not established; half-life is preclinical only.":
    "",
    # Saffron
    "Botanical Extract (Crocin, Safranal, Crocetin); Monoaminergic & Antioxidant Modulator":
    "",
    # Saffron
    "Saffron stigma extracts contain water-soluble apocarotenoids (crocins and crocetin) and the volatile monoterpene aldehyde safranal. Preclinical models suggest weak modulation of serotonin, dopamine, and norepinephrine reuptake alongside NMDA and GABA-A activity and anti-inflammatory antioxidant signaling.":
    "",
    # Sebelipase Alfa / セベリパーゼ アルファ
    "Recombinant lysosomal acid lipase that breaks down lysosomal cholesteryl esters and triglycerides.":
    "",
    # Senna-Docusate
    "Senna stimulates colon muscle contractions, and docusate softens stool by drawing in water and fat.":
    "",
    # Sinecatechins
    "The mode of action of Veregen ® involved in the clearance of genital and perianal warts is unknown. In vitro, sinecatechins had anti-oxidative activity; the clinical significance of this finding is unknown.":
    "",
    # Technetium Tc-99M Sestamibi / セスタミビ
    "Cationic technetium complex retained within myocardial mitochondria through electrostatic interactions.":
    "",
    # Thymosin alpha-1
    "Thymic immunomodulatory peptide; promotes T-cell maturation and Th1 responses.":
    "",
    # Thymosin alpha-1
    "N-acetylated 28-aa thymic peptide that modulates T-cell maturation, increases Th1 cytokine output (IL-2, IFN), and enhances dendritic-cell and NK function.":
    "",
    # Tofisopam / トフィソパム
    "Phosphodiesterase inhibitor (PDE4, PDE10, PDE3, PDE2)":
    "",
    # Tofisopam / トフィソパム
    "Tofisopam's anxiolytic mechanism is not established. It does not bind the benzodiazepine site of the GABA-A receptor. Tested against ten human recombinant phosphodiesterases, it inhibited PDE4A most strongly, then PDE10A, PDE3A and PDE2A, weakly inhibited PDE1 and PDE5, and left PDE6, PDE8, PDE9 and PDE11 unaffected.":
    "",
    # Tramadol-Acetaminophen
    "Tramadol activates mu-opioid receptors and blocks serotonin and norepinephrine reuptake, and acetaminophen reduces prostaglandin synthesis in the brain.":
    "",
    # Triamterene-Hydrochlorothiazide
    "Triamterene blocks epithelial sodium channels in the kidney's collecting duct, and hydrochlorothiazide inhibits the sodium-chloride cotransporter in the distal tubule.":
    "",
    # Umeclidinium-Vilanterol
    "Umeclidinium blocks muscarinic receptors and vilanterol activates beta-2 adrenergic receptors in the airways, relaxing airway smooth muscle.":
    "",
    # Valerian
    "Valerenic Acid: β2/β3-Selective GABA-A Modulator":
    "",
    # Valerian
    "Valerian's best-characterized constituent, valerenic acid, enhances GABA-A receptor currents only when the receptor carries a β2 or β3 subunit, through a site flumazenil does not block (most likely the loreclezole pocket), and inhibits them at high concentrations. It binds rat brain membranes with nanomolar affinity, and its anxiolytic-like effect in mice disappears when the β3 subunit carries the N265M point mutation, while diazepam's remains. Which constituents account for the effects of whole valerian preparations in people has not been established.":
    "",
    # bk-BZP
    "1-Benzoylpiperazine is a piperazine (benzoylpiperazine), not a cathinone. Despite the 'bk' (beta-keto) prefix, it lacks the beta-keto moiety characteristic of cathinones. Only rodent pharmacology available; no human receptor binding data confirmed.":
    "",
    # 分類 Stimulant
    "Central Nervous System Stimulant":
    "",
    # 分類 Stimulant
    "Increases central nervous system activity by enhancing monoamine neurotransmission, typically through increased release or reduced reuptake of dopamine and/or norepinephrine. The specific mechanism varies by substance class (releasing agents, reuptake inhibitors, or receptor agonists). Effects include increased alertness, attention, and energy.":
    "",
    # 分類 Opioid
    "μ-Opioid Receptor Ligand":
    "",
    # 分類 Opioid
    "Acts at μ-opioid receptors (MOR), G-protein coupled receptors distributed throughout the central and peripheral nervous system. MOR activation inhibits adenylyl cyclase, opens inwardly rectifying potassium channels, and closes voltage-gated calcium channels, reducing neuronal excitability and neurotransmitter release. The result is analgesia, euphoria, respiratory depression, and slowed gastrointestinal transit. How far this particular compound activates the receptor, and whether it also engages κ or δ, is not characterized here; the receptor panel below carries whatever has been measured for it.":
    "",
    # 分類 GABAergic
    "Voltage-Gated Calcium Channel α2δ Subunit Ligand":
    "",
    # 分類 GABAergic
    "Binds to the α2δ-1 subunit of voltage-gated calcium channels (VGCCs), reducing calcium influx at presynaptic nerve terminals. This decreases the release of excitatory neurotransmitters including glutamate, norepinephrine, substance P, and calcitonin gene-related peptide. Despite the name, gabapentinoids do not interact with GABA receptors or GABA metabolism.":
    "",
    # 分類 Empathogen
    "Monoamine Releasing Agent (Serotonin-Predominant)":
    "",
    # 分類 Empathogen
    "Increases synaptic serotonin, dopamine, and norepinephrine, with a predominant serotonergic component that distinguishes empathogens from classical stimulants. Many also stimulate the release of oxytocin from the hypothalamus, contributing to prosocial effects, emotional openness, and feelings of empathy and connectedness.":
    "",
    # 分類 Nootropic
    "Cognitive-Enhancing Agent (Nootropic)":
    "",
    # 分類 Nootropic
    "Nootropic agents enhance cognitive function through diverse mechanisms which may include modulation of acetylcholine, glutamate, or monoamine neurotransmitter systems; improvement of cerebral blood flow; neuroprotection through antioxidant activity; or modulation of neuroplasticity signaling cascades. Mechanisms vary widely and are substance-specific.":
    "",
    # 分類 Depressant
    "Central Nervous System Depressant":
    "",
    # 分類 Depressant
    "Reduces central nervous system excitability, typically through enhancement of inhibitory GABAergic neurotransmission and/or reduction of excitatory glutamatergic neurotransmission. Produces sedation, anxiolysis, and muscle relaxation in a dose-dependent manner.":
    "",
    # 分類 OrexinAntagonist
    "Dual Orexin Receptor Antagonist (DORA)":
    "",
    # 分類 OrexinAntagonist
    "Competitively blocks the orexin (hypocretin) receptors OX1R and OX2R, the targets of the wake-promoting neuropeptides orexin-A and orexin-B released from the lateral hypothalamus. Rather than broadly sedating the brain like a GABAergic hypnotic, it withdraws a specific \"stay awake\" drive that stabilizes arousal, permitting the natural transition into sleep with largely preserved sleep architecture and arousability. Because it does not enhance GABA or depress brainstem respiratory centers, it lacks the respiratory-depression synergy and dependence liability of benzodiazepines, Z-drugs, and other GABAergic sedatives.":
    "",
    # 分類 Antidepressant
    "Antidepressant (Monoamine Modulator)":
    "",
    # 分類 Antidepressant
    "Modulates monoamine neurotransmitter systems (serotonin, norepinephrine, and/or dopamine) through various mechanisms including reuptake inhibition, enzyme inhibition, or receptor modulation. The specific mechanism depends on the drug class. Therapeutic effects typically develop over 2–6 weeks.":
    "",
    # 分類 Antipsychotic
    "Antipsychotic (Dopamine Receptor Antagonist)":
    "",
    # 分類 Antipsychotic
    "Blocks dopamine D2 receptors in the mesolimbic pathway, reducing positive psychotic symptoms. Whether this compound also carries the 5-HT2A antagonism that distinguishes the second-generation agents, and the histamine, muscarinic and adrenergic activity that drives sedation and orthostasis, varies across the class and is not characterized here.":
    "",
    # 分類 Analgesic
    "Analgesic Agent":
    "",
    # 分類 Analgesic
    "Reduces pain perception through mechanisms that may include inhibition of prostaglandin synthesis, activation of endogenous opioid pathways, modulation of descending pain inhibitory circuits, or blockade of peripheral nociceptor sensitization. The specific mechanism depends on the drug class.":
    "",
    # 分類 Antihistamine
    "Histamine H1 Receptor Antagonist":
    "",
    # 分類 Antihistamine
    "Blocks histamine H1 receptors, reducing the itching, flare, wheal and vasodilation of the histamine response. Whether this compound crosses into the central nervous system (the difference between a sedating first-generation antihistamine with a muscarinic load and a peripherally selective second-generation one) is not characterized here.":
    "",
    # 分類 Cardiovascular
    "Cardiovascular Agent":
    "",
    # 分類 Cardiovascular
    "Modulates cardiovascular function through mechanisms including adrenergic receptor blockade, calcium channel inhibition, renin-angiotensin system modulation, or direct vasodilation. The specific mechanism depends on the drug class.":
    "",
    # 分類 Antimicrobial
    "Antimicrobial Agent":
    "",
    # 分類 Antimicrobial
    "Eliminates or inhibits the growth of microorganisms by targeting microbial-specific processes such as cell wall synthesis, protein synthesis, nucleic acid replication, metabolic pathways, or cell membrane integrity.":
    "",
    # 分類 Gastrointestinal
    "Gastrointestinal Agent":
    "",
    # 分類 Gastrointestinal
    "Modulates digestive function through mechanisms such as acid secretion inhibition, motility modulation, mucosal protection, or neurotransmitter receptor interactions in the enteric nervous system.":
    "",
    # 分類 Respiratory
    "Respiratory Agent":
    "",
    # 分類 Respiratory
    "Modulates airway function through mechanisms including bronchodilation via β2-adrenergic agonism or anticholinergic blockade, anti-inflammatory effects from corticosteroids, mast cell stabilization, or leukotriene receptor antagonism.":
    "",
    # 分類 Endocrine
    "Endocrine Agent":
    "",
    # 分類 Endocrine
    "Modulates hormonal signaling through receptor agonism or antagonism, enzyme inhibition affecting hormone synthesis or metabolism, or direct hormone replacement. Interacts with the hypothalamic-pituitary-endocrine axes.":
    "",
    # 分類 Immunological
    "Immunomodulatory Agent":
    "",
    # 分類 Immunological
    "Modulates immune system function through mechanisms such as inhibition of inflammatory cytokine production, suppression of T-cell or B-cell activation, complement system modulation, or targeted inhibition of specific immune pathways.":
    "",
    # 分類 Supplement
    "Dietary Supplement":
    "",
    # 分類 Supplement
    "Supports physiological functions through various mechanisms including enzyme cofactor activity, antioxidant effects, neurotransmitter precursor supply, hormonal modulation, or direct receptor interactions. Mechanisms vary widely and are substance-specific.":
    "",
    # 分類 Other
    "Pharmacological Agent":
    "",
    # 分類 Other
    "This substance's mechanism may involve several targets or may not be fully known. For detail, see a pharmacology reference.":
    "",
}
