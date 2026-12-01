- [ ] `WZX-CH01-013-174800` | 2026-11-30 | `#极限 #概念盲区`
  - **题干要点**：考察“$\forall \varepsilon \in (0,1), \exists N \in \mathbb{N}^+, \forall n \ge N, |x_n - a| \le 2\varepsilon$”与“$\lim_{n \to \infty} x_n = a$”的充要关系。
  - **卡壳点**：对 $\varepsilon \in (0,1)$ 的范围限制以及 $|x_n - a| \le 2\varepsilon$ 的充要性判断不够扎实。
  - **正确动作**：紧扣 $\varepsilon$ 的“任意小”与“正数”本质，检验双向推导是否成立。
  - **重算记录**：待闭卷重算
<!--
答案：C
解析：
1. 充分性：对任意 $\varepsilon' > 0$，取 $\varepsilon = \min\left(\frac{\varepsilon'}{2}, \frac{1}{2}\right) \in (0,1)$，由已知存在 $N$，当 $n \ge N$ 时 $|x_n - a| \le 2\varepsilon \le \varepsilon'$，故 $\lim_{n \to \infty} x_n = a$ 成立。
2. 必要性：若 $\lim_{n \to \infty} x_n = a$，则对任意 $\varepsilon \in (0,1)$，由于 $2\varepsilon > 0$，存在 $N$，当 $n \ge N$ 时 $|x_n - a| < 2\varepsilon \le 2\varepsilon$ 成立。
综上，选 (C)。
-->

- [ ] `WZX-CH01-014-174800` | 2026-11-30 | `#极限 #概念盲区`
  - **题干要点**：数列 $\{x_n\}$ 极限存在与子列 $\{x_{2n}\}, \{x_{2n+1}\}$ 或 $\{x_{3n}\}, \{x_{3n+1}\}$ 极限存在之间的充分/必要关系辨析，选出不正确命题。
  - **卡壳点**：容易把“所有子列极限均存在且相等”与“仅某几个子列极限存在且相等”混为一谈。
  - **正确动作**：利用“原数列收敛 $\iff$ 全体子列均收敛且极限相同”与“补集覆盖全体下标”检验正误，举反例验证不充分情形。
  - **重算记录**：待闭卷重算
<!--
答案：D
解析：
(A) 正确，原数列收敛则任意子列均收敛且极限等于 $a$。
(B) 正确，$\{2n\} \cup \{2n+1\} = \mathbb{N}^+$ 覆盖全部下标，两子列均收敛于 $a$ 则原数列收敛于 $a$。
(C) 正确，原数列收敛于 $a$，则其子列 $\{x_{3n}\}$ 与 $\{x_{3n+1}\}$ 均收敛于 $a$。
(D) 不正确，缺少 $\{x_{3n+2}\}$ 这一部分下标。反例：设 $x_{3n} = a$，$x_{3n+1} = a$，$x_{3n+2} = a + 1$，满足题设但原数列发散。
-->

- [ ] `WZX-CH01-015-174800` | 2026-11-30 | `#极限 #概念盲区`
  - **题干要点**：已知 $-\frac{\pi}{2} \le x_n \le \frac{\pi}{2}$，判断 $\lim_{n\to\infty}\cos(\sin x_n)$ 或 $\lim_{n\to\infty}\sin(\cos x_n)$ 存在时，$\lim_{n\to\infty}\sin x_n$、$\lim_{n\to\infty}\cos x_n$ 及 $\lim_{n\to\infty}x_n$ 的存在性。
  - **卡壳点**：在限定区间 $[-\frac{\pi}{2}, \frac{\pi}{2}]$ 上对 $\sin$、$\cos$ 的单调性与值域对应关系把握不准，忽略复合函数极限存在不代表内层函数极限必存在。
  - **正确动作**：先在 $[-\frac{\pi}{2}, \frac{\pi}{2}]$ 上分析内层函数的值域及外层函数的单调性/反函数关系，再判断内层与原数列极限是否存在。
  - **重算记录**：待闭卷重算
