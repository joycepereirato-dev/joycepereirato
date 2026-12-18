#!/usr/bin/env python3
"""Gera as páginas do site joycepereirato.com.br.

Como usar: rode `python3 _fonte/build.py` na pasta do repositório.
Edite os textos aqui (e os artigos em _fonte/artigos.py); não edite os .html gerados à mão.
O e-mail de contato vem da variável de ambiente SITE_EMAIL ou, se ela não existir,
do e-mail que já está publicado na página "Já sou paciente".
"""
import json, os, re, sys
from html import escape

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTE = os.path.join(RAIZ, '_fonte')
sys.path.insert(0, FONTE)
from artigos import ARTIGOS  # noqa: E402

SITE = 'https://joycepereirato.com.br'
ZAP = 'https://wa.link/lsv568'
ZAP_PRO = 'https://wa.link/hanb0s'
ZAP_NUM = 'https://wa.me/5581996695830?text='
INSTA = 'https://www.instagram.com/joycepereirato/'
VERSAO = '9'
CHECKOUT_DIARIO = 'https://pay.hotmart.com/M108820731E'
CHECKOUT_PROPAGANDAS = 'https://pay.hotmart.com/N107954125K?off=ylgf9ln5&hotfeature=51'
BAIRROS = ['Boa Viagem', 'Casa Amarela', 'Casa Forte', 'Parnamirim', 'Rosarinho', 'Encruzilhada',
           'Torre', 'Campo Grande', 'Imbiribeira', 'Afogados', 'Jardim São Paulo', 'Lagoa do Araçá']


def _contato_publicado():
    if os.environ.get('SITE_EMAIL'):
        return os.environ['SITE_EMAIL']
    for arq in ('paciente/index.html', 'index.html'):
        p = os.path.join(RAIZ, arq)
        if os.path.exists(p):
            m = re.search(r'data-copy="([^"]+@[^"]+)"', open(p, encoding='utf-8').read())
            if m:
                return m.group(1)
    raise SystemExit('Defina SITE_EMAIL com o e-mail de contato.')


EMAIL = _contato_publicado()


def ler(nome):
    with open(os.path.join(FONTE, nome), encoding='utf-8') as f:
        return f.read()


SIMBOLOS = ler('simbolos.html')
FAVICON = ler('favicon.html')
BASE_CSS = ('html{color-scheme:light}:root{padding-top:env(safe-area-inset-top,0px);'
            'padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0;font-size:14px}'
            'img{max-width:100%}[hidden]{display:none!important}')


def zap_txt(texto):
    from urllib.parse import quote
    return ZAP_NUM + quote(texto)


def ico(nome):
    return f'<svg aria-hidden="true"><use href="#{nome}"/></svg>'


def negocio():
    return {
        "@context": "https://schema.org", "@type": "MedicalBusiness",
        "name": "Joyce Pereira | Terapeuta Ocupacional", "url": SITE + '/',
        "image": SITE + '/assets/joyce-pereira-terapeuta-ocupacional-recife.jpg',
        "telephone": "+55 81 99669-5830", "email": EMAIL,
        "description": "Terapeuta ocupacional especialista em Gerontologia (UNICAP), há 9 anos atendendo pessoas idosas. "
                       "Atendimento domiciliar em Recife para alterações de memória, CCL, Alzheimer e outras demências.",
        "address": {"@type": "PostalAddress", "addressLocality": "Recife", "addressRegion": "PE", "addressCountry": "BR"},
        "areaServed": [{"@type": "Place", "name": b + ', Recife'} for b in BAIRROS] + ["Recife", "Região Metropolitana do Recife"],
        "medicalSpecialty": "Geriatric", "sameAs": [INSTA],
        "founder": {"@type": "Person", "name": "Joyce Pereira",
                    "jobTitle": "Terapeuta Ocupacional especialista em Gerontologia", "url": SITE + '/', "sameAs": [INSTA],
                    "alumniOf": [{"@type": "CollegeOrUniversity", "name": "Universidade Federal de Pernambuco (UFPE)"},
                                 {"@type": "CollegeOrUniversity", "name": "Universidade Católica de Pernambuco (UNICAP)"}],
                    "hasCredential": "CREFITO-1 19663-TO"}}


def head(titulo, descricao, caminho, ld=None, tipo='website'):
    url = SITE + caminho
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in (ld or []))
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{FAVICON}
<style>{BASE_CSS}</style>
<title>{escape(titulo)}</title>
<meta name="description" content="{escape(descricao)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{tipo}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{escape(titulo)}">
<meta property="og:description" content="{escape(descricao)}">
<meta property="og:locale" content="pt_BR">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;700&display=swap">
<link rel="stylesheet" href="/assets/estilo.css?v={VERSAO}">
<link rel="manifest" href="/manifest.webmanifest">
<meta name="theme-color" content="#F7F7F7">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<meta name="apple-mobile-web-app-title" content="Joyce Pereira">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
{lds}</head>
<body>
{SIMBOLOS}'''


MENU = [('/#como-funciona', 'Como funciona'), ('/#duvidas', 'Dúvidas'), ('/materiais/', 'Materiais para baixar')]


def nav(atual=''):
    itens = ''.join(
        '<li><a href="{}"{}>{}</a></li>'.format(h, ' aria-current="page"' if h == atual else '', t) for h, t in MENU)
    pac = ' aria-current="page"' if atual == '/paciente/' else ''
    return f'''
<nav class="nav nav2" aria-label="Principal">
  <div class="wrap">
    <a class="brand" href="/"><svg aria-hidden="true"><use href="#simbolo"/></svg><span class="word">Joyce <b>Pereira</b></span></a>
    <ul class="menu">{itens}</ul>
    <a class="navbtn zap" href="{ZAP}" target="_blank" rel="noopener">Agendar conversa</a>
  </div>
</nav>

<div class="social" aria-label="Redes">
  <a href="{ZAP}" target="_blank" rel="noopener" aria-label="WhatsApp">{ico("i-whats")}</a>
  <a href="{INSTA}" target="_blank" rel="noopener" aria-label="Instagram">{ico("i-insta")}</a>
</div>
'''


def rodape():
    return f'''
<footer>
  <div class="wrap foot">
    <div>
      <img class="logo" src="/assets/logo-joyce-pereira.svg" alt="Joyce Pereira, Terapia ocupacional e Gerontologia" width="220" height="66">
      <p class="small muted" style="margin-top:12px;max-width:36ch">Terapia ocupacional domiciliar para pessoas idosas em Recife. Horário de atendimento combinado com cada família.</p>
    </div>
    <div>
      <h2>Contato</h2>
      <ul>
        <li><a href="{ZAP}" target="_blank" rel="noopener">WhatsApp · (81) 99669-5830</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><a href="{INSTA}" target="_blank" rel="noopener">Instagram · @joycepereirato</a></li>
      </ul>
    </div>
    <div>
      <h2>No site</h2>
      <ul>
        <li><a href="/paciente/">Já sou paciente</a></li>
        <li><a href="/materiais/">Materiais para baixar</a></li>
        <li><a href="/profissionais/">Para profissionais</a></li>
        <li><a href="/conteudos/">Conteúdos</a></li>
        <li><a href="/diario/">Diário da Pessoa Idosa</a></li>
      </ul>
    </div>
    <div class="app-box" id="app-box" hidden>
      <span><b>Tenha o site como app no celular</b><span id="app-dica">Acesso rápido, com o ícone na tela inicial.</span></span>
      <button class="btn ghost" type="button" id="app-instalar">Instalar o app</button>
    </div>
    <div class="legal"><small class="muted">Joyce Pereira · Terapeuta ocupacional · Especialista em Gerontologia · CREFITO1: 19663-TO</small></div>
  </div>
