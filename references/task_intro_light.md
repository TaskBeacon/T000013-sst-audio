# 听觉停止信号任务：反应取消的测量原理、神经机制与解释边界

人类需要在动作已经进入准备或执行阶段后，根据突发环境信息迅速取消该动作。此类反应取消无法由成功停止试次上的外显反应时直接观察，因为成功本身表现为反应缺失。停止信号任务（stop-signal task, SST）以“进行”过程与“停止”过程之间的时间竞争解决了这一测量难题，并以停止信号反应时（stop-signal reaction time, SSRT）估计潜在停止过程的完成时间。该范式因而成为研究反应性抑制、动作控制及其异常的重要工具，但 SSRT 的有效解释依赖任务设计、停止信号检测、参与者策略和赛马模型假设。听觉停止信号可提高信号显著性和时间分辨率，同时也把听觉检测速度纳入 SSRT。对该变式的解释必须区分感觉检测、注意触发、动作取消和错误监测，而不能把所有停止相关差异归为单一“抑制能力”。

## 1. 范式提出与理论基础

早期延迟停止实验表明，第二个信号越晚出现，已经启动的反应越难被取消，由此建立了停止概率随停止信号延迟（stop-signal delay, SSD）变化的基本操作（Lappin & Eriksen, 1966）。Logan 与 Cowan（1984）随后提出独立赛马模型：进行刺激启动 go runner，停止信号启动 stop runner；停止过程先完成时不产生按键，进行过程先完成时则出现失败停止反应。模型将不可见的停止完成时间与可观察的进行反应时分布、SSD 及停止试次反应概率联系起来，使反应取消从成功率描述转化为潜在时间估计。

模型包含两类关键独立性。随机独立性要求单个试次中进行与停止完成时间相互独立；情境独立性要求停止信号的出现不改变进行过程的潜在分布。典型可检验预测是失败停止试次反应时应短于进行试次反应时，因为只有进行过程较快的停止试次才会产生反应。仿真研究进一步说明，固定 SSD、阶梯追踪、试次数、进行反应时偏态和遗漏都会改变 SSRT 的偏差与精度（Band et al., 2003）。因此，赛马模型既是测量工具，也是限定 SSRT 可解释范围的统计模型。

## 2. 任务逻辑、流程与核心指标

标准 SST 以二选一反应作为进行任务：多数试次要求根据刺激尽快、准确按键，少数停止试次则在进行刺激之后呈现额外停止信号，要求取消尚未完成的按键。停止信号通常占约 25%，以降低参与者等待信号的可预测性，同时保留足够的停止试次。标准 1-up/1-down 追踪在成功停止后延长 SSD、失败停止后缩短 SSD，使停止反应概率趋近 0.50；此时既可获得充分数量的成功与失败停止试次，又能覆盖个体反应能力附近的难度范围（Verbruggen et al., 2019）。接近 0.50 的停止成功率是自适应程序的预期结果，不能单独作为抑制能力指标。

主要观测量包括进行试次正确率、遗漏率和反应时分布，停止试次反应概率与失败停止反应时，以及各 SSD 下的抑制函数。非参数积分法按停止试次反应概率确定进行反应时分布的相应分位点，再减去平均 SSD 得到 SSRT；进行遗漏应以最大反应时替代，以减少分布截断带来的偏差。均值法虽然简便，却对进行反应时分布的右偏和遗漏更敏感（Verbruggen et al., 2019）。参数方法可估计完整停止时间分布并显式表示个体与试次层变异，但其结论同样取决于分布形式和模型识别性（Matzke et al., 2013）。

阶段解释应与操作严格对应。进行刺激出现至停止信号出现前的 SSD 区间主要包含刺激辨别、反应选择和动作准备；停止信号出现后的过程同时包含信号检测、停止过程触发与运动输出取消。SSRT 是这条处理链的总潜伏期，不是纯粹运动抑制时间。参与者因预期停止信号而延长进行反应，属于前摄性控制；停止信号出现后取消动作属于反应性控制。进行反应变慢会提高停止成功率并改变 SSD，若仅比较 SSRT 或停止正确率，策略性等待可能被误作停止效率改善。

试次序列还允许考察停止后的行为调整。停止试次之后的进行反应通常减慢，但该效应可能来自错误监测、罕见事件定向、对下一停止信号的预期或刺激—停止联结，不能直接等同于上一试次抑制过程的延续。若研究目标是前摄性控制或序列学习，应控制前一试次类型、当前刺激重复及 SSD，并避免把为获得稳定 SSRT 而设置的区组反馈当作中性程序。SSRT、停止后减速和停止触发概率分别对应不同的可观测关系，合并为单一总分会削弱构念可识别性（Verbruggen et al., 2019）。