<!--
答案：C
解析：
当 $x_n \in [-\frac{\pi}{2}, \frac{\pi}{2}]$ 时，$\cos x_n \in [0, 1]$，而 $\sin u$ 在 $[0, 1]$ 上严格单调递增，存在连续反函数 $\arcsin$，因此当 $\lim_{n\to\infty}\sin(\cos x_n)$ 存在时，$\lim_{n\to\infty}\cos x_n = \arcsin\left(\lim_{n\to\infty}\sin(\cos x_n)\right)$ 必存在；但 $\cos x$ 在 $[-\frac{\pi}{2}, \frac{\pi}{2}]$ 上不单调（如 $x_n = (-1)^n\frac{\pi}{3}$ 时 $\cos x_n \equiv \frac{1}{2}$ 收敛而 $x_n$ 发散）。
-->

- [ ] `WZX-CH01-016-174800` | 2026-11-30 | `#极限 #无穷小 #概念盲区`
  - **题干要点**：当 $x \to 0$ 时，判断变量 $\frac{1}{x^2}\sin\frac{1}{x}$ 是无穷小、无穷大、有界还是无界但非无穷大。
  - **卡壳点**：容易把“无界”等同于“无穷大”，或被 $\sin\frac{1}{x}$ 的振荡行为干扰。
  - **正确动作**：区分“无穷大”与“无界”的定义（无穷大要求在去心邻域内整体趋于 $\infty$，无界只需存在趋于 $x_0$ 的点列使函数值无界），用点列构造法检验。
  - **重算记录**：待闭卷重算
<!--
答案：D
解析：
当 $x \to 0$ 时：
1. 取 $x_n = \frac{1}{2n\pi + \frac{\pi}{2}} \to 0$（$n \to \infty$），则 $\frac{1}{x_n^2}\sin\frac{1}{x_n} = (2n\pi + \frac{\pi}{2})^2 \cdot 1 \to +\infty$，故变量无界。
2. 取 $y_n = \frac{1}{2n\pi} \to 0$（$n \to \infty$），则 $\frac{1}{y_n^2}\sin\frac{1}{y_n} = (2n\pi)^2 \cdot 0 = 0$。
由于存在点列使函数值趋于 $0$，不满足无穷大的定义，故是无界的，但不是无穷大，选 (D)。
-->

- [ ] `WZX-CH01-017-174800` | 2026-11-30 | `#极限 #方法选错`
  - **题干要点**：求极限 $\lim_{n\to\infty}\frac{n^{n+1}}{(n+1)^n}\sin\frac{1}{n}$。
  - **卡壳点**：面对幂指型数列与三角因子乘积，直接硬算或拆项时未快速识别 $1^\infty$ 型结构与等价无穷小替换。
  - **正确动作**：先化简指数结构凑出 $\left(1 + \frac{1}{n}\right)^n$ 形式求幂指部分极限，再结合 $\sin\frac{1}{n} \sim \frac{1}{n}$（$n\to\infty$）合并计算。
  - **重算记录**：待闭卷重算
<!--
答案：$\frac{1}{\mathrm{e}}$
解析：
$$\lim_{n\to\infty}\frac{n^{n+1}}{(n+1)^n}\sin\frac{1}{n} = \lim_{n\to\infty} n \cdot \left(\frac{n}{n+1}\right)^n \cdot \sin\frac{1}{n}$$
当 $n \to \infty$ 时，$\left(\frac{n}{n+1}\right)^n = \frac{1}{\left(1+\frac{1}{n}\right)^n} \to \frac{1}{\mathrm{e}}$，且 $n\sin\frac{1}{n} \to 1$。
因此原式极限为 $\frac{1}{\mathrm{e}} \cdot 1 = \frac{1}{\mathrm{e}}$。
-->

