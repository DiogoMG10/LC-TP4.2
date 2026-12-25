# /// script
# dependencies = ["marimo", "pysmt", "z3-solver"]
# requires-python = ">=3.14"
# ///

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium")

with app.setup:
    import marimo as mo


@app.cell(hide_code=True)
def _():
    # [LLM] Alínea 1 — formulação e representação gráfica.
    mo.Html(r"""
    <section>
    <h1>Sincronização de relógios numa rede de sensores</h1>
    <p>O mestre difunde o tempo de referência T, que avança à taxa 1, a cada P unidades de tempo. Os sensores corrigem os relógios quando recebem a mensagem. Pretendemos saber se, enquanto ambos estão em SINC, a diferença entre as suas leituras se mantém dentro de uma tolerância δ.</p>
    <h2>1. Autómatos híbridos e composição</h2>
    <p>Usamos P = 10, ρ = 0,01, d<sub>min</sub> = 0,1, d<sub>max</sub> = 0,5 e K = 3. Inicialmente, todos os relógios, desvios e contadores valem zero. A seta de entrada indica o modo inicial.</p>
    <p>Em cada modo indicamos o <i>flow</i> e as restrições de permanência. Nas setas, cada <i>jump</i> tem um evento, uma eventual guarda entre parênteses retos e as atualizações após a barra. Os saltos são instantâneos. Cada variável omitida conserva o seu valor.</p>
    </section>
    """)
    return


@app.cell(hide_code=True)
def _():
    # [LLM] Alínea 1 — formulação e representação gráfica.
    mo.Html(r"""
    <section><h3>1.1. Mestre</h3><p>O único modo mede em x o tempo desde o último envio. Ao atingir P, o tempo só pode voltar a avançar depois do envio.</p><svg xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Autómato do mestre" viewBox="0 0 760 157" style="width:100%;display:block;background:white;break-inside:avoid">
    <defs><marker id="seta-mestre" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" fill="#204766"/></marker></defs>
    <g text-anchor="middle" font-family="DejaVu Sans, sans-serif" font-size="17" fill="#133650">
    <rect x="290" y="74" width="180" height="74" rx="18" fill="#e6f5f2" stroke="#087467" stroke-width="2"/>
    <text x="380" y="103" font-weight="bold">MESTRE</text><text x="380" y="129">ẋ = 1,   x ≤ P</text>
    <path fill="none" stroke="#204766" stroke-width="2" marker-end="url(#seta-mestre)" d="M207 111H290"/><text x="238" y="99">x = 0</text>
    <path fill="none" stroke="#204766" stroke-width="2" marker-end="url(#seta-mestre)" d="M325 74V57Q325 40 342 40H418Q435 40 435 57V74"/>
    <text x="380" y="26">envia [x = P] / x := 0</text>
    </g></svg></section>
    """)
    return


@app.cell(hide_code=True)
def _():
    # [LLM] Alínea 1 — formulação e representação gráfica.
    mo.Html(r"""
    <section><h3>1.2. Canal</h3><p>O temporizador y fica parado em LIVRE. Em TRÂNSITO mede a idade da mensagem. A guarda da entrega e o invariante do modo delimitam o atraso admissível.</p><svg xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Autómato do canal" viewBox="0 0 760 180" style="width:100%;display:block;background:white;break-inside:avoid">
    <defs><marker id="seta-canal" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" fill="#204766"/></marker></defs>
    <g text-anchor="middle" font-family="DejaVu Sans, sans-serif" font-size="17" fill="#133650">
    <rect x="81" y="47" width="156" height="74" rx="18" fill="#e6f5f2" stroke="#087467" stroke-width="2"/>
    <text x="159" y="76" font-weight="bold">LIVRE</text><text x="159" y="102">ẏ = 0</text><rect x="522" y="47" width="212" height="74" rx="18" fill="#e6f5f2" stroke="#087467" stroke-width="2"/>
    <text x="628" y="76" font-weight="bold">TRÂNSITO</text><text x="628" y="102">ẏ = 1,   y ≤ d_max</text>
    <path fill="none" stroke="#204766" stroke-width="2" marker-end="url(#seta-canal)" d="M12 84H81"/><text x="41" y="70">y = 0</text>
    <path fill="none" stroke="#204766" stroke-width="2" marker-end="url(#seta-canal)" d="M237 66H522"/><text x="380" y="50">envia / y := 0</text>
    <path fill="none" stroke="#204766" stroke-width="2" marker-end="url(#seta-canal)" d="M522 104H237"/><text x="380" y="133">entrega [y ≥ d_min]</text>
    </g></svg></section>
    """)
    return


