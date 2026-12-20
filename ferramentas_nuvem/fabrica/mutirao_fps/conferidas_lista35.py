def raw(o,motivo,**kw):
    c=_carrega(L); e=c.get(o,{}); e.update(kw); e["motivo"]=motivo; c[o]=e; _grava(L,c)
FG=R+'/ferramentas_nuvem/fabrica/mutirao_fps/figuras/'
# ---- P13607 (FPS Outros Cursos 2017.1 - Grupo I)
ok("P13607-Q001",motivo="'recém-médicos' é hífen da própria palavra; conferido na página")
raw("P13607-Q016","lista 1) a 5) com itens na mesma linha: separados como na página; figura solta depois da alternativa E descartada (é de outra seção)",statement_sub=[[r"do tempo\. 2\) um","do tempo.\n\n2) um"],[r"juventude\. 5\) o","juventude.\n\n5) o"]])
ok("P13607-Q019-ING",motivo="'vaccine-preventable' é hífen da própria palavra; conferido na página")
full(L,"P13607-Q022","Foram injetadas 20 gramas de medicamento em uma pessoa. É sabido que, a cada período de 6 horas, metade da quantidade do medicamento é eliminada naturalmente pelo organismo. Qual a quantidade de medicamento presente no organismo, 3 horas depois da aplicação? Dado: use a aproximação \\(\\sqrt{2} \\approx 1{,}4\\).",
     motivo="a raiz quadrada e o sinal de aproximação (√2 ≈ 1,4) eram figurinhas e viraram '2 »': lidos na página e escritos em KaTeX (20 ÷ √2 ≈ 14 g)")
ok("P13607-Q025",motivo="tabela (2008 a 2013) e gráfico de barras conferidos na página")
raw("P13607-Q027","o sinal ≈ (π ≈ 3,14) saiu como '»': lido na página",statement_sub=[[r"π » 3,14","π ≈ 3,14"]])
full(L,"P13607-Q032","Uma pessoa sobe um lance de escada e chega cansada no ponto mais alto. Denotando por W<sub>P</sub> o trabalho realizado pela força peso da pessoa e por ΔE<sub>p</sub> a variação da energia potencial gravitacional associada a esta força peso, no percurso do ponto mais baixo ao ponto mais alto da escada, é possível afirmar que:",
     alts=["W<sub>P</sub> = ΔE<sub>p</sub> > 0","W<sub>P</sub> = ΔE<sub>p</sub> < 0","W<sub>P</sub> = −ΔE<sub>p</sub> > 0","W<sub>P</sub> = −ΔE<sub>p</sub> < 0","W<sub>P</sub> = ΔE<sub>p</sub> = 0"],
     motivo="o símbolo Δ (variação) não aparece desenhado no PDF, só um espaço em branco antes de E_p; como o enunciado diz 'a variação da energia potencial', foi escrito ΔE_p no enunciado e nas 5 alternativas (a alternativa C/D traz o sinal −): relido na página")
ok("P13607-Q034",motivo="conferido na página (L = 36 cm, f = 2,5 GHz, c = 3·10⁸ m/s)")
raw("P13607-Q035","o símbolo ° de 'J/(g·°C)' e de 'ΔT = 4,0 °C' saiu como código (cid:176): lido na página",statement_sub=[[r"é\n\n\(cid:176\)\n\nc = 2,0 J/\(g· C\)","é c = 2,0 J/(g·°C)"],[r"4,0 \(cid:176\) C","4,0 °C"]])
full(L,"P13607-Q036","O índice de refração do humor aquoso do olho humano é igual a 1,34. A figura a seguir mostra um raio de luz passando do ar (meio 1 com índice de refração igual a 1) para um meio 2, com índice de refração igual ao do humor aquoso do olho humano. Se sen(θ<sub>1</sub>) = 0,67, pode-se afirmar que sen(θ<sub>2</sub>) vale:\n\n{{img:1}}",
     alts=["0","1/2","\\(\\sqrt{2}/2\\)","\\(\\sqrt{3}/2\\)","1"],remove=[2,3],
     motivo="os índices 1 e 2 de θ e as alternativas C e D (√2/2 e √3/2, imagens soltas) foram relidos na página e transcritos (sen θ₂ = 0,67 ÷ 1,34 = 1/2)")