</footer>
'''


GATE = '''
<div class="gate" id="gate" role="dialog" aria-modal="true" aria-labelledby="gate-title" hidden>
  <div class="gate-box">
    <button class="gate-close" type="button" id="gate-close" aria-label="Fechar">×</button>
    <span class="eyebrow">Ficha de pré-avaliação</span>
    <h2 id="gate-title">Digite a senha de acesso</h2>
    <p class="muted" style="font-size:15px">A ficha é aberta para as famílias com quem já conversei. A senha é enviada pelo WhatsApp.</p>
    <form id="gate-form" autocomplete="off">
      <label for="gate-pass">Senha
        <input type="password" id="gate-pass" autocapitalize="none" autocorrect="off" spellcheck="false" required>
      </label>
      <p class="gate-err" id="gate-err" hidden style="margin-top:10px">Senha incorreta. Confira a senha que enviei pelo WhatsApp e tente de novo.</p>
      <button class="btn" type="submit" id="gate-submit" style="margin-top:14px">Continuar</button>
    </form>
    <div class="gate-ok" id="gate-ok" hidden>
      <p><b>Senha confirmada.</b> Toque no botão para abrir a ficha.</p>
      <a class="btn" id="gate-link" href="#" target="_blank" rel="noopener">Abrir a ficha</a>
    </div>
    <small>Não tem a senha? <a href="''' + ZAP + '''" target="_blank" rel="noopener">Peça pelo WhatsApp</a>.</small>
  </div>
</div>
'''


def fim(extra=''):
    return f'''{rodape()}{extra}
<script src="/assets/site.js?v={VERSAO}"></script>
</body>
</html>
'''


def salvar(caminho, html):
    destino = os.path.join(RAIZ, caminho.strip('/'), 'index.html') if caminho != '/' else os.path.join(RAIZ, 'index.html')
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, 'w', encoding='utf-8') as f:
        f.write(html)
    print('ok', caminho)


def cartoes_artigos(lista):
    out = []
    for a in lista:
        out.append(f'<a class="post" href="/conteudos/{a["slug"]}/"><span class="ic">{ico(a["icone"])}</span>'
                   f'<span class="tag">{a["tag"]}</span><h3>{a["titulo"]}</h3><p>{a["resumo"]}</p>'
                   f'<span class="read">Ler matéria →</span></a>')
    return '\n        '.join(out)


# ---------------------------------------------------------------- página inicial
SINAIS = [
    ('s1', '', 'i-memoria', 'Esquecimentos frequentes', 'Esquece recados, compromissos ou onde guardou as coisas.', False),
    ('s2', '3', 'i-avd', 'Perda de independência', 'Começou a precisar de ajuda para tomar banho, se vestir e não consegue mais preparar a própria comida.', True),
    ('s5', '3', 'i-cognitivo', 'Confusão no dia a dia', 'Se confunde com horários, datas, remédios ou dinheiro.', True),
    ('s3', '', 'i-domiciliar', 'Quedas ou medo de cair', 'Teve quedas, anda com passos inseguros ou evita andar pela casa.', False),
    ('s4', '', 'i-maos', 'Desinteresse pelas atividades', 'Deixou de fazer atividades de que gostava e conversa menos.', False),
    ('s6', '', 'i-familia', 'Cuidador sobrecarregado', 'Quem cuida, familiar ou cuidador contratado, está cansado ou sem saber como agir.', False),
]

FAQ = [
    ('Joyce, o que exatamente uma terapeuta ocupacional vai fazer com a minha mãe?',
     'Vou olhar para o dia a dia dela: como toma banho, se veste, come, conversa e se distrai. A partir disso, monto atividades e adaptações para ela continuar fazendo o que tem sentido, com mais independência, pelo maior tempo possível.'),
    ('Meu pai ainda não tem diagnóstico. Posso começar mesmo assim?',
     'Pode, sim. Não é preciso ter um diagnóstico fechado para começar. Se você já percebeu mudanças na memória ou no comportamento, a avaliação em casa ajuda a entender o que está acontecendo e o que dá para fazer.'),
    ('Minha mãe tem Alzheimer. A terapia ocupacional ainda ajuda?',
     'Ajuda muito. Trabalho com as capacidades que ela ainda tem, adapto as atividades e o ambiente, organizo a rotina e oriento quem cuida. Isso traz mais participação e segurança para ela e menos desgaste para a família.'),
    ('Minha mãe não aceita ajuda. E se ela recusar?',
     'Isso é muito comum. Eu não chego impondo atividades: começo pela conversa e pelo que ela gosta, para criar vínculo. Também oriento a família sobre como oferecer ajuda sem tirar a autonomia dela.'),
    ('Você atende pessoas com Parkinson?',
     'Atendo, sim. Na doença de Parkinson, o foco é manter as atividades do dia a dia com segurança: adaptar tarefas e o ambiente, prevenir quedas e orientar quem cuida.'),
    ('Você atende em casa? E quanto tempo dura cada sessão?',
     'Atendo na casa da pessoa idosa, em bairros da Zona Norte, Zona Sul e Zona Oeste do Recife (a <a href="#bairros">lista completa</a> está no fim da página). Cada sessão dura aproximadamente 1 hora, em horário combinado com a família. Me chama no WhatsApp para confirmarmos o seu bairro.'),
    ('Quantas sessões por semana? E por quanto tempo?',
     'Depende dos objetivos de cada pessoa. A frequência é definida depois da avaliação, no plano de cuidado, e revista com a família ao longo do acompanhamento.'),
    ('Eu e a cuidadora do meu pai podemos participar?',
     'Devem! Família e cuidadores formais recebem orientações durante as sessões e o Diário da Pessoa Idosa para registrar a rotina. O cuidado continua entre um encontro e outro.'),
]


def pagina_inicial():
    cards = []
    for i, w, ic, t, d, al in SINAIS:
        peso = f' data-w="{w}"' if w else ''
        alerta = '<span class="alert">Sinal de alerta</span>' if al else ''
        cards.append(f'<label class="scard"><input type="checkbox" id="{i}"{peso}><span class="ic">{ico(ic)}</span><b>{t}</b><span class="d">{d}</span>{alerta}</label>')
    cards = '\n          '.join(cards)
    chat = '\n        '.join(
        f'<div class="msg q"><span class="who">Família</span><p>{q}</p></div>\n        '
        f'<div class="msg a"><span class="av" aria-hidden="true"></span><div><span class="who">Joyce</span><p>{a}</p></div></div>'
        for q, a in FAQ)
    chips = ''.join(f'<li>{b}</li>' for b in BAIRROS)
    bairro = zap_txt('Oi, Joyce! Queria saber se você atende no meu bairro: ')

    corpo = f'''