- [ ] `WZX-CH01-018-174800` | 2026-11-30 | `#极限 #方法选错`
  - **题干要点**：求极限 $\lim_{x\to 0}\left(\frac{1+\mathrm{e}^x}{2}\right)^{\cot x}$。
  - **卡壳点**：处理 $1^\infty$ 型极限时，指数凑配或底数减 $1$ 变形容易出错，或忘记 $\cot x = \frac{\cos x}{\sin x}$。
  - **正确动作**：确认“底数 $\to 1$、指数 $\to \infty$”的 $1^\infty$ 型后，使用公式 $\lim [u(x)]^{v(x)} = \mathrm{e}^{\lim [u(x)-1]v(x)}$，并结合等价无穷小 $\mathrm{e}^x - 1 \sim x$、$\sin x \sim x$ 求解。
  - **重算记录**：待闭卷重算
<!--
答案：$\mathrm{e}^{\frac{1}{2}}$
解析：
当 $x \to 0$ 时，$\frac{1+\mathrm{e}^x}{2} \to 1$，$\cot x \to \infty$，为 $1^\infty$ 型。
$$\lim_{x\to 0}\left(\frac{\mathrm{e}^x - 1}{2}\right)\cot x = \lim_{x\to 0}\frac{\mathrm{e}^x - 1}{2} \cdot \frac{\cos x}{\sin x} = \lim_{x\to 0}\frac{x}{2} \cdot \frac{1}{x} = \frac{1}{2}$$
故原极限为 $\mathrm{e}^{\frac{1}{2}}$。
-->

- [ ] `WZX-CH01-019-174800` | 2026-11-30 | `#极限 #计算失误`
  - **题干要点**：求含参数 $a, b$ 的极限 $\lim_{x\to\infty}\left[\frac{x^2}{(x-a)(x+b)}\right]^x$。
  - **卡壳点**：分母展开 $(x-a)(x+b) = x^2 + (b-a)x - ab$ 后，做差求 $u(x)-1$ 时符号容易搞反（如误写成 $a-b$）。
  - **正确动作**：先将分母展开为 $x^2 + (b-a)x - ab$，再规范计算 $\frac{x^2}{x^2+(b-a)x-ab} - 1$，代入 $1^\infty$ 型指数公式化简。
  - **重算记录**：待闭卷重算
<!--
答案：C（即 $\mathrm{e}^{a-b}$）
解析：
当 $x \to \infty$ 时，底数 $\frac{x^2}{(x-a)(x+b)} \to 1$，指数 $x \to \infty$，为 $1^\infty$ 型。
$$\lim_{x\to\infty} x \left[\frac{x^2}{x^2 + (b-a)x - ab} - 1\right] = \lim_{x\to\infty} x \cdot \frac{(a-b)x + ab}{x^2 + (b-a)x - ab} = a - b$$
故原极限为 $\mathrm{e}^{a-b}$，选 (C)。
-->

- [ ] `WZX-CH01-020-174800` | 2026-11-30 | `#极限 #方法选错`
  - **题干要点**：已知 $a>0, b>0, c>0$，求极限 $\lim_{n\to\infty}\left(\frac{\sqrt[n]{a} + \sqrt[n]{b} + \sqrt[n]{c}}{3}\right)^n$。
  - **卡壳点**：看到底数为 $\frac{\sqrt[n]{a}+\sqrt[n]{b}+\sqrt[n]{c}}{3} \to 1$、指数为 $n \to \infty$，直接套 $1^\infty$ 型公式时若未把 $\sqrt[n]{a} - 1$ 转化为 $\frac{\ln a}{n}$ 容易卡住。
  - **正确动作**：利用 $\sqrt[n]{a} - 1 = \mathrm{e}^{\frac{\ln a}{n}} - 1 \sim \frac{\ln a}{n}$（$n\to\infty$）做等价替换，再套用 $1^\infty$ 型极限公式。
  - **重算记录**：待闭卷重算