## 3. 主要行为与神经科学发现

### 3.1 听觉信号、行为效应与潜在过程

听觉停止信号通常比视觉停止信号产生更短的 SSRT 和更早的停止相关事件相关电位（event-related potential, ERP）潜伏期，说明跨模态、显著的听觉事件可以加快停止链条的早期检测与触发（Ramautar et al., 2006）。这一优势并不证明后续运动取消过程本身更强；信号强度、声学起止精度、背景噪声、听力状态和跨模态注意均可能改变测得的 SSRT。听觉版本适合把视觉进行刺激与停止事件在感觉通道上分离，也适合脑电图（electroencephalography, EEG）事件锁定，但跨研究比较必须把信号模态视为实质性任务参数。

触发失败进一步限制了传统 SSRT 的含义。部分停止试次中，参与者可能未检测或未启动停止过程；传统非参数估计通常把这些试次当作停止过程过慢，从而高估 SSRT。对停止过程触发概率进行建模后，某些个体差异或条件效应可更多归因于注意触发的可靠性，而非停止速度（Skippen et al., 2020）。因此，进行遗漏、极端 SSD、停止信号显著性和失败停止反应时分布都应与 SSRT 一并报告。

### 3.2 EEG 的时间进程证据

停止信号锁定的额中 N2/P3 复合波长期被用于描述停止过程。成功与失败停止试次呈现不同的 N2、P3 振幅和头皮分布，早期研究据此把 N2/P3 分别联系到冲突、抑制和结果监测（Kok et al., 2004）。后续个体层分析发现，额中央 P3 起始潜伏期在成功停止时更早，并与 SSRT 相关，支持其对停止链条时序的敏感性（Wessel & Aron, 2015）。

上述关联不等于 P3 是停止过程的特异标记。停止信号兼具低频、突发和任务相关属性，成功与失败条件还在注意捕获、动作执行和错误监测上不同。纳入触发失败后，经典 ERP 差异的一部分可由信号检测与触发可靠性解释（Skippen et al., 2020）。EEG 因而适合检验“停止相关加工何时发生”，但头皮 N2/P3 不能单独确定信号来源，也不能仅凭成功停止大于进行或失败停止的对比证明特异运动抑制。

### 3.3 功能磁共振成像的网络参与证据

事件相关功能磁共振成像（functional magnetic resonance imaging, fMRI）研究把停止相关活动定位到右侧额下皮层、前辅助运动区、前岛叶、背侧前扣带及基底节—丘脑环路。右额下皮层和丘脑底核活动与较快 SSRT 的关联，支持额叶—丘脑底核通路参与快速调整运动输出阈值（Aron & Poldrack, 2006）。然而，血氧水平依赖（blood-oxygen-level-dependent, BOLD）对比反映条件相关网络参与，无法凭相关活动确定单一区域的充分或必要因果作用。

近期激活似然估计元分析显示，标准与复杂 SST 均稳定招募多重需求网络，而 SST 与 go/no-go 任务的汇聚模式并不相同；这与“取消已启动动作”和“预先不启动动作”的操作差异一致（Aziz-Safaie et al., 2024）。同时，成功停止大于进行的对比混合了信号稀有性、感觉检测、冲突和反应缺失，成功大于失败停止又混合了动作执行与错误加工。较强的机制推断需要结合多个对比、行为模型、时序证据及必要的因果操控，而非依据脑区名称反向推断“抑制”。

## 4. 范式发展与主要应用

SST 已从一般成人实验扩展至注意缺陷多动障碍、强迫症、精神分裂症和物质使用等临床研究。跨诊断元分析发现，若干患者组在群体水平表现出较长 SSRT，但效应大小与任务版本、样本及数据处理有关，不同障碍也不存在一致缺损（Lipszyc & Schachar, 2010）。针对强迫症的更新元分析报告患者组 SSRT 平均延长约 23 ms，而进行反应均值无显著差异，说明阶段分离能够提供超越一般反应速度的信息（Mar et al., 2022）。

这些结果支持 SST 作为群体机制研究和治疗相关认知表型的工具，尚不足以把单次 SSRT 用作个体诊断。症状严重度、药物、共病、年龄和速度—准确权衡均可影响表现；群体均值差异也不保证个体排序稳定。方法学发展因此逐渐从单一 SSRT 转向联合估计停止速度、触发失败、进行过程与策略调整，并强调开放任务、预注册排除标准和完整分布报告。

## 5. 测量效度与解释边界