<main id="inicio">

  <!-- HERO -->
  <header class="hero2">
    <div class="wrap">
      <div class="h-text">
        <div class="h-avatar"><img src="/assets/joyce-pereira-avatar.jpg" alt="Foto de Joyce Pereira" width="76" height="76"><span><b>Especialista em Gerontologia</b>CREFITO1: 19663-TO · Recife</span></div>
        <span class="eyebrow">Terapeuta ocupacional · Gerontologia</span>
        <p class="h-name">Joyce <b>Pereira</b></p>
        <div class="h-rule" aria-hidden="true"><svg><use href="#simbolo"/></svg></div>
        <h1 class="h-kw">Terapia ocupacional para idosos com demência em Recife</h1>
        <p class="h-lead">Atendimento domiciliar para pessoas idosas com alterações de memória, CCL, Alzheimer e outras demências. Ajudo famílias e cuidadores a manter a autonomia de quem eles amam.</p>
        <div class="h-cta">
          <a class="btn" href="{ZAP}" target="_blank" rel="noopener">Conversar pelo WhatsApp</a>
          <a class="btn ghost" href="#sinais">Ver os sinais de alerta</a>
        </div>
        <div class="h-feats">
          <div class="h-feat"><span class="ic">{ico("i-domiciliar")}</span><b>Vou até sua casa</b><span>O cuidado acontece onde a rotina acontece.</span></div>
          <div class="h-feat"><span class="ic">{ico("i-terapeutas")}</span><b>Especialista em Gerontologia</b><span>Formação dedicada ao envelhecimento e à cognição.</span></div>
          <div class="h-feat"><span class="ic">{ico("i-familia")}</span><b>Família incluída</b><span>Quem cuida aprende junto e recebe apoio.</span></div>
        </div>
      </div>
      <div class="h-photo">
        <div class="frame"><img src="/assets/joyce-pereira-terapeuta-ocupacional-recife.jpg" alt="Joyce Pereira, terapeuta ocupacional em Recife" width="640" height="800" fetchpriority="high"></div>
        <div class="badge"><span class="dot"><svg style="--s-j:var(--branco);--s-p:var(--branco)" aria-hidden="true"><use href="#simbolo"/></svg></span><span><small>Especialista em</small><b>Gerontologia · UNICAP</b><em>CREFITO1: 19663-TO</em></span></div>
      </div>
    </div>
  </header>

  <!-- SINAIS -->
  <section class="signs2" id="sinais" aria-labelledby="sig-title">
    <div class="wrap">
      <div class="sec-c">
        <span class="eyebrow">Quando procurar</span>
        <h2 id="sig-title">6 sinais de que seu familiar pode precisar de uma terapeuta ocupacional</h2>
        <p>Toque nos sinais que você tem percebido em casa. O resultado aparece logo abaixo.</p>
      </div>
      <form class="sig v2" onsubmit="return false">
        <fieldset>
          <legend>Sinais observados</legend>
          {cards}
        </fieldset>
        <div class="sig-res" id="sig-res" data-level="0" aria-live="polite">
          <div class="res-head"><span class="count"><b id="n">0</b> de 6 sinais</span><span class="level" id="level">Seu resultado</span></div>
          <div class="segs" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i></div>
          <p id="msg">Marque acima o que você tem percebido. O resultado aparece aqui.</p>
          <a class="btn" href="{ZAP}" target="_blank" rel="noopener" id="cta-sinais" hidden>Conversar sobre esses sinais</a>
        </div>
        <p class="note">Esta lista não é um diagnóstico. Ela ajuda a família a organizar o que tem notado.</p>
      </form>
    </div>
  </section>

  <!-- MODALIDADES -->
  <section class="band rose" id="atendimento">
    <div class="wrap">
      <div class="sec-c">
        <span class="eyebrow">Atendimento</span>
        <h2>Como posso ajudar</h2>
        <p>Cuidado no ambiente onde a rotina acontece, com a família por perto.</p>
      </div>
      <div class="mods">
        <article class="mod main"><span class="flag">Atendimento principal</span><span class="ic">{ico("i-domiciliar")}</span><h3>Atendimento domiciliar</h3><p>Avaliação e sessões na casa da pessoa idosa. Treinamos as atividades onde elas acontecem e adaptamos o espaço de verdade.</p><a class="more" href="{ZAP}" target="_blank" rel="noopener">Quero agendar uma avaliação</a></article>
        <article class="mod"><span class="ic">{ico("i-familia")}</span><h3>Orientação à família e ao cuidador formal</h3><p>Acompanhamento de quem cuida: comunicação, rotina, segurança e registro diário com o Diário da Pessoa Idosa.</p><a class="more" href="/diario/">Conhecer o diário</a></article>
        <article class="mod"><span class="ic">{ico("i-terapeutas")}</span><h3>Supervisão e materiais para profissionais</h3><p>Para terapeutas ocupacionais recém-formados ou chegando na gerontologia: supervisão, materiais autorais e conteúdos.</p><a class="more" href="/profissionais/">Ver materiais</a></article>
      </div>
    </div>
  </section>

  <!-- ÁREAS -->
  <section class="band" id="areas">
    <div class="wrap">
      <div class="sec-c">
        <span class="eyebrow">Áreas de atuação</span>
        <h2>O que trabalhamos nas sessões</h2>
      </div>
      <div class="areas4">
        <article class="area"><span class="ic">{ico("i-cognitivo")}</span><h3>Estimulação cognitiva</h3><p>Memória, atenção, linguagem e raciocínio com jogos, materiais impressos, recursos táteis e tecnologia.</p></article>
        <article class="area"><span class="ic">{ico("i-memoria")}</span><h3>Memória com significado</h3><p>Atividades ligadas à história, aos gostos e à rotina de cada pessoa, porque a memória responde melhor ao que tem valor para quem lembra.</p></article>
        <article class="area"><span class="ic">{ico("i-avd")}</span><h3>Atividades do dia a dia</h3><p>Banho, vestir, alimentação e higiene, com adaptações para a pessoa participar o máximo possível.</p></article>
        <article class="area"><span class="ic">{ico("i-domiciliar")}</span><h3>Casa mais segura</h3><p>Ajustes para reduzir quedas e facilitar a rotina: iluminação, organização, apoios e pistas visuais.</p></article>
      </div>
    </div>
  </section>

  <!-- MATERIAL EM DESTAQUE -->
  <section class="band" style="padding-top:0" id="material">
    <div class="wrap">
      <a class="promo" href="/propagandas-antigas/" style="text-decoration:none;color:inherit">
        <img src="/assets/propagandas-antigas-capa.jpg" alt="Guia e jogo de cartas Propagandas antigas" width="220" height="220" loading="lazy">
        <div class="t">
          <span class="eyebrow" style="margin:0">Material de estimulação · Lançamento</span>
          <h3>Propagandas antigas para lembrar e estimular conversas significativas</h3>
          <p>25 propagandas antigas, guia prático e jogo de cartas para estimular a memória e a conversa com a pessoa idosa, em casa ou nas sessões.</p>
        </div>
        <span class="btn">Conhecer o material</span>
      </a>
      <a class="promo" href="/diario/" style="text-decoration:none;color:inherit;margin-top:16px">
        <div class="mini" aria-hidden="true">{folha_exemplo()}</div>
        <div class="t">
          <span class="eyebrow" style="margin:0">Para quem cuida · Lançamento</span>
          <h3>Diário da Pessoa Idosa</h3>
          <p>Registro diário de rotina e cuidados para a família, os cuidadores e a equipe perceberem mudanças cedo.</p>
        </div>
        <span class="btn">Conhecer o diário</span>
      </a>
    </div>
  </section>

  <!-- PROCESSO -->
  <section class="band rose" id="como-funciona">
    <div class="wrap">
      <div class="sec-c">
        <span class="eyebrow">Acompanhamento</span>
        <h2>Como funciona o atendimento</h2>
        <p>Do primeiro contato ao acompanhamento contínuo.</p>
      </div>
      <ol class="tl">
        <li><div class="box"><h3>Conversa inicial</h3><p>Pelo <a href="{ZAP}" target="_blank" rel="noopener">WhatsApp</a>, entendo o que a família precisa e tiro as primeiras dúvidas.</p></div></li>
        <li><div class="box"><h3>Ficha de pré-avaliação</h3><p>Envio a senha da ficha on-line, com a história, a saúde e a rotina da pessoa idosa.</p></div></li>
        <li><div class="box"><h3>Avaliação cognitiva e funcional em casa</h3><p>Conheço a pessoa, o ambiente e quem cuida. Uso instrumentos como o ACE-R e observo as atividades do dia a dia.</p></div></li>
        <li><div class="box"><h3>Plano de cuidado</h3><p>Objetivos claros, combinados com a família e revistos ao longo do tempo.</p></div></li>
        <li><div class="box"><h3>Sessões e acompanhamento</h3><p>Sessões na casa da pessoa idosa, com orientação contínua à família e ao cuidador formal.</p></div></li>
      </ol>
    </div>
  </section>

  <!-- SOBRE -->
  <section class="band" id="sobre">
    <div class="wrap">
      <div class="sec-c">
        <span class="eyebrow">A profissional</span>
        <h2>Minha forma de cuidar da pessoa idosa</h2>
        <p>Um cuidado que acontece em casa, respeita a história de cada pessoa e prepara quem cuida.</p>
      </div>
      <div class="about2">
        <div class="txt">
          <p class="big">Sou terapeuta ocupacional formada pela <strong>UFPE</strong> e especialista em Gerontologia pela <strong>UNICAP</strong>.</p>
          <p>Atendo pessoas idosas com mudanças na memória e no comportamento, com ou sem diagnóstico, sempre a partir da <b>rotina, dos gostos e da história de vida</b> de cada uma. O foco é manter a independência no que tem sentido para ela pelo maior tempo possível.</p>
          <p>A família e o cuidador formal fazem parte do tratamento. Oriento e acompanho quem cuida no dia a dia, porque <b>o cuidado continua entre uma sessão e outra.</b></p>
          <p>Também realizo supervisões e produzo materiais para facilitar a rotina da pessoa idosa e o trabalho de outros terapeutas.</p>
        </div>
        <div class="creds2">
          <div class="cred"><span class="n">9<br>anos</span><span><b>Terapia Ocupacional · UFPE</b>Experiência com pessoas idosas e suas famílias</span></div>
          <div class="cred"><span class="n">{ico("i-terapeutas")}</span><span><b>Especialização em Gerontologia · UNICAP</b>Envelhecimento, cognição e funcionalidade</span></div>
          <div class="cred"><span class="n">{ico("i-dicas")}</span><span><b>Método Snoezelen</b>Estimulação multissensorial</span></div>
          <div class="cred"><span class="n">{ico("i-familia")}</span><span><b>TAP&#8209;BR com Márcia Novelli</b>Programa de Atividades Personalizadas para pessoas com demência e seus cuidadores</span></div>
        </div>
      </div>
    </div>
  </section>

  <!-- DÚVIDAS -->
  <section class="band rose" id="duvidas">
    <div class="wrap">
      <div class="sec-c">
        <span class="eyebrow">Dúvidas frequentes</span>
        <h2>Conversas que sempre aparecem</h2>
        <p>Diálogos ilustrativos, com as perguntas que as famílias mais me fazem.</p>
      </div>
      <div class="chat">
        {chat}
        <a class="chat-cta" href="{ZAP}" target="_blank" rel="noopener">Ficou com outra dúvida? Me pergunte no WhatsApp →</a>
      </div>
    </div>
  </section>

  <!-- CONTEÚDOS -->
  <section class="band" id="conteudos">
    <div class="wrap">
      <div class="sec-c">
        <span class="eyebrow">Conteúdos</span>
        <h2>Para ler com calma</h2>
        <p>Orientações práticas para famílias e cuidadores de pessoas idosas.</p>
      </div>
      <div class="posts">
        {cartoes_artigos(ARTIGOS)}
      </div>
    </div>
  </section>

  <!-- INSTAGRAM -->
  <section class="ig" aria-label="Instagram">
    <div class="wrap">
      <div class="ig-head">
        <div class="who">{ico("i-insta")}<span><b>@joycepereirato</b><span>Dicas para quem cuida, no Instagram.</span></span></div>
        <a class="btn ghost" href="{INSTA}" target="_blank" rel="noopener" style="font-size:15px;padding:10px 20px">Seguir no Instagram</a>
      </div>
      <div class="ig-grid" id="ig-grid" hidden></div>
    </div>
  </section>

  <!-- CHAMADA FINAL -->
  <section class="band" style="padding-top:0" id="contato">
    <div class="wrap">
      <div class="final2">
        <span class="eyebrow" style="color:#F3B48C">Primeiro passo</span>
        <h2>Cuidar da autonomia também é cuidar de quem você ama.</h2>
        <p>Me conte o que está acontecendo em casa. Respondo pelo WhatsApp e explico como a terapia ocupacional pode ajudar seu familiar e quem cuida dele.</p>
        <a class="btn" href="{ZAP}" target="_blank" rel="noopener">Contar o que está acontecendo</a>
      </div>
    </div>
  </section>

  <!-- ONDE ATENDO -->
  <section class="band" style="padding-top:0" id="bairros">
    <div class="wrap">
      <div class="where" style="margin-top:0">
        <h3>Onde atendo em Recife</h3>
        <ul class="chips">{chips}</ul>
        <p>Mora em outro bairro? <a href="{bairro}" target="_blank" rel="noopener" style="color:var(--laranja-escuro);font-weight:500">Me pergunte no WhatsApp</a>.</p>
      </div>
    </div>
  </section>
