# /// script
# dependencies = ["marimo", "pysmt", "z3-solver"]
# requires-python = ">=3.14"
# ///

import marimo

__generated_with = "0.25.0"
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


if __name__ == "__main__":
    app.run()