<!--
答案：$(abc)^{\frac{1}{3}}$（即 $\sqrt[3]{abc}$）
解析：
当 $n \to \infty$ 时，$\sqrt[n]{a} \to 1, \sqrt[n]{b} \to 1, \sqrt[n]{c} \to 1$，底数趋于 $1$，指数为 $n \to \infty$，属于 $1^\infty$ 型。
$$\lim_{n\to\infty} n \left(\frac{\sqrt[n]{a} + \sqrt[n]{b} + \sqrt[n]{c}}{3} - 1\right) = \frac{1}{3}\lim_{n\to\infty} n \left[(\sqrt[n]{a}-1) + (\sqrt[n]{b}-1) + (\sqrt[n]{c}-1)\right] = \frac{1}{3}(\ln a + \ln b + \ln c) = \ln(abc)^{\frac{1}{3}}$$
因此原极限为 $\mathrm{e}^{\ln(abc)^{\frac{1}{3}}} = (abc)^{\frac{1}{3}}$。
-->

- [ ] `WZX-CH01-021-174800` | 2026-11-30 | `#极限 #无穷小 #方法选错`
  - **题干要点**：已知 $\lim_{x\to 0}\frac{\sqrt{1 + f(x)\sin 2x} - 1}{\mathrm{e}^{3x} - 1} = 2$，求 $\lim_{x\to 0} f(x)$。
  - **卡壳点**：分子根式内含有未知函数 $f(x)$，容易直接将 $\sqrt{1 + f(x)\sin 2x} - 1$ 等价替换为 $\frac{1}{2}f(x)\sin 2x$ 却忽略前提条件（需先确认 $f(x)\sin 2x \to 0$），或漏掉 $\sin 2x \sim 2x$ 中的系数 $2$。
  - **正确动作**：先由分母 $\mathrm{e}^{3x}-1 \sim 3x$ 和极限存在推得分子趋于 $0$，再用等价无穷小替换展开分子与分母，解出 $\lim_{x\to 0} f(x)$。
  - **重算记录**：待闭卷重算
<!--
答案：$6$
解析：
当 $x \to 0$ 时，$\mathrm{e}^{3x} - 1 \sim 3x$，原式极限存在且为 $2$，故分子 $\sqrt{1 + f(x)\sin 2x} - 1 \to 0$，从而 $f(x)\sin 2x \to 0$。
因此 $\sqrt{1 + f(x)\sin 2x} - 1 \sim \frac{1}{2}f(x)\sin 2x \sim \frac{1}{2}f(x) \cdot 2x = x f(x)$。
代入原极限：
$$\lim_{x\to 0}\frac{x f(x)}{3x} = \frac{1}{3}\lim_{x\to 0} f(x) = 2 \implies \lim_{x\to 0} f(x) = 6$$
-->

- [ ] `WZX-CH01-022-174800` | 2026-11-30 | `#极限 #泰勒/等价阶数错`
  - **题干要点**：求极限 $\lim_{x\to 0}\frac{\ln(\cos x)}{x^2}$。
  - **卡壳点**：对 $\ln(\cos x)$ 做等价替换时，容易在 $\cos x - 1 \sim -\frac{1}{2}x^2$ 处漏掉负号，或对 $\ln(1 + u) \sim u$ 的复合替换不够熟练。
  - **正确动作**：按“外层 $\ln(1+u) \sim u$（$u = \cos x - 1 \to 0$）、内层 $\cos x - 1 \sim -\frac{1}{2}x^2$”分步等价替换，注意符号与分母 $x^2$ 抵消。
  - **重算记录**：待闭卷重算