</main>
'''
    html = head('Terapeuta Ocupacional para Idosos em Recife | Atendimento Domiciliar – Joyce Pereira',
                'Terapeuta ocupacional especialista em Gerontologia, com atendimento domiciliar em Recife (Boa Viagem, Casa Forte, Torre e outros bairros) para idosos com alterações de memória, CCL, Alzheimer e outras demências.',
                '/', [negocio()]) + nav() + corpo + fim()
    salvar('/', html)


# ---------------------------------------------------------------- já sou paciente
def pagina_paciente():
    corpo = f'''
<main class="page" id="paciente">
  <div class="wrap">
    <a class="back" href="/" data-back>← Voltar</a>
    <div class="page-hero">
      <span class="eyebrow">Já sou paciente</span>
      <h1>Área da família</h1>
      <p class="lead">Tudo o que a família e o cuidador precisam durante o acompanhamento.</p>
    </div>
    <div class="cards">
      <article class="card feature">
        <svg class="ico" aria-hidden="true"><use href="#i-ficha"/></svg>
        <h3>Ficha de pré-avaliação <span class="lock" aria-label="com senha"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg></span></h3>
        <p style="color:var(--tinta)">Preencha com a história, a saúde e a rotina da pessoa idosa. Use a senha que enviei pelo WhatsApp.</p>
        <div class="actions"><a class="btn" href="#ficha" data-ficha>Preencher a ficha</a></div>
      </article>
      <article class="card">
        <svg class="ico" aria-hidden="true"><use href="#i-diario"/></svg>
        <h3>Diário da Pessoa Idosa</h3>
        <p>Como usar o diário de acompanhamento no dia a dia e por que ele ajuda nas sessões.</p>
        <div class="actions"><a class="btn dark" href="/diario/">Ver o diário</a></div>
      </article>
      <article class="card">
        <svg class="ico" aria-hidden="true"><use href="#i-whats"/></svg>
        <h3>Falar comigo</h3>
        <div class="ccards">
          <div class="ccard"><div class="info"><span class="k">WhatsApp</span><span class="v">(81) 99669-5830</span></div><button class="copy" type="button" data-copy="(81) 99669-5830">Copiar</button></div>
          <div class="ccard"><div class="info"><span class="k">E-mail</span><span class="v">{EMAIL}</span></div><button class="copy" type="button" data-copy="{EMAIL}">Copiar</button></div>
        </div>
        <div class="actions"><a class="btn dark" href="{ZAP}" target="_blank" rel="noopener">Abrir o WhatsApp</a></div>
      </article>
      <article class="card">
        <svg class="ico" aria-hidden="true"><use href="#i-dicas"/></svg>
        <h3>Conteúdos para quem cuida</h3>
        <p>Matérias curtas sobre a casa segura, a rotina e as mudanças de comportamento no fim do dia.</p>
        <div class="actions"><a class="btn ghost" href="/conteudos/">Ler os conteúdos</a></div>
      </article>
    </div>
  </div>