@app.cell(hide_code=True)
def _():
    # [LLM] Alínea 1 — formulação e representação gráfica.
    mo.Html(r"""
    <section><h3>1.3. Sensor genérico, i ∈ {1, 2}</h3>
    <p>Cada instância tem modo próprio, contador inteiro fᵢ ≥ 0 e desvio real eᵢ = cᵢ − T. Em ambos os modos, <b>−ρ ≤ ėᵢ ≤ ρ</b> e fᵢ permanece constante durante a passagem do tempo. Como c₁ − c₂ = e₁ − e₂, a mudança de variáveis preserva a comparação dos relógios.</p>
    <p>Todas as setas entre modos e todos os ciclos têm o rótulo <b>entrega</b>. R e L distinguem os dois resultados locais desse mesmo evento.</p><svg xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Autómato do sensor" viewBox="0 0 760 260" style="width:100%;display:block;background:white;break-inside:avoid">
    <defs><marker id="seta-sensor" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" fill="#204766"/></marker></defs>
    <g text-anchor="middle" font-family="DejaVu Sans, sans-serif" font-size="17" fill="#133650">
    <rect x="75" y="99" width="180" height="74" rx="18" fill="#e6f5f2" stroke="#087467" stroke-width="2"/>
    <text x="165" y="128" font-weight="bold">SINC</text><text x="165" y="154">0 ≤ fᵢ < K</text><rect x="512" y="99" width="180" height="74" rx="18" fill="#e6f5f2" stroke="#087467" stroke-width="2"/>
    <text x="602" y="128" font-weight="bold">DESSINC</text><text x="602" y="154">fᵢ ≥ K</text>
    <path fill="none" stroke="#204766" stroke-width="2" marker-end="url(#seta-sensor)" d="M10 136H75"/>
    <path fill="none" stroke="#204766" stroke-width="2" marker-end="url(#seta-sensor)" d="M115 99V76Q115 55 136 55H194Q215 55 215 76V99"/>
    <text x="165" y="39">L [fᵢ + 1 &lt; K]</text>
    <path fill="none" stroke="#204766" stroke-width="2" marker-end="url(#seta-sensor)" d="M552 99V76Q552 55 573 55H631Q652 55 652 76V99"/>
    <text x="602" y="39">L</text>
    <path fill="none" stroke="#204766" stroke-width="2" marker-end="url(#seta-sensor)" d="M255 118H512"/><text x="384" y="103">L [fᵢ + 1 = K]</text>
    <path fill="none" stroke="#204766" stroke-width="2" marker-end="url(#seta-sensor)" d="M512 155H255"/><text x="384" y="180">R</text>
    <path fill="none" stroke="#204766" stroke-width="2" marker-end="url(#seta-sensor)" d="M215 173V198Q215 216 197 216H133Q115 216 115 198V173"/>
    <text x="165" y="242">R</text>
    </g></svg>
    <p><b>R · Recebe.</b> eᵢ′ = d<sub>min</sub> − y e fᵢ′ = 0. O sensor passa a SINC. Usa-se y antes do salto, pois o carimbo é T − y e a correção acrescenta d<sub>min</sub>.</p>
    <p><b>L · Perde.</b> eᵢ′ = eᵢ e fᵢ′ = fᵢ + 1. A terceira perda leva de 2 para 3 e suspende a recolha. Perdas posteriores continuam a incrementar o contador em DESSINC até uma receção.</p></section>
    """)
    return