<!--
答案：$-\frac{1}{2}$
解析：
当 $x \to 0$ 时，$\cos x \to 1$，故 $\cos x - 1 \to 0$。
$$\ln(\cos x) = \ln[1 + (\cos x - 1)] \sim \cos x - 1 \sim -\frac{1}{2}x^2$$
代入原式得：
$$\lim_{x\to 0}\frac{-\frac{1}{2}x^2}{x^2} = -\frac{1}{2}$$
-->

- [ ] `WZX-CH01-023-174800` | 2026-11-30 | `#极限 #方法选错`
  - **题干要点**：求极限 $\lim_{x\to 0}\frac{\mathrm{e} - \mathrm{e}^{\cos x}}{\sqrt[3]{1+x^2} - 1}$。
  - **卡壳点**：分子提出公因子 $\mathrm{e}$ 后出现 $\mathrm{e}^{\cos x - 1} - 1$，容易在复合等价无穷小替换或根式分母 $\sqrt[3]{1+x^2}-1$ 阶数上出错。
  - **正确动作**：分子提取 $\mathrm{e}$ 化为 $\mathrm{e}(1 - \mathrm{e}^{\cos x - 1})$，利用 $\mathrm{e}^u - 1 \sim u$（$u = \cos x - 1 \to 0$）与 $\cos x - 1 \sim -\frac{1}{2}x^2$，分母用 $(1+v)^\alpha - 1 \sim \alpha v$ 替换计算。
  - **重算记录**：待闭卷重算
<!--
答案：$\frac{3}{2}\mathrm{e}$
解析：
当 $x \to 0$ 时：
分子：$\mathrm{e} - \mathrm{e}^{\cos x} = \mathrm{e}\left(1 - \mathrm{e}^{\cos x - 1}\right) \sim \mathrm{e} \cdot \left[-(\cos x - 1)\right] \sim \frac{\mathrm{e}}{2}x^2$。
分母：$\sqrt[3]{1+x^2} - 1 \sim \frac{1}{3}x^2$。
故原式极限为 $\lim_{x\to 0}\frac{\frac{\mathrm{e}}{2}x^2}{\frac{1}{3}x^2} = \frac{3}{2}\mathrm{e}$。
-->

- [ ] `WZX-CH01-024-174800` | 2026-11-30 | `#极限 #泰勒/等价阶数错`
  - **题干要点**：求极限 $\lim_{x\to 0}\frac{1}{x^3}\left[\left(\frac{2+\cos x}{3}\right)^x - 1\right]$。
  - **卡壳点**：中括号内为 $\mathrm{e}^{x\ln\frac{2+\cos x}{3}} - 1$，若直接做粗糙等价替换而未展开到 $x^3$ 阶，容易导致分子阶数不够或系数算错。
  - **正确动作**：先将幂指项改写为 $\mathrm{e}^{x\ln\left(1 - \frac{1-\cos x}{3}\right)} - 1 \sim x\ln\left(1 - \frac{1-\cos x}{3}\right)$，结合 $1 - \cos x \sim \frac{1}{2}x^2$ 与 $\ln(1+u) \sim u$ 计算。
  - **重算记录**：待闭卷重算
<!--
答案：$-\frac{1}{6}$
解析：
当 $x \to 0$ 时，$\frac{2+\cos x}{3} = 1 - \frac{1-\cos x}{3} \to 1$，故 $x\ln\frac{2+\cos x}{3} \to 0$。
$$\left(\frac{2+\cos x}{3}\right)^x - 1 = \mathrm{e}^{x\ln\left(1 - \frac{1-\cos x}{3}\right)} - 1 \sim x\ln\left(1 - \frac{1-\cos x}{3}\right) \sim x \cdot \left(-\frac{1-\cos x}{3}\right)$$
又因为 $1 - \cos x \sim \frac{1}{2}x^2$，所以：
$$\lim_{x\to 0}\frac{1}{x^3}\left(-\frac{1}{3}x \cdot \frac{1}{2}x^2\right) = -\frac{1}{6}$$
-->