SST 在标准化设计下具有明确的过程模型和良好的群体效应灵敏度，但其可靠性随研究目的而变。早期汇总研究表明，合并多次测量、增加试次并采用预定宽松排除标准可提高 SSRT 信度（Congdon et al., 2012）。2019 年共识建议群体比较至少获得约 50 个停止试次，并明确指出这一数量通常不足以保证个体差异研究或诊断所需的稳定性（Verbruggen et al., 2019）。跨三个数据集及系统综述的近期研究进一步发现，SSRT 和常见停止相关 EEG 指标的时间稳定性总体偏低，而外显行为及非抑制加工指标相对更稳定（Thunberg et al., 2024）。稳健的群体平均效应与可靠的个体排序属于不同测量目标。

结构效度还依赖模型假设。短 SSD 下，停止信号可能直接干扰进行刺激编码，导致进行与停止过程不再情境独立；这一违背已在听觉与视觉信号、手动与眼动反应中重复出现，并可能改变排除短 SSD 前后的结论（Bissett et al., 2021）。固定 SSD 边界、非标准追踪、较高进行遗漏和策略性减速都会使平均 SSD 远离目标区间。研究设计应预先检查失败停止反应是否快于进行反应、停止反应概率是否接近 0.50、SSD 是否大量触及边界，并同时报告进行表现。SSRT 最适合被表述为特定任务条件下停止链条的模型估计量，而非跨模态、跨版本不变的抑制特质。

效度判断还应与推断层级对应。实验内操控可回答停止链条是否随信号显著性、预期或临床状态变化；横断面相关只能说明 SSRT 与症状或神经指标共同变化；个体筛查则额外要求跨时稳定性、常模和分类增益。当前证据最充分的是标准化条件下的群体比较。将单次测量用于个体预测时，应通过独立样本验证，并报告相对于进行反应时、遗漏率及一般加工速度的增量效度。

## 6. TaskBeacon 中的任务实现

### 6.1 任务资源与访问入口