@app.cell(hide_code=True)
def _():
    # [LLM] Alínea 1 — formulação e representação gráfica.
    mo.Html(r"""
    <section><h3>1.4. Composição paralela por rótulos</h3>
    <p><b>H = Mestre ∥ Canal ∥ Sensor₁ ∥ Sensor₂.</b> Para cada rótulo a, seja A(a) o conjunto dos participantes. Se Xⱼ reúne o modo e as variáveis locais de j, o passo global satisfaz</p>
    <div style="text-align:center;font-size:1.08em">Jₐ = (⋀<sub>j ∈ A(a)</sub> Jⱼ,ₐ) ∧ (⋀<sub>j ∉ A(a)</sub> Xⱼ′ = Xⱼ).</div>
    <p>Cada passo escolhe um só rótulo. Todas as relações locais participantes têm de ser satisfeitas em simultâneo.</p>
    <ul>
    <li><b>envia</b> sincroniza mestre e canal. Ambos reiniciam os respetivos temporizadores. Os sensores preservam modo, desvio e contador.</li>
    <li><b>entrega</b> sincroniza canal e sensores. O canal fornece o mesmo atraso y às duas instâncias. Cada uma escolhe R ou L, permitindo RR, RL, LR e LL. O mestre mantém x.</li>
    <li><b>tempo(τ)</b> faz avançar os quatro componentes pela mesma duração τ &gt; 0, respeitando os <i>flows</i> e invariantes durante todo o intervalo. Os modos não mudam e as derivas são independentes.</li>
    </ul>
    <small>Fontes · Enunciado do TP4, exercício 2, e Capítulo 5 — Sistemas Híbridos. Formulação e diagramas elaborados com auxílio de LLM.</small></section>
    """)
    return


@app.cell(hide_code=True)
def _():
    # [LLM] Alínea 2 — formulação do sistema de transição.
    mo.md(r"""
    ## 2. Codificação como FOTS (R1)

    Representamos o sistema por $S=\langle\mathsf X,\mathsf I,\mathsf T\rangle$
    em pySMT, usando Z3 para resolver as fórmulas.

    | Tipo | Variáveis de estado | Significado |
    |---|---|---|
    | Real | $x,y,e_1,e_2$ | Temporizadores e desvios dos sensores |
    | Inteiro | $f_1,f_2$ | Contadores de perdas, sem saturação |
    | Booleano | $q,s_1,s_2$ | TRÂNSITO e SINC quando verdadeiros |
    | Inteiro | $a$ | Rótulo do passo que conduziu ao estado |
    | Real | $\tau$ | Duração desse passo |
    | Booleano | $r_1,r_2$ | Receções nesse passo |

    Os identificadores de $a$ são 0 (início), 1 (envia), 2 (entrega)
    e 3 (tempo). O rótulo, a duração e as escolhas são informação
    global associada ao estado de destino. Em passos discretos $\tau'=0$;
    fora das entregas, $r_1'=r_2'=\bot$ (sem significado de perda).
    Nas entregas, cada escolha é livre e verdadeira significa receção.

    Inicialmente os temporizadores, desvios e contadores são nulos,
    $q=\bot$, $s_1=s_2=\top$, $a=0$, $\tau=0$ e $r_1=r_2=\bot$.

    Definimos o domínio dos estados físicos por

    $$
    D(\mathsf X) \equiv
    0\le x\le P\land y\ge 0\land(q\Rightarrow y\le d_{max})
    \land\bigwedge_{i=1}^{2}
    (f_i\ge0\land(s_i\leftrightarrow f_i<K)).
    $$

    Nos passos temporais, $\tau'>0$, $x'=x+\tau'$ e
    $y'=y+\tau'$ em TRÂNSITO, ou $y'=y$ em LIVRE.
    Os modos e contadores mantêm-se e cada desvio evolui segundo

    $$
    e_i-\rho\tau'\le e_i'\le e_i+\rho\tau'.
    $$

    Os invariantes temporais são garantidos pelo domínio antes e depois
    do passo. Como os temporizadores ativos evoluem monotonamente, isso
    garante também os limites em todos os instantes intermédios.
    O desvio não tem limite de modo.

    Para cada rótulo, a composição conjuga as relações locais dos
    participantes e igualdades de preservação para os restantes.
    A pertença de cada variável a um componente é declarada separadamente do
    alfabeto, pois o sensor lê $y$ sem possuir o temporizador do canal.
    As escolhas e a duração são reguladas globalmente por $M$:

    $$
    \mathsf T = D(\mathsf X)\land D(\mathsf X')\land M
      \land \bigvee_{\ell\in\{1,2,3\}}
        (a'=\ell\land J_\ell).
    $$

    Utilizamos aritmética inteira e real linear, combinada com lógica
    booleana. Todas as constantes temporais são racionais exatas.
    """)
    return