raw("P13607-Q037","figura refeita: as placas (+ e −) são desenho vetorial que o extrator não pegou; recortada da página 11 com a partícula, E, g e o ângulo de 45°; sinais '+ − + −' soltos tirados do enunciado",
    statement_sub=[[r"\{\{img:1\}\}\n\n(?:[_+]\s*)+\Z","{{imgx:1}}"]],remove_imagens=[1],imagens_extra=[FG+"P13607_Q037_figura.png"])
full(L,"P13607-Q038","Do ponto de vista elétrico, uma pessoa pode ser considerada, de maneira aproximada, como tendo uma resistência elétrica de 500 Ω em cada membro do corpo, e uma resistência de 250 Ω no tronco, como indicado na figura a seguir. Caso uma pessoa desavisada toque diretamente, <u>com uma mão,</u> no condutor fase da rede elétrica (220 V), ela poderá sofrer um choque. Nesta situação, calcule a corrente elétrica eficaz, em mA (onde 1 mA = 10<sup>−3</sup> A), que circula pelo <u>tronco</u> da pessoa. Considere que a pessoa está de pé sobre as duas pernas separadas e que seja desprezível a resistência elétrica entre os pés e o piso.\n\n{{img:1}}",
     motivo="a figura estava no meio da frase e o expoente de '1 mA = 10⁻³ A' (o 3) ficou solto: frase refeita com a figura depois do texto; Ω conferidos")
raw("P13607-Q039","expoentes soltos (10⁻¹² T, 10⁻¹⁹ C, 10⁻²⁷ kg, e 10⁻⁴ das alternativas D e E) relidos na página",
    statement_sub=[[r"10<sup>-</sup> T\. Se um\n\n19\n\n27 próton de carga 1,6 · 10<sup>-</sup> C e massa 1,6 · 10<sup>-</sup> kg","10<sup>−12</sup> T. Se um próton de carga 1,6 · 10<sup>−19</sup> C e massa 1,6 · 10<sup>−27</sup> kg"]],
    alternativas={"D":"2,6 · 10<sup>−4</sup> s<sup>–1</sup>","E":"1,0 · 10<sup>−4</sup> s<sup>–1</sup>"})
raw("P13607-Q041","seta da reação, ° de 27 °C e os expoentes −1 de mol⁻¹ e K⁻¹ saíam como código ou números soltos: lidos na página",
    statement_sub=[[r"\(cid:190\) →","→"],[r"27\(cid:176\) C","27 °C"],[r"mol<sup>-</sup> <sup>1</sup>: Hg","mol<sup>−1</sup>: Hg"],[r"1  \nR = 0,082 atm\.L\.mol<sup>-</sup> <sup>1</sup>\.K<sup>-</sup>","R = 0,082 atm.L.mol<sup>−1</sup>.K<sup>−1</sup>"]])
raw("P13607-Q042","expoentes −1 de 'mol.L⁻¹' e 'g . mol⁻¹' soltos: relidos na página",
    statement_sub=[[r"presente em\n\n1  \n5,0 L de uma solução 12 mol\.L<sup>-</sup> de formol\. Dados: Massas molares em g \. mol<sup>-</sup> <sup>1</sup>:","presente em 5,0 L de uma solução 12 mol.L<sup>−1</sup> de formol. Dados: Massas molares em g . mol<sup>−1</sup>:"]])
raw("P13607-Q043","item 3: '[H₃O⁺] = 1,0 · 10⁻⁶ mol · L⁻¹' com símbolos soltos (cid:215): lido na página",
    statement_sub=[[r"concentração de\n\n\(cid:215\)\n\n\(cid:215\)  \n1  \nH<sub>3</sub>O<sup>\+</sup> = 1,0 10<sup>−6</sup> mol L<sup>-</sup>","concentração de H<sub>3</sub>O<sup>+</sup> = 1,0 · 10<sup>−6</sup> mol · L<sup>−1</sup>"]])
raw("P13607-Q044","fórmula da mimosina conferida; itens 1) e 2) estavam na mesma linha; 'π .' arrumado",statement_sub=[[r"hibridização \*sp<sup>2</sup>\* 2\)","hibridização *sp<sup>2</sup>*\n\n2)"],[r"4 ligações π \.","4 ligações π."]])
ok("P13607-Q045",motivo="aparelho de Miller e Urey conferido (1 a 5); a incorreta é a B")
raw("P13607-Q051","itens 1) e 2) estavam na mesma linha: separados como na página",statement_sub=[[r"causam a doença\. 2\)","causam a doença.\n\n2)"]])