</main>
'''
    html = head('Já sou paciente · Área da família | Joyce Pereira TO',
                'Área para famílias e cuidadores acompanhados por Joyce Pereira: ficha de pré-avaliação, Diário da Pessoa Idosa e contatos.',
                '/paciente/') + nav('/paciente/') + corpo + fim(GATE)
    salvar('/paciente/', html)


# ---------------------------------------------------------------- profissionais
def pagina_profissionais():
    corpo = f'''
<main class="page" id="profissionais">
  <div class="wrap">
    <a class="back" href="/" data-back>← Voltar</a>
    <div class="page-hero">
      <svg class="ico" aria-hidden="true"><use href="#i-terapeutas"/></svg>
      <span class="eyebrow">Para terapeutas ocupacionais e profissionais da saúde</span>
      <h1>Materiais para profissionais</h1>
      <p class="lead">Se você se formou há pouco tempo ou está chegando na gerontologia, aqui estão materiais, recursos e supervisão para facilitar a sua rotina com pessoas idosas.</p>
    </div>
    <div class="cards">
      <article class="card feature">
        <svg class="ico" aria-hidden="true"><use href="#i-diario"/></svg>
        <span class="tag">Material autoral · PDF</span>
        <h3>Diário da Pessoa Idosa</h3>
        <p style="color:var(--tinta)">Registro diário de rotina e cuidados para famílias, cuidadores formais e equipe multidisciplinar. Lançamento por R$ 27,90.</p>
        <div class="actions"><a class="btn" href="/diario/">Conhecer o diário</a></div>
      </article>
      <article class="card">
        <svg class="ico" aria-hidden="true"><use href="#i-memoria"/></svg>
        <span class="tag">Material autoral</span>
        <h3>Propagandas antigas para lembrar e estimular conversas significativas</h3>
        <p>Guia e baralho com propagandas antigas para trabalhar memória episódica e semântica, histórias de vida e interação.</p>
        <div class="actions"><a class="btn dark" href="/propagandas-antigas/">Conhecer o material</a></div>
      </article>
      <article class="card">
        <svg class="ico" aria-hidden="true"><use href="#i-maos"/></svg>
        <h3>Supervisão</h3>
        <p>Supervisão para terapeutas ocupacionais que atendem pessoas idosas, com foco na prática do atendimento domiciliar e na orientação a cuidadores.</p>
        <div class="actions"><a class="btn dark" href="{ZAP_PRO}" target="_blank" rel="noopener">Quero saber mais</a></div>
      </article>
      <article class="card" id="gratuitos">
        <svg class="ico" aria-hidden="true"><use href="#i-dicas"/></svg>
        <span class="tag">Gratuito</span>
        <h3>Materiais gratuitos</h3>
        <p><b style="color:var(--laranja-escuro);font-weight:500">Em breve, materiais gratuitos para sua rotina de trabalho.</b></p>
        <div class="soon-grid" aria-hidden="true">
          <span class="soon-tile"><svg><use href="#i-cognitivo"/></svg></span><span class="soon-tile"><svg><use href="#i-memoria"/></svg></span><span class="soon-tile"><svg><use href="#i-avd"/></svg></span><span class="soon-tile"><svg><use href="#i-familia"/></svg></span><span class="soon-tile"><svg><use href="#i-diario"/></svg></span><span class="soon-tile"><svg><use href="#i-terapeutas"/></svg></span>
        </div>
        <div class="actions"><a class="btn ghost" href="{INSTA}" target="_blank" rel="noopener">Acompanhar no Instagram</a></div>
      </article>
    </div>
  </div>