- [ ] `WZX-CH01-025-174800` | 2026-11-30 | `#极限 #泰勒/等价阶数错`
  - **题干要点**：求极限 $\lim_{x\to 0}\frac{\arcsin x - \sin x}{\arctan x - \tan x}$。
  - **卡壳点**：分子与分母均为 $\frac{0}{0}$ 型且存在高阶抵消，若仅用一阶等价无穷小会得到 $0/0$ 无法得出结果。
  - **正确动作**：使用常见麦克劳林展开式（展开到 $x^3$ 项即可看清主部）分别写出分子、分母的展开式，再求极限。
  - **重算记录**：待闭卷重算
<!--
答案：$-\frac{1}{2}$
解析：
当 $x \to 0$ 时：
$\arcsin x = x + \frac{1}{6}x^3 + o(x^3)$，$\sin x = x - \frac{1}{6}x^3 + o(x^3)$，故分子 $\arcsin x - \sin x = \frac{1}{3}x^3 + o(x^3)$。
$\arctan x = x - \frac{1}{3}x^3 + o(x^3)$，$\tan x = x + \frac{1}{3}x^3 + o(x^3)$，故分母 $\arctan x - \tan x = -\frac{2}{3}x^3 + o(x^3)$。
因此：
$$\lim_{x\to 0}\frac{\frac{1}{3}x^3 + o(x^3)}{-\frac{2}{3}x^3 + o(x^3)} = -\frac{1}{2}$$
-->

- [ ] `WZX-CH01-026-174800` | 2026-11-30 | `#极限 #计算失误`
  - **题干要点**：已知 $\lim_{x\to 0}\left[\frac{1}{x} - \left(\frac{1}{x} - a\right)\mathrm{e}^x\right] = 1$，求参数 $a$。
  - **卡壳点**：通分或拆分 $\frac{1 - \mathrm{e}^x}{x} + a\mathrm{e}^x$ 时，容易在 $\frac{1-\mathrm{e}^x}{x}$ 的符号或 $a\mathrm{e}^x$ 的极限值上出错。
  - **正确动作**：将原式变形为 $\frac{1 - \mathrm{e}^x}{x} + a\mathrm{e}^x$，分别求 $x \to 0$ 时两部分的极限并令其和等于 $1$ 求解 $a$。
  - **重算记录**：待闭卷重算
<!--
答案：C（即 $a = 2$）
解析：
$$\lim_{x\to 0}\left[\frac{1}{x} - \left(\frac{1}{x} - a\right)\mathrm{e}^x\right] = \lim_{x\to 0}\left(\frac{1 - \mathrm{e}^x}{x} + a\mathrm{e}^x\right) = -1 + a$$
由已知 $-1 + a = 1$，解得 $a = 2$，选 (C)。
-->

- [ ] `WZX-CH01-027-174800` | 2026-11-30 | `#极限 #方法选错`
  - **题干要点**：已知实数 $a, b$ 满足 $\lim_{x\to +\infty}\left[(ax + b)\mathrm{e}^{\frac{1}{x}} - x\right] = 2$，求 $a, b$。
  - **卡壳点**：自变量为 $x \to +\infty$，若未换元令 $t = \frac{1}{x} \to 0^+$ 或展开 $\mathrm{e}^{\frac{1}{x}}$ 阶数不足，容易导致极限不存在或系数列方程遗漏。
  - **正确动作**：令 $t = \frac{1}{x} \to 0^+$（或直接用 $\mathrm{e}^{\frac{1}{x}} = 1 + \frac{1}{x} + \frac{1}{2x^2} + o\left(\frac{1}{x^2}\right)$ 展开），根据极限存在且有限确定 $a, b$。
  - **重算记录**：待闭卷重算