@app.cell
def _():
    # [LLM] Tipos, símbolos e constantes exatas.
    from fractions import Fraction
    from pysmt.shortcuts import (
        And, Or, Not, Implies, Iff, Ite, Equals, EqualsOrIff,
        Symbol, Real, Int, Bool, Plus, Minus, Times, LE, LT, GE, GT,
        Solver,
    )
    from pysmt.typing import REAL, INT, BOOL

    rotulos = {"inicio": 0, "envia": 1, "entrega": 2, "tempo": 3}

    def racional(valor):
        return Real(Fraction(str(valor)))

    def estado(k):
        """Devolve a cópia X_k do vetor de estado."""
        tipos = {
            "x": REAL, "y": REAL, "q": BOOL,
            "e1": REAL, "e2": REAL, "f1": INT, "f2": INT,
            "s1": BOOL, "s2": BOOL,
            "a": INT, "tau": REAL, "r1": BOOL, "r2": BOOL,
        }
        return {v: Symbol(f"{v}_{k}", tipo) for v, tipo in tipos.items()}

    def preserva(X, Xp, variaveis):
        return And([EqualsOrIff(Xp[v], X[v]) for v in variaveis])

    return (
        And, Bool, Equals, EqualsOrIff, Fraction, GE, GT, Iff,
        Implies, Int, Ite, LE, LT, Minus, Not, Or, Plus, Solver,
        Times, estado, preserva, racional, rotulos,
    )


@app.cell
def _(And, Equals, GE, Iff, Int, Ite, LE, LT, Minus, Not,
      Or, Plus, Times, preserva, racional):
    # [LLM] Relações locais por rótulo.

    def mestre(X, Xp, parametros):
        P = racional(parametros["P"])
        return {
            "envia": And(Equals(X["x"], P), Equals(Xp["x"], racional(0))),
            "tempo": And(
                Equals(Xp["x"], Plus(X["x"], Xp["tau"])),
                LE(Xp["x"], P),
            ),
        }

    def canal(X, Xp, parametros):
        d_min = racional(parametros["d_min"])
        d_max = racional(parametros["d_max"])
        return {
            "envia": And(Not(X["q"]), Xp["q"], Equals(Xp["y"], racional(0))),
            "entrega": And(
                X["q"], GE(X["y"], d_min), LE(X["y"], d_max),
                Not(Xp["q"]), preserva(X, Xp, ("y",)),
            ),
            "tempo": And(
                preserva(X, Xp, ("q",)),
                Equals(Xp["y"], Ite(X["q"], Plus(X["y"], Xp["tau"]), X["y"])),
                Or(Not(X["q"]), LE(Xp["y"], d_max)),
            ),
        }

    def sensor(i, X, Xp, parametros):
        e, f, s, r = (f"{v}{i}" for v in ("e", "f", "s", "r"))
        K = Int(parametros["K"])
        deriva = Times(racional(parametros["rho"]), Xp["tau"])
        perdas = Plus(X[f], Int(1))
        recebe = And(
            Xp[r], Equals(Xp[e], Minus(racional(parametros["d_min"]), X["y"])),
            Equals(Xp[f], Int(0)), Xp[s],
        )
        perde = And(
            Not(Xp[r]), preserva(X, Xp, (e,)), Equals(Xp[f], perdas),
            Iff(Xp[s], LT(perdas, K)),
        )
        return {
            "entrega": Or(recebe, perde),
            "tempo": And(
                preserva(X, Xp, (s, f)),
                GE(Xp[e], Minus(X[e], deriva)),
                LE(Xp[e], Plus(X[e], deriva)),
            ),
        }

    return canal, mestre, sensor


