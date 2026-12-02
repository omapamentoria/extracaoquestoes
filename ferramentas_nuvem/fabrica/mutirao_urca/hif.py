# Decide se "a-b" (palavra com hifen no texto extraido) e hifen de quebra de linha (junta) ou hifen da palavra (fica).
# O pdftotext tira o hifen do fim da linha ate de palavra composta ("no-drama" vira "nodrama"), entao "a forma junta existe no PDF" nao basta:
# usa o dicionario pt/en (pyspellchecker): palavra junta que existe -> junta; prefixo conhecido ou duas palavras validas -> hifen fica;
# senao (um dos lados nao e palavra) -> quebra de linha, junta.
from spellchecker import SpellChecker
import unicodedata
_pt=SpellChecker(language='pt'); _en=SpellChecker(language='en')
PREF={'anglo','afro','sub','pós','pos','pré','pre','ex','vice','auto','semi','neo','pan','inter','extra','ultra','self','non','co','ibero','luso','sócio','socio','geo','bio','eco','pseudo','hiper','infra','supra','anti','mini','micro','macro'}
def val(w):
    w=w.lower(); return len(w)>=2 and (w in _pt or w in _en)
MANTER={'quarter-finals','difficult-to'}; JUNTAR={'fito-geográfica'}   # decididos a mão (ortografia/inglês)
def junta(tok):
    """True = hifen de quebra de linha (juntar); False = hifen da palavra (manter)"""
    if tok in MANTER: return False
    if tok in JUNTAR: return True
    p=tok.split('-')
    if len(p)!=2: return False
    a,b=p; j=(a+b)
    if val(j): return True
    if a.lower() in PREF: return False
    if val(a) and val(b): return False
    return True