<!--
答案：$a = 1, b = 1$
解析：
当 $x \to +\infty$ 时，$\mathrm{e}^{\frac{1}{x}} = 1 + \frac{1}{x} + \frac{1}{2x^2} + o\left(\frac{1}{x^2}\right)$。
代入原式：
$$(ax + b)\left(1 + \frac{1}{x} + \frac{1}{2x^2} + o\left(\frac{1}{x^2}\right)\right) - x = (a - 1)x + (a + b) + \frac{\frac{a}{2} + b}{x} + o\left(\frac{1}{x}\right)$$
要使 $x \to +\infty$ 时极限存在且有限（为 $2$），需 $a - 1 = 0 \implies a = 1$，且 $a + b = 2 \implies b = 1$。
-->

- [ ] `WZX-CH01-028-174800` | 2026-11-30 | `#极限 #条件漏看`
  - **题干要点**：已知 $\lim_{x\to 0}\frac{\sin x}{\mathrm{e}^x - a}(\cos x - b) = 5$，求参数 $a, b$。
  - **卡壳点**：分母 $\mathrm{e}^x - a$ 在 $x \to 0$ 时趋于 $1 - a$，容易忽略“分母趋于 $0$ 是分子必趋于 $0$ 的前提”这一隐含条件，导致先算 $b$ 还是先算 $a$ 思路混乱。
  - **正确动作**：先看 $x \to 0$ 时分子 $\sin x(\cos x - b) \to 0$，再结合极限非零（为 $5$）分析分母 $\mathrm{e}^x - a$ 必须趋于 $0$ 从而定出 $a$，最后反解 $b$。
  - **重算记录**：待闭卷重算
<!--
答案：$a = 1, b = -4$
解析：
当 $x \to 0$ 时，分子 $\sin x(\cos x - b) \to 0$。
因为极限存在且不为 $0$（等于 $5$），所以分母 $\mathrm{e}^x - a$ 必趋于 $0$，即 $1 - a = 0 \implies a = 1$。
将 $a = 1$ 代入原式：
$$\lim_{x\to 0}\frac{\sin x}{\mathrm{e}^x - 1}(\cos x - b) = \lim_{x\to 0}\frac{x}{x}(1 - b) = 1 - b = 5 \implies b = -4$$
-->

- [ ] `WZX-CH01-029-174800` | 2026-11-30 | `#极限 #计算失误`
  - **题干要点**：求极限 $\lim_{x\to -\infty}\frac{\sqrt{4x^2 + x - 1} + x + 1}{\sqrt{x^2 + \sin x}}$。
  - **卡壳点**：当 $x \to -\infty$ 时，$\sqrt{x^2 + \cdots} \sim |x| = -x$，容易把 $\sqrt{4x^2 + x - 1}$ 误写成 $2x$ 而不是 $-2x$，导致正负号算错。
  - **正确动作**：紧盯 $x \to -\infty$，提出 $-x$（即 $\sqrt{x^2} = -x$）后再化简分子与分母，避免根号直接去平方项时丢负号。
  - **重算记录**：待闭卷重算
<!--
答案：$1$
解析：
当 $x \to -\infty$ 时，$x < 0$，提取 $-x$：
$\sqrt{4x^2 + x - 1} = -x\sqrt{4 + \frac{1}{x} - \frac{1}{x^2}}$，$\sqrt{x^2 + \sin x} = -x\sqrt{1 + \frac{\sin x}{x^2}}$。
分子分母同除以 $-x$：
$$\lim_{x\to -\infty}\frac{-\sqrt{4 + \frac{1}{x} - \frac{1}{x^2}} - 1 - \frac{1}{x}}{\sqrt{1 + \frac{\sin x}{x^2}}} = \frac{-2 - 1}{1} = -3 \quad (\text{注：分子中 }+x+1\text{ 除以 }-x\text{ 为 }-1-\frac{1}{x}\text{，故分子极限为 }-2-1=-3\text{，分母为 }1\text{，结果为 }-3)$$
-->