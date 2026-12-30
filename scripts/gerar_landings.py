"""Gera variantes da página de angariação a partir de avaliacao-gratuita.html.

Cada variante muda só o gancho (título, texto, fotos) e a origem da lead,
para se poder testar nos anúncios qual converte melhor.
Uso: python3 scripts/gerar_landings.py
"""
import os
from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'avaliacao-gratuita.html'

VARIANTES = [
    dict(slug='zumbidos-ouvidos',
         titulo='Ouve zumbidos nos ouvidos?',
         lead='Zumbidos ou apitos nos ouvidos podem estar ligados a alterações da audição. Uma avaliação rápida ajuda a perceber o que se passa, e é gratuita.',
         desc='Ouve zumbidos ou apitos nos ouvidos? Faça uma avaliação auditiva gratuita, com um especialista, perto de si.',
         foto1='foto_09', foto2='foto_11'),
    dict(slug='pedir-para-repetir',
         titulo='Pede muitas vezes às pessoas para repetirem?',
         lead='Ter de pedir para repetirem é um dos sinais mais comuns de perda auditiva. Uma avaliação rápida diz-lhe como está a sua audição, e é gratuita.',
         desc='Pede muitas vezes para repetirem? Faça uma avaliação auditiva gratuita, com um especialista, perto de si.',
         foto1='foto_03', foto2='foto_01'),
    dict(slug='conversas-em-familia',
         titulo='Tem dificuldade em seguir as conversas à mesa?',
         lead='Quando há barulho à volta, as conversas tornam-se difíceis de acompanhar. Pode ser um sinal de perda auditiva. A avaliação é rápida e gratuita.',
         desc='Custa-lhe seguir conversas em família ou em restaurantes? Faça uma avaliação auditiva gratuita perto de si.',
         foto1='foto_05', foto2='foto_02'),
    dict(slug='ouvir-ao-telefone',
         titulo='Ouve mal ao telefone?',
         lead='Ao telefone não há lábios para ler nem gestos para ajudar, por isso é onde a perda auditiva se nota primeiro. Faça uma avaliação gratuita.',
         desc='Ouve mal ao telefone? Faça uma avaliação auditiva gratuita, com um especialista, perto de si.',
         foto1='foto_04', foto2='foto_03'),
    dict(slug='avaliacao-anual',
         titulo='Quando foi a última vez que avaliou a sua audição?',
         lead='Vamos ao médico ver a tensão e a visão, mas raramente pensamos nos ouvidos. A partir dos 60 anos, vale a pena avaliar a audição com regularidade. É gratuito.',
         desc='A partir dos 60 anos, vale a pena avaliar a audição. Faça uma avaliação auditiva gratuita perto de si.',
         foto1='foto_01', foto2='foto_06'),
]

TIT_BASE = 'Costuma aumentar o volume da televisão?'
LEAD_BASE = 'Pode ser um dos primeiros sinais de perda auditiva. Uma avaliação rápida diz-lhe como está a sua audição, e é gratuita.'
DESC_BASE = 'Costuma aumentar o volume da televisão? Faça uma avaliação auditiva gratuita, com um especialista, perto de si. Responda a 3 perguntas.'
OGDESC_BASE = 'Avaliação auditiva gratuita, com especialista, perto de si. Sem compromisso.'


def imagem(foto, destino):
    caminho = os.path.join(RAIZ, 'img/landing', destino)
    if not os.path.exists(caminho):
        Image.open(os.path.join(RAIZ, 'social/fotos', foto + '.jpg')).convert('RGB') \
            .resize((720, 720)).save(caminho, quality=82, optimize=True)
    return 'img/landing/' + destino


def gerar():
    base = open(os.path.join(RAIZ, BASE), encoding='utf-8').read()
    for v in VARIANTES:
        s = base
        f1 = imagem(v['foto1'], v['slug'] + '-1.jpg')
        f2 = imagem(v['foto2'], v['slug'] + '-2.jpg')
        trocas = [
            ('<title>Avaliação auditiva gratuita — Saúde Auditiva</title>',
             '<title>' + v['titulo'] + ' Avaliação gratuita — Saúde Auditiva</title>'),
            (DESC_BASE, v['desc']),
            ('<meta property="og:title" content="' + TIT_BASE + '">',
             '<meta property="og:title" content="' + v['titulo'] + '">'),
            (OGDESC_BASE, v['desc']),
            ('saudeauditiva.pt/avaliacao-gratuita.html', 'saudeauditiva.pt/' + v['slug'] + '.html'),
            ('img/landing/casal.jpg', f1),
            ('img/landing/casal-mesa.jpg', f2),
            ('<h1>' + TIT_BASE + '</h1>', '<h1>' + v['titulo'] + '</h1>'),
            (LEAD_BASE, v['lead']),
            ("'saudeauditiva.pt — avaliacao-gratuita'", "'saudeauditiva.pt — " + v['slug'] + "'"),
            ('(página avaliação gratuita)', '(página ' + v['slug'] + ')'),
        ]
        for antigo, novo in trocas:
            if antigo not in s:
                raise SystemExit('Texto base não encontrado (' + v['slug'] + '): ' + antigo[:60])
            s = s.replace(antigo, novo)
        s = s.replace('alt="Casal sénior sorridente"', 'alt="Pessoa sénior"') \
             .replace('alt="Casal sénior à mesa a ver o telemóvel"', 'alt="Pessoas seniores"')
        open(os.path.join(RAIZ, v['slug'] + '.html'), 'w', encoding='utf-8').write(s)
        print('ok', v['slug'] + '.html')


if __name__ == '__main__':
    gerar()