| 资源 | ID | 用途 | 地址 |
|---|---|---|---|
| 完整实验实现 | T000013 | PsychoPy 行为/EEG 采集版源代码 | [GitHub](https://github.com/TaskBeacon/T000013-sst-audio) |
| 浏览器预览源代码 | H000013 | 对齐核心条件与流程的网页预览；不替代 EEG 采集 | [GitHub](https://github.com/TaskBeacon/H000013-sst-audio) |
| 在线运行入口 | H000013 | 行为型浏览器体验 | [运行任务](https://taskbeacon.github.io/psyflow-web/?task=H000013-sst-audio) |

### 6.2 实现流程与关键参数

TaskBeacon 当前版本采用中文指导语和视觉左右箭头进行任务，F/J 分别对应左/右反应，听觉短音作为停止信号。完整实验含 3 个区组、每区组 70 个试次；默认每区组约 25% 为停止试次，共约 54 个停止试次。每个试次先呈现 0.8–1.0 s 随机注视，进行反应窗为 1.0 s；进行遗漏后呈现 0.8 s 提示。SSD 初值 0.25 s，以 0.05 s 为步长，在 0.05–0.50 s 内共享调整。区组结束反馈进行击中率和停止成功率，试次事件标记支持 EEG 与行为数据同步。

![TaskBeacon 听觉停止信号任务流程](../task_flow.png)

**图 1. TaskBeacon 听觉停止信号任务的试次流程。** 进行试次在注视后呈现白色左/右箭头，参与者须在 1,000 ms 内按 F/J；无反应时出现 800 ms 提示。停止试次先呈现相同箭头，在 50–500 ms 的 SSD 后叠加听觉短音，并在剩余进行反应窗内要求取消按键；SSD 前或短音后的任一按键均记为停止失败。控制器在停止成功率的累计历史值高于 0.50 时增加 SSD，否则减少 SSD，并限制在 50–500 ms。该累计比例规则不同于仅依据紧邻一次停止结果更新的标准 1-up/1-down 阶梯法，所得 SSD 动态和后续 SSRT 解释不应直接视为标准追踪的等价实现。

该实现记录进行反应、遗漏、停止信号前后按键、停止成败及逐试次 SSD，可据此计算进行表现、停止反应概率和模型检查指标。若以 SSRT 为主要结局，分析方案还需预先规定积分法、进行遗漏替代、边界 SSD 处理及赛马模型检查；现有任务流程本身不自动保证 SSRT 估计有效。浏览器版本用于体验核心行为流程，不包含完整实验的 EEG 采集环境。

## 参考文献

Aron, A. R., & Poldrack, R. A. (2006). Cortical and subcortical contributions to stop signal response inhibition: Role of the subthalamic nucleus. *The Journal of Neuroscience, 26*(9), 2424–2433. https://doi.org/10.1523/JNEUROSCI.4682-05.2006

Aziz-Safaie, T., Müller, V. I., Langner, R., Eickhoff, S. B., & Cieslik, E. C. (2024). The effect of task complexity on the neural network for response inhibition: An ALE meta-analysis. *Neuroscience & Biobehavioral Reviews, 158*, 105544. https://doi.org/10.1016/j.neubiorev.2024.105544

Band, G. P. H., van der Molen, M. W., & Logan, G. D. (2003). Horse-race model simulations of the stop-signal procedure. *Acta Psychologica, 112*(2), 105–142. https://doi.org/10.1016/S0001-6918(02)00079-3

Bissett, P. G., Jones, H. M., Poldrack, R. A., & Logan, G. D. (2021). Severe violations of independence in response inhibition tasks. *Science Advances, 7*(12), eabf4355. https://doi.org/10.1126/sciadv.abf4355

Congdon, E., Mumford, J. A., Cohen, J. R., Galvan, A., Canli, T., & Poldrack, R. A. (2012). Measurement and reliability of response inhibition. *Frontiers in Psychology, 3*, 37. https://doi.org/10.3389/fpsyg.2012.00037

Kok, A., Ramautar, J. R., De Ruiter, M. B., Band, G. P. H., & Ridderinkhof, K. R. (2004). ERP components associated with successful and unsuccessful stopping in a stop-signal task. *Psychophysiology, 41*(1), 9–20. https://doi.org/10.1046/j.1469-8986.2003.00127.x

Lappin, J. S., & Eriksen, C. W. (1966). Use of a delayed signal to stop a visual reaction-time response. *Journal of Experimental Psychology, 72*(6), 805–811. https://doi.org/10.1037/h0021266

Lipszyc, J., & Schachar, R. (2010). Inhibitory control and psychopathology: A meta-analysis of studies using the stop signal task. *Journal of the International Neuropsychological Society, 16*(6), 1064–1076. https://doi.org/10.1017/S1355617710000895

Logan, G. D., & Cowan, W. B. (1984). On the ability to inhibit thought and action: A theory of an act of control. *Psychological Review, 91*(3), 295–327. https://doi.org/10.1037/0033-295X.91.3.295

Mar, K., Townes, P., Pechlivanoglou, P., Arnold, P., & Schachar, R. (2022). Obsessive compulsive disorder and response inhibition: Meta-analysis of the stop-signal task. *Journal of Psychopathology and Clinical Science, 131*(2), 152–161. https://doi.org/10.1037/abn0000732

Matzke, D., Dolan, C. V., Logan, G. D., Brown, S. D., & Wagenmakers, E.-J. (2013). Bayesian parametric estimation of stop-signal reaction time distributions. *Journal of Experimental Psychology: General, 142*(4), 1047–1073. https://doi.org/10.1037/a0030543

Ramautar, J. R., Kok, A., & Ridderinkhof, K. R. (2006). Effects of stop-signal modality on the N2/P3 complex elicited in the stop-signal paradigm. *Biological Psychology, 72*(1), 96–109. https://doi.org/10.1016/j.biopsycho.2005.08.001

Skippen, P., Fulham, W. R., Michie, P. T., Matzke, D., Heathcote, A., & Karayanidis, F. (2020). Reconsidering electrophysiological markers of response inhibition in light of trigger failures in the stop-signal task. *Psychophysiology, 57*(10), e13619. https://doi.org/10.1111/psyp.13619

Thunberg, C., Wiker, T., Bundt, C., & Huster, R. J. (2024). On the (un)reliability of common behavioral and electrophysiological measures from the stop signal task: Measures of inhibition lack stability over time. *Cortex, 175*, 81–105. https://doi.org/10.1016/j.cortex.2024.02.008

Verbruggen, F., Aron, A. R., Band, G. P. H., Beste, C., Bissett, P. G., Brockett, A. T., Brown, J. W., Chamberlain, S. R., Chambers, C. D., Colonius, H., Colzato, L. S., Corneil, B. D., Coxon, J. P., Dupuis, A., Eagle, D. M., Garavan, H., Greenhouse, I., Heathcote, A., Huster, R. J., . . . Boehler, C. N. (2019). A consensus guide to capturing the ability to inhibit actions and impulsive behaviors in the stop-signal task. *eLife, 8*, e46323. https://doi.org/10.7554/eLife.46323

Wessel, J. R., & Aron, A. R. (2015). It's not too late: The onset of the frontocentral P3 indexes successful response inhibition in the stop-signal paradigm. *Psychophysiology, 52*(4), 472–480. https://doi.org/10.1111/psyp.12374