</main>
'''
    html = head('Materiais e supervisão para terapeutas ocupacionais | Joyce Pereira TO',
                'Materiais autorais e supervisão para terapeutas ocupacionais recém-formados ou chegando na gerontologia, com Joyce Pereira, especialista em Gerontologia.',
                '/profissionais/') + nav() + corpo + fim()
    salvar('/profissionais/', html)


# ---------------------------------------------------------------- diário (página de vendas)
def folha_exemplo():
    linhas = [('Café da manhã', 'n'), ('Almoço', 'a'), ('Medicações', 'n'), ('Hidratação', 'a'),
              ('Banho', 'n'), ('Urina', 'n'), ('Fezes', 'n'), ('Humor', 'n'), ('Sono', 'a')]
    tr = ''.join(f'<tr><td>{n}</td><td><i{" class=" + chr(34) + "x" + chr(34) if v == "n" else ""}></i></td><td><i{" class=" + chr(34) + "x" + chr(34) if v == "a" else ""}></i></td></tr>' for n, v in linhas)
    return f"""<div class="folha" role="img" aria-label="Exemplo da folha diária do Diário da Pessoa Idosa">
          <div class="fh"><span><b>Folha diária</b><br><small>Diário da Pessoa Idosa</small></span><svg aria-hidden="true"><use href="#simbolo"/></svg></div>
          <div class="dt"><span>Data: 12/03</span><span>Cuidador(a): Ana</span></div>
          <table><thead><tr><th>Rotina</th><th>Normal</th><th>Alterado</th></tr></thead><tbody>{tr}</tbody></table>
          <div class="obs">Observações</div>
          <div class="ln hand">Comeu pouco no almoço. Bebeu menos água.</div>
          <div class="ln hand">Acordou 2x à noite. Avisar a família.</div>
          <div class="ln"></div>
        </div>"""


DIARIO_ITENS = ['Capa personalizável e guia "Como usar" completo',
                'Ficha da Pessoa Idosa com contatos de emergência, plano de saúde e equipe',
                'Cuidados fixos: medicações de uso contínuo anotadas uma única vez, SOS, agenda semanal e "Para cuidar com afeto"',
                'Folha diária com marcação Normal/Alterado para refeições, sinais vitais, medicações, banho, hidratação, urina, fezes, humor, sono e atendimentos',
                'Espaço amplo para observações e intercorrências',
                'Quadro de alerta: quando avisar a família ou ligar para o SAMU 192',
                'Versão A4 com 100 dias, versão A5 compacta e refis para imprimir sempre que precisar',
                '<b style="color:var(--laranja-escuro);font-weight:500">Inclui:</b> guia "Como imprimir seu diário" em PDF']


def pagina_diario():
    itens = ''.join(f'<li>{k}</li>' for k in DIARIO_ITENS)
    duvida = zap_txt('Oi, Joyce! Tenho uma dúvida sobre o Diário da Pessoa Idosa.')
    produto = {"@context": "https://schema.org", "@type": "Product", "name": "Diário da Pessoa Idosa: registro diário de rotina e cuidados",
               "description": "Diário para imprimir com folha diária, ficha da pessoa idosa, cuidados fixos e quadro de alerta, para famílias, cuidadores e terapeutas.",
               "brand": {"@type": "Person", "name": "Joyce Pereira"},
               "offers": {"@type": "Offer", "price": "27.90", "priceCurrency": "BRL", "availability": "https://schema.org/InStock", "url": CHECKOUT_DIARIO}}
    corpo = f"""
<main class="page" id="diario">
  <div class="wrap">
    <a class="back" href="/materiais/" data-back>← Materiais</a>

    <section class="prod" aria-labelledby="d1" style="margin-top:8px">
      <div class="folha-wrap">{folha_exemplo()}</div>
      <div class="txt">
        <span class="eyebrow" style="margin:0">Novo material · PDF para imprimir</span>
        <h1 id="d1" style="font-size:clamp(26px,3.4vw,36px);line-height:1.2">Diário da Pessoa Idosa: registro diário de rotina e cuidados</h1>
        <p>Um registro simples que faz diferença no cuidado. A pessoa idosa nem sempre consegue contar como se sente, e quem convive todos os dias é quem primeiro percebe as pequenas mudanças. O diário transforma esse olhar atento em informação para a família, os médicos e os terapeutas.</p>
        <div class="price"><s>R$ 57,00</s><b>R$ 27,90</b><span>Valor de lançamento · pagamento único</span></div>
        <a class="btn" href="{CHECKOUT_DIARIO}" target="_blank" rel="noopener">Quero o Diário da Pessoa Idosa</a>
        <span class="safe">Compra segura pela Hotmart. O download é liberado assim que o pagamento é confirmado.</span>
      </div>
    </section>

    <h2 class="sec-h">Por que registrar o dia a dia</h2>
    <div class="diario-grid">
      <div class="dbox"><h3>Perceber mudanças cedo</h3><p>Alterações no sono, no intestino, na hidratação e no humor podem ser os primeiros sinais de infecção, desidratação ou piora cognitiva.</p></div>
      <div class="dbox"><h3>Conversar melhor com a equipe</h3><p>Médicos e terapeutas decidem com registros reais, e não com lembranças do tipo "acho que foi semana passada".</p></div>
      <div class="dbox"><h3>Cuidado sem lacunas</h3><p>Quem chega para o próximo plantão sabe exatamente como foi o dia, e o cuidado continua sem perder informação.</p></div>
    </div>

    <div class="kit">
      <div class="dbox"><h3>O que vem no diário</h3><ul>{itens}</ul></div>
      <div class="dbox"><h3>Para quem é</h3><ul><li>Familiares que cuidam em casa</li><li>Cuidadores formais que se revezam em plantões</li><li>Terapeutas ocupacionais e outros profissionais que acompanham pessoas idosas</li></ul>
        <h3 style="margin-top:14px">Feito por uma especialista</h3><p>Criado por Joyce Pereira, terapeuta ocupacional especialista em Gerontologia pela UNICAP. É o mesmo modelo que ela usa com as famílias que acompanha.</p></div>
    </div>

    <h2 class="sec-h">Como imprimir</h2>
    <ol class="steps">
      <li>Escolha A4 (mais espaço para escrever) ou A5 (compacto, 2 páginas por folha A4).</li>
      <li>Use papel A4 comum, impressão em tamanho real (100%), colorida ou em preto e branco.</li>
      <li>No A5, imprima frente e verso virando pela borda curta, corte ao meio e junte as metades.</li>
      <li>Encaderne em fichário, para acrescentar refis, ou em espiral na gráfica.</li>
    </ol>

    <div class="diario-cta">
      <a class="btn" href="{CHECKOUT_DIARIO}" target="_blank" rel="noopener">Garantir o diário por R$ 27,90</a>
      <span class="muted small">Dúvidas? <a href="{duvida}" target="_blank" rel="noopener" style="color:var(--laranja-escuro)">Fale comigo no WhatsApp</a>.</span>
    </div>
    <p class="alerta-saude" style="margin-top:24px">Este material apoia a organização do cuidado e não substitui a avaliação e a orientação de profissionais de saúde.</p>
  </div>
</main>
"""
    html = head('Diário da Pessoa Idosa: registro diário de rotina e cuidados | Joyce Pereira TO',
                'Diário para imprimir com folha diária, ficha da pessoa idosa, cuidados fixos e quadro de alerta. Ajuda famílias, cuidadores e terapeutas a perceber mudanças cedo. De R$ 57,00 por R$ 27,90.',
                '/diario/', [produto]) + nav('/materiais/') + corpo + fim()
    salvar('/diario/', html)


# ---------------------------------------------------------------- conteúdos
def pagina_conteudos():
    corpo = f'''