@app.cell
def _(And, Equals, Fraction, GE, GT, Iff, Implies, Int, LE, LT,
      Not, Or, canal, estado, mestre, preserva, racional, rotulos, sensor):
    # [LLM] Composição genérica e construção parametrizada do FOTS.

    def compoe(componentes, X, Xp):
        """Cada componente fornece (variáveis próprias, relações locais)."""
        alfabeto = sorted({a for _, relacoes in componentes for a in relacoes})
        alternativas = []
        for a in alfabeto:
            locais = [
                relacoes[a] if a in relacoes else preserva(X, Xp, variaveis)
                for variaveis, relacoes in componentes
            ]
            alternativas.append(And(Equals(Xp["a"], Int(rotulos[a])), And(locais)))
        return Or(alternativas)

    def cria_sistema(P=10, rho="0.01", d_min="0.1", d_max="0.5", K=3):
        parametros = {
            "P": Fraction(str(P)), "rho": Fraction(str(rho)),
            "d_min": Fraction(str(d_min)), "d_max": Fraction(str(d_max)),
            "K": K,
        }
        if not (isinstance(K, int) and not isinstance(K, bool) and K > 0):
            raise ValueError("K tem de ser um inteiro positivo.")
        if not (parametros["P"] > 0 and 0 <= parametros["rho"] < 1
                and 0 <= parametros["d_min"] <= parametros["d_max"]):
            raise ValueError("Parâmetros temporais ou de deriva inválidos.")

        X, Xp = estado(0), estado(1)

        def dominio(U):
            condicoes = [
                GE(U["x"], racional(0)), LE(U["x"], racional(parametros["P"])),
                GE(U["y"], racional(0)),
                Implies(U["q"], LE(U["y"], racional(parametros["d_max"]))),
            ]
            for i in (1, 2):
                f, s = U[f"f{i}"], U[f"s{i}"]
                condicoes.extend([GE(f, Int(0)), Iff(s, LT(f, Int(K)))])
            return And(condicoes)

        componentes = [
            (("x",), mestre(X, Xp, parametros)),
            (("q", "y"), canal(X, Xp, parametros)),
            *[(tuple(f"{v}{i}" for v in ("e", "f", "s")),
               sensor(i, X, Xp, parametros)) for i in (1, 2)],
        ]

        I = And([
            Equals(X[v], racional(0)) for v in ("x", "y", "e1", "e2", "tau")
        ] + [
            Equals(X[v], Int(0)) for v in ("f1", "f2", "a")
        ] + [Not(X["q"]), X["s1"], X["s2"], Not(X["r1"]), Not(X["r2"])])

        tempo = Equals(Xp["a"], Int(rotulos["tempo"]))
        entrega = Equals(Xp["a"], Int(rotulos["entrega"]))
        metadados = And(
            Implies(tempo, GT(Xp["tau"], racional(0))),
            Implies(Not(tempo), Equals(Xp["tau"], racional(0))),
            Implies(Not(entrega), And(Not(Xp["r1"]), Not(Xp["r2"]))),
        )
        T = And(dominio(X), dominio(Xp), metadados, compoe(componentes, X, Xp))

        def inicial(k=0):
            U = estado(k)
            return I.substitute({X[v]: U[v] for v in X})

        def passo(k):
            U, Up = estado(k), estado(k + 1)
            substituicoes = {X[v]: U[v] for v in X}
            substituicoes.update({Xp[v]: Up[v] for v in Xp})
            return T.substitute(substituicoes)

        return {
            "X": X, "Xp": Xp, "I": I, "T": T,
            "estado": estado, "inicial": inicial, "passo": passo,
            "parametros": parametros, "dominio": dominio,
        }

    S = cria_sistema(P=10)
    return S, compoe, cria_sistema


