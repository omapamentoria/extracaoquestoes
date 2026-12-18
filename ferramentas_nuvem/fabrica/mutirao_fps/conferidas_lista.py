# ---- P13623 (Medicina 2018.2 dia 2)
ok("P13623-Q016",motivo="o que foi descartado depois da alternativa E é a faixa 'MATEMÁTICA/FPS' do cabeçalho da página")
ok("P13623-Q028",motivo="figura do ECG conferida no recorte; a linha 'Cálculos' que vinha colada na imagem foi cortada (03_imagens.py)")
# ---- P13603 (Medicina 2016.1 dia 1)
ok("P13603-Q023",motivo="figura da glicólise inteira; 'Fonte: ...' é o crédito abaixo da figura")
ed(L,"P13603-Q027",alts=[None,None,"<u>Solanum tuberosum</u>","*canis familiaris*",None],motivo="alternativas C (sublinhada) e D (itálico) lidas no recorte: o sublinhado tinha virado fração")
ok("P13603-Q044",motivo="o que foi descartado depois da alternativa E é a faixa 'GEOGRAFIA'")
# ---- P13605 (Medicina 2016.1 dia 2)
subs(L,"P13605-Q027",[("sen(θ )","sen(θ)")],"θ conferido no recorte (ângulo da esteira); espaço tirado em sen(θ)")
subs(L,"P13605-Q034",[("12,4\n\n3  \nmV, onde 1 mV = 10<sup>-</sup> V","12,4 mV, onde 1 mV = 10<sup>−3</sup> V")],"expoente do 10⁻³ V estava solto no texto (lido no recorte)")
# ---- P13619 (Outros cursos 2018.2)
ok("P13619-Q033",motivo="figura do ECG conferida; a linha 'Cálculos' colada na imagem foi cortada (03_imagens.py)")
ed(L,"P13619-Q047",alts=["Cancro mole; *Hemophilus ducreyi*; Bactéria","Sífilis; *Treponema pallidum*; Protista","Tricomoníase; *Neisseria gonorrheae*; Bactéria","Linfogranuloma venéreo; *Chlamydia trachomatis*; Fungo","Pediculose pubiana; *Phthirus pubis*; Fungo"],remove=[1,2,3,4],
   motivo="quadro lido no recorte: cada linha do quadro é uma alternativa (doença; agente etiológico; grupo taxonômico), antes saía como tabela de 1 linha + 4 imagens")
ok("P13619-Q052",motivo="esquema da teia alimentar inteiro; 'Adaptado de' é o crédito da figura")
# ---- P13609 (Medicina 2017.1 dia 1)
FG=R+"/ferramentas_nuvem/fabrica/mutirao_fps/figuras/"
def enunc(o): return _pend(L,o)["statement"]
full(L,"P13609-Q010","Read the comic strip below and answer the following question.\n\n{{imgx:1}}\n\nDisponível em: <https://br.pinterest.com/pin/24206916726937678/>\n\nAcessado em 15 de setembro de 2016.\n\nThe message above implies that",
     extra=[FG+"P13609_Q010_charge.png"],motivo="a charge (imagem no PDF) não tinha sido extraída: recortada da página 3; frase 'Read the comic strip below...' que antecede a charge posta")
full(L,"P13609-Q017",enunc("P13609-Q017").split("\n\ncatalisador")[0]+"\n\n{{imgx:1}}",remove=[1,2],extra=[FG+"P13609_Q017_reacoes.png"],
     motivo="esquema das 3 reações vinha em pedaços (estruturas em 2 imagens + rótulos soltos): recortado inteiro da página 5")
full(L,"P13609-Q018",enunc("P13609-Q018").replace("{{img:1}}\n\n*f*\n\n","{{imgx:1}}\n\n"),remove=[1],extra=[FG+"P13609_Q018_tabela.png"],
     motivo="a imagem da tabela periódica não tinha o bloco f (rótulo 'f' solto no texto): recortada inteira da página 5")
ok("P13609-Q027",motivo="as alternativas B e D são idênticas no PDF original (conferido no recorte); gabarito oficial C")
ok("P13609-Q034",motivo="o hífen incerto está no endereço (URL) da fonte, que tem hífens próprios: conferido no recorte")