<main class="page">
  <div class="wrap">
    <a class="back" href="/" data-back>← Voltar</a>
    <div class="page-hero" style="margin-bottom:32px">
      <span class="eyebrow">Conteúdos</span>
      <h1>Orientações para quem cuida de uma pessoa idosa</h1>
      <p class="lead">Matérias curtas, escritas por uma terapeuta ocupacional, sobre a rotina, a casa e o comportamento de pessoas idosas com alterações de memória.</p>
    </div>
    <div class="posts">
      {cartoes_artigos(ARTIGOS)}
    </div>
  </div>
</main>
'''
    html = head('Conteúdos sobre cuidado de idosos com demência | Joyce Pereira TO',
                'Orientações de terapia ocupacional para famílias e cuidadores: casa segura, novas atividades na rotina e síndrome do pôr do sol.',
                '/conteudos/') + nav('/conteudos/') + corpo + fim()
    salvar('/conteudos/', html)


def pagina_artigo(a):
    caminho = f'/conteudos/{a["slug"]}/'
    outros = [x for x in ARTIGOS if x['slug'] != a['slug']]
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": a['titulo'], "description": a['descricao'],
          "datePublished": a['data'], "dateModified": a['data'], "inLanguage": "pt-BR",
          "mainEntityOfPage": SITE + caminho, "image": SITE + '/assets/joyce-pereira-terapeuta-ocupacional-recife.jpg',
          "author": {"@type": "Person", "name": "Joyce Pereira", "jobTitle": "Terapeuta Ocupacional especialista em Gerontologia", "url": SITE + '/'},
          "publisher": {"@type": "Organization", "name": "Joyce Pereira | Terapeuta Ocupacional", "url": SITE + '/'}}
    corpo = f'''
<main class="page">
  <div class="wrap">
    <article class="artigo">
      <a class="back" href="/conteudos/" data-back>← Conteúdos</a>
      <div class="page-hero">
        <span class="eyebrow">{a["tag"]}</span>
        <h1>{a["titulo"]}</h1>
        <p class="lead">{a["resumo"]}</p>
        <div class="byline"><img src="/assets/joyce-pereira-avatar.jpg" alt="" width="44" height="44"><span><b>Joyce Pereira</b>Terapeuta ocupacional · Especialista em Gerontologia</span></div>
      </div>
      <div class="prose">
{a["corpo"]}
        <p class="aviso">Este conteúdo é informativo e não substitui a avaliação individual de um profissional de saúde.</p>
      </div>
      <div class="artigo-cta">
        <h2>{a["cta_titulo"]}</h2>
        <p>{a["cta_texto"]}</p>
        <a class="btn light" href="{zap_txt(a["cta_zap"])}" target="_blank" rel="noopener">Conversar pelo WhatsApp</a>
      </div>
      <div class="leia">
        <h2>Leia também</h2>
        <div class="posts">
          {cartoes_artigos(outros)}
        </div>
      </div>
    </article>
  </div>
</main>
'''
    html = head(a['titulo_seo'], a['descricao'], caminho, [ld], 'article') + nav('/conteudos/') + corpo + fim()
    salvar(caminho, html)


# ---------------------------------------------------------------- materiais de estimulação
KIT = ['25 propagandas antigas, uma por página, em formato A5',
       'Guia "Como usar" com o passo a passo da sessão',
       'Perguntas-guia por tipo de memória: reconhecimento, semântica, episódica e emoções',
       'Orientações para adaptar o material ao nível de cada pessoa',
       'Orientações para envolver a família e o cuidador',
       'Cuidados éticos na condução das conversas',
       'Sumário clicável por tema: alimentos, higiene, casa, saúde, comunicação e TV',
       'Arquivo PDF com download imediato',
       '<b style="color:var(--laranja-escuro);font-weight:500">Bônus:</b> jogo de cartas da memória']


def pagina_propagandas():
    itens = ''.join(f'<li>{k}</li>' for k in KIT)
    produto = {"@context": "https://schema.org", "@type": "Product",
               "name": "Propagandas antigas para lembrar e estimular conversas significativas",
               "description": "Material digital com 25 propagandas antigas, guia prático e jogo de cartas para estimular memória e interação com pessoas idosas.",
               "image": SITE + '/assets/propagandas-antigas-capa.jpg',
               "brand": {"@type": "Person", "name": "Joyce Pereira"},
               "offers": {"@type": "Offer", "price": "17.89", "priceCurrency": "BRL", "availability": "https://schema.org/InStock", "url": CHECKOUT_PROPAGANDAS}}
    corpo = f"""
<main class="page" id="propagandas">
  <div class="wrap">
    <a class="back" href="/materiais/" data-back>← Materiais</a>

    <section class="prod" aria-labelledby="p1" style="margin-top:8px">
      <img src="/assets/propagandas-antigas-capa.jpg" alt="Guia Propagandas antigas e cartas do jogo da memória" width="800" height="800">
      <div class="txt">
        <span class="tag" style="font-size:12px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--laranja-escuro)">PDF + jogo de cartas · Lançamento</span>
        <h1 id="p1" style="font-size:clamp(26px,3.4vw,36px);line-height:1.2">Propagandas antigas para lembrar e estimular conversas significativas</h1>
        <p>Propagandas de produtos que fizeram parte da vida de muita gente viram ponto de partida para lembrar histórias, reconhecer marcas e conversar. Um material simples de usar, impresso ou na tela, com um guia que mostra como conduzir cada encontro.</p>
        <div class="pill-row"><span>Memória episódica</span><span>Memória semântica</span><span>Interação</span><span>Comunicação</span></div>
        <div class="price"><s>R$ 39,90</s><b>R$ 17,89</b><span>Valor promocional de lançamento · pagamento único</span></div>
        <a class="btn" href="{CHECKOUT_PROPAGANDAS}" target="_blank" rel="noopener">Quero o material</a>
        <span class="safe">Compra segura pela Hotmart. O download é liberado assim que o pagamento é confirmado.</span>
      </div>
    </section>

    <div class="kit">
      <div class="dbox"><h3>O que vem no kit</h3><ul>{itens}</ul></div>
      <figure><img src="/assets/propagandas-antigas-baralho.jpg" alt="Cartas do jogo da memória com propagandas antigas" width="1200" height="800" loading="lazy"><figcaption>Bônus: jogo de cartas da memória</figcaption></figure>
    </div>

    <div class="diario-grid" style="margin-top:28px">
      <div class="dbox"><h3>Para terapeutas ocupacionais</h3><p>Um recurso pronto para sessões de reminiscência e estimulação cognitiva, com perguntas-guia organizadas por tipo de memória.</p></div>
      <div class="dbox"><h3>Para famílias e cuidadores</h3><p>Um jeito leve de puxar conversa, relembrar histórias e passar um tempo de qualidade com a pessoa idosa, seguindo o passo a passo do guia.</p></div>
      <div class="dbox"><h3>Feito por uma especialista</h3><p>Criado por Joyce Pereira, terapeuta ocupacional especialista em Gerontologia pela UNICAP, a partir da prática com pessoas idosas e suas famílias.</p></div>
    </div>

    <div class="diario-cta">
      <a class="btn" href="{CHECKOUT_PROPAGANDAS}" target="_blank" rel="noopener">Garantir o material por R$ 17,89</a>
      <span class="muted small">Dúvidas sobre o material? <a href="{zap_txt('Oi, Joyce! Tenho uma dúvida sobre o material Propagandas antigas.')}" target="_blank" rel="noopener" style="color:var(--laranja-escuro)">Fale comigo no WhatsApp</a>.</span>
    </div>

    <p class="muted small" style="text-align:center;margin-top:36px">Novos materiais de estimulação em breve. <a href="{INSTA}" target="_blank" rel="noopener" style="color:var(--laranja-escuro)">Acompanhe no Instagram</a>.</p>
  </div>
</main>
"""
    html = head('Propagandas antigas para estimulação cognitiva de idosos | Joyce Pereira TO',
                'Propagandas antigas para lembrar e estimular conversas: 25 propagandas, guia prático e jogo de cartas para estimular memória e interação com pessoas idosas. Material de Joyce Pereira, terapeuta ocupacional.',
                '/propagandas-antigas/', [produto]) + nav('/materiais/') + corpo + fim()
    salvar('/propagandas-antigas/', html)

PRODUTOS = [
    {'nome': 'Diário da Pessoa Idosa', 'sub': 'Registro diário de rotina e cuidados',
     'resumo': 'Folha diária com marcação Normal/Alterado, ficha da pessoa idosa e quadro de alerta, para perceber mudanças cedo.',
     'de': 'R$ 57,00', 'por': 'R$ 27,90', 'checkout': CHECKOUT_DIARIO, 'pagina': '/diario/', 'tag': 'PDF para imprimir', 'img': None},
    {'nome': 'Propagandas antigas', 'sub': 'Para lembrar e estimular conversas significativas',
     'resumo': '25 propagandas antigas, guia prático e jogo de cartas bônus para estimular a memória e a conversa.',
     'de': 'R$ 39,90', 'por': 'R$ 17,89', 'checkout': CHECKOUT_PROPAGANDAS, 'pagina': '/propagandas-antigas/', 'tag': 'PDF + jogo de cartas', 'img': '/assets/propagandas-antigas-capa.jpg'},
]


def pagina_materiais():
    slides = [
        ('<div class="slide-folha">' + folha_exemplo() + '</div>', 'Diário da Pessoa Idosa', 'Folha diária para registrar a rotina e os cuidados', '/diario/'),
        ('<img src="/assets/propagandas-antigas-capa.jpg" alt="Guia e cartas do material Propagandas antigas" width="800" height="800">', 'Propagandas antigas', 'Guia com 25 propagandas e jogo de cartas bônus', '/propagandas-antigas/'),
        ('<img src="/assets/propagandas-antigas-baralho.jpg" alt="Cartas do Baralho da Memória sobre a mesa" width="1200" height="800" loading="lazy">', 'Baralho da Memória', 'Bônus do material Propagandas antigas', '/propagandas-antigas/'),
    ]
    sl = ''.join(f'<figure class="slide" aria-roledescription="slide" aria-label="{n + 1} de {len(slides)}"><div class="slide-media">{m}</div>'
                 f'<figcaption><b>{t}</b><span>{d}</span><a href="{u}">Saiba mais →</a></figcaption></figure>'
                 for n, (m, t, d, u) in enumerate(slides))
    dots = ''.join(f'<button type="button" aria-label="Ir para o slide {n + 1}"></button>' for n in range(len(slides)))
    cards = ''
    for p in PRODUTOS:
        media = f'<img src="{p["img"]}" alt="" width="800" height="800" loading="lazy">' if p['img'] else f'<div class="mini-folha" aria-hidden="true">{folha_exemplo()}</div>'
        cards += f"""
      <article class="mcard">
        <a class="mcard-img" href="{p['pagina']}" tabindex="-1" aria-hidden="true">{media}</a>
        <div class="mcard-txt">
          <span class="tag">{p['tag']}</span>
          <h2>{p['nome']}</h2>
          <p class="sub">{p['sub']}</p>
          <p>{p['resumo']}</p>
          <div class="price"><s>{p['de']}</s><b>{p['por']}</b></div>
          <div class="mcard-btns">
            <a class="btn" href="{p['checkout']}" target="_blank" rel="noopener">Clique para comprar</a>
            <a class="btn ghost" href="{p['pagina']}">Clique para mais detalhes</a>
          </div>
        </div>
      </article>"""
    corpo = f"""
<main class="page" id="materiais">
  <div class="wrap">
    <div class="page-hero" style="margin-bottom:24px">
      <span class="eyebrow">Materiais para baixar</span>
      <h1>Materiais de estimulação e cuidado</h1>
      <p class="lead">Recursos autorais para usar com pessoas idosas em casa ou nas sessões. Feitos para terapeutas ocupacionais, famílias e cuidadores.</p>
    </div>

    <section class="carrossel" aria-roledescription="carrossel" aria-label="Fotos dos materiais">
      <div class="trilho" tabindex="0">{sl}</div>
      <button class="seta ant" type="button" aria-label="Slide anterior">‹</button>
      <button class="seta prox" type="button" aria-label="Próximo slide">›</button>
      <div class="pontos">{dots}</div>
    </section>

    <div class="mcards">{cards}
    </div>

    <p class="muted small" style="text-align:center;margin-top:36px">Compra segura pela Hotmart, com download liberado após a confirmação do pagamento. Novos materiais em breve: <a href="{INSTA}" target="_blank" rel="noopener" style="color:var(--laranja-escuro)">acompanhe no Instagram</a>.</p>
  </div>
</main>
"""
    html = head('Materiais para baixar: estimulação cognitiva e cuidado de idosos | Joyce Pereira TO',
                'Diário da Pessoa Idosa e Propagandas antigas: materiais em PDF para famílias, cuidadores e terapeutas ocupacionais estimularem e acompanharem pessoas idosas.',
                '/materiais/') + nav('/materiais/') + corpo + fim()
    salvar('/materiais/', html)

def sitemap():
    urls = ['/', '/conteudos/'] + [f'/conteudos/{a["slug"]}/' for a in ARTIGOS] + ['/materiais/', '/diario/', '/propagandas-antigas/', '/profissionais/', '/paciente/']
    corpo = ''.join(f'  <url><loc>{SITE}{u}</loc></url>\n' for u in urls)
    with open(os.path.join(RAIZ, 'sitemap.xml'), 'w', encoding='utf-8') as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{corpo}</urlset>\n')
    with open(os.path.join(RAIZ, 'robots.txt'), 'w', encoding='utf-8') as f:
        f.write(f'User-agent: *\nAllow: /\nDisallow: /_fonte/\n\nSitemap: {SITE}/sitemap.xml\n')
    print('ok sitemap/robots')


def css():
    with open(os.path.join(RAIZ, 'assets', 'estilo.css'), 'w', encoding='utf-8') as f:
        f.write(ler('estilo-base.css') + '\n' + ler('estilo-extra.css'))


if __name__ == '__main__':
    css()
    pagina_inicial()
    pagina_paciente()
    pagina_profissionais()
    pagina_diario()
    pagina_conteudos()
    pagina_materiais()
    pagina_propagandas()
    for art in ARTIGOS:
        pagina_artigo(art)
    sitemap()