@app.cell(hide_code=True)
def _():
    # [LLM] Documentação da interface e dos testes.
    mo.md(r"""
    As funções pedidas em R1 são `mestre`, `canal`, `sensor`,
    `compoe` e `cria_sistema`. O resultado de `cria_sistema(P)`
    disponibiliza `X`, `I` e `T`, além de `Xp` e de
    `estado(k)`, `inicial(k)` e `passo(k)` para instanciar as
    fórmulas sobre cópias indexadas. Em particular, `passo(k)`
    representa a relação entre os estados $\mathsf X_k$ e $\mathsf X_{k+1}$.

    Os testes seguintes usam os parâmetros originais e confrontam a relação global com transições
    concretas derivadas dos autómatos. Verificamos a existência de
    sucessores esperados e, quando a atualização física é determinística,
    a impossibilidade de um sucessor com valores físicos diferentes.
    São testes locais de uma transição; alguns estados de origem são
    escolhidos diretamente para testar guardas e não se afirma que sejam
    alcançáveis a partir do estado inicial. Nas linhas SAT / UNSAT,
    a primeira consulta confirma o efeito esperado e a segunda exclui
    qualquer efeito físico diferente.
    """)
    return


@app.cell
def _(And, Bool, EqualsOrIff, Int, Not, S, Solver, cria_sistema, mo, racional, rotulos):
    # [LLM] Testes dirigidos do FOTS, com estados e efeitos esperados.
    def testar_fots(S):
        X, Xp = S["X"], S["Xp"]
        resultados = []
        consultas = 0

        def fixa(U, valores):
            def constante(v, valor):
                tipo = U[v].symbol_type()
                if tipo.is_bool_type():
                    return Bool(valor)
                if tipo.is_int_type():
                    return Int(valor)
                return racional(valor)
            return And([EqualsOrIff(U[v], constante(v, val))
                        for v, val in valores.items()])

        def verifica(nome, formula, esperado):
            nonlocal consultas
            consultas += 1
            with Solver(name="z3") as solver:
                solver.add_assertion(formula)
                obtido = solver.solve()
            assert obtido == esperado, f"Falhou: {nome}"
            resultados.append((nome, "SAT" if esperado else "UNSAT", "OK"))

        def fisico(**mudancas):
            return dict(x=0, y=0, q=False, e1=0, e2=0,
                        f1=0, f2=0, s1=True, s2=True) | mudancas

        def relacao(origem, evento, tau=0, r1=False, r2=False):
            return And(S["T"], fixa(X, origem), fixa(Xp, dict(
                a=rotulos[evento], tau=tau, r1=r1, r2=r2,
            )))

        def efeito(nome, rel, destino, unico=True):
            alvo = fixa(Xp, destino)
            verifica(nome, And(rel, alvo), True)
            if unico:
                verifica(nome + " — efeito diferente", And(rel, Not(alvo)), False)
                resultados[-2:] = [(nome, "SAT / UNSAT", "OK")]

        inicial = fisico() | dict(a=0, tau=0, r1=False, r2=False)
        verifica("Estado inicial", And(S["I"], fixa(X, inicial)), True)
        verifica("Outro estado inicial", And(S["I"], Not(fixa(X, inicial))), False)

        livre = fisico(x=10, y="0.4", e1="0.2", e2="-0.1", f2=2)
        efeito("Envio no limite", relacao(livre, "envia"),
               livre | dict(x=0, y=0, q=True))
        verifica("Envio prematuro", relacao(livre | dict(x="9.9"), "envia"), False)
        verifica("Envio com canal ocupado", relacao(livre | dict(q=True), "envia"), False)
        verifica("Tempo além do período", relacao(livre, "tempo", tau="0.01"), False)

        transito = fisico(x="0.1", y="0.1", q=True, e1="0.15", e2="-0.2", f1=2)
        verifica("Entrega prematura", relacao(transito | dict(x="0.09", y="0.09"),
                                               "entrega"), False)
        verifica("Entrega em LIVRE", relacao(transito | dict(q=False), "entrega"), False)
        verifica("Tempo além do atraso máximo",
                 relacao(transito, "tempo", tau="0.41"), False)
        verifica("Tempo nulo", relacao(transito, "tempo"), False)

        # As quatro combinações cobrem ambos os extremos do atraso.
        for r1, r2, atraso, correcao in (
            (True, True, "0.1", 0), (True, False, "0.5", "-0.4"),
            (False, True, "0.5", "-0.4"), (False, False, "0.1", 0),
        ):
            origem = transito | dict(x=atraso, y=atraso)
            destino = origem | dict(
                q=False, e1=correcao if r1 else origem["e1"],
                e2=correcao if r2 else origem["e2"],
                f1=0 if r1 else 3, s1=r1, f2=0 if r2 else 1,
            )
            nome = "Entrega " + ("R" if r1 else "L") + ("R" if r2 else "L")
            efeito(nome, relacao(origem, "entrega", r1=r1, r2=r2), destino)

        segunda = transito | dict(f1=1)
        efeito("Segunda perda mantém SINC", relacao(segunda, "entrega", r2=True),
               segunda | dict(q=False, f1=2, e2=0))
        dessinc = transito | dict(f1=3, s1=False)
        efeito("Quarta perda sem saturação", relacao(dessinc, "entrega", r2=True),
               dessinc | dict(q=False, f1=4, e2=0))
        efeito("Recuperação após receção",
               relacao(dessinc, "entrega", r1=True, r2=True),
               dessinc | dict(q=False, f1=0, s1=True, e1=0, e2=0))

        # Evolução contínua: extremos independentes da deriva.
        rel = relacao(transito, "tempo", tau="0.4")
        fixos = transito | dict(x="0.5", y="0.5")
        del fixos["e1"], fixos["e2"]
        verifica("Tempo em TRÂNSITO e derivas extremas",
                 And(rel, fixa(Xp, fixos | dict(e1="0.154", e2="-0.204"))), True)
        verifica("Alteração indevida durante o tempo",
                 And(rel, Not(fixa(Xp, fixos))), False)
        verifica("Deriva fora do intervalo", And(rel, fixa(Xp, {"e1": "0.155"})), False)

        rel_livre = relacao(fisico(y="0.4"), "tempo", tau=1)
        verifica("Tempo em LIVRE", And(rel_livre, fixa(Xp, {"x": 1, "y": "0.4"})), True)
        verifica("Temporizador LIVRE alterado",
                 And(rel_livre, Not(fixa(Xp, {"y": "0.4"}))), False)

        # As fórmulas indexadas têm de usar apenas os estados pretendidos.
        assert S["passo"](0) == S["T"]
        assert S["inicial"](2).get_free_variables() == set(S["estado"](2).values())
        assert S["passo"](2).get_free_variables() == (
            set(S["estado"](2).values()) - {S["estado"](2)[v]
                                             for v in ("a", "tau", "r1", "r2")}
            | set(S["estado"](3).values())
        )
        # Verificação pontual de parametrização, sem procurar contraexemplos.
        S8 = cria_sistema(P=8)
        verifica("P = 8: envio em x = 7 proibido",
                 And(S8["T"], fixa(S8["X"], fisico(x=7)),
                     fixa(S8["Xp"], {"a": rotulos["envia"]})), False)
        verifica("P = 8: envio em x = 8 permitido",
                 And(S8["T"], fixa(S8["X"], fisico(x=8)),
                     fixa(S8["Xp"], {"a": rotulos["envia"]})), True)
        return resultados, consultas

    resultados_r1, consultas_r1 = testar_fots(S)
    mo.vstack([
        mo.md(f"**Validação de R1 — {consultas_r1} consultas ao solver concluídas.**"),
        mo.ui.table([{"Teste": n, "Esperado e obtido": e, "Validação": v}
                     for n, e, v in resultados_r1], pagination=False,
                    selection=None),
    ])
    return consultas_r1, resultados_r1, testar_fots


if __name__ == "__main__":
    app.run()