from Classes import Jacques, Peralde, Geofrey
from Sistemas import SistemaVirtude, GerenciadorFases
from Transicoes import TransicaoNarrativa, TEXTOS_TRANSICAO
from Musica import MusicaCombate
from EasterEgg import CodigoKonami, PortaSecreta
import pygame
import sys
import os
import math
import threading

try:
    import servidor_mobile
except Exception as e:
    servidor_mobile = None
    print(f"[controle mobile] módulo indisponível: {e}")


pygame.init()
pygame.joystick.init()


num_controles = pygame.joystick.get_count()
controle1 = None
controle2 = None

if num_controles > 0:
    controle1 = pygame.joystick.Joystick(0)
    controle1.init()
    print(f"Controle 1 conectado: {controle1.get_name()}")

if num_controles > 1:
    controle2 = pygame.joystick.Joystick(1)
    controle2.init()
    print(f"Controle 2 conectado: {controle2.get_name()}")

if num_controles == 0:
    print("Nenhum controle detectado. Iniciando jogo apenas no teclado.")


WIDTH = 1141
HEIGHT = 653


screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
pygame.display.set_caption("As sete velas a missão DeMolay")


tela_jogo = pygame.Surface((WIDTH, HEIGHT))

clock = pygame.time.Clock()
running = True

musica = MusicaCombate()


game_state = "menu"


OPCOES_MENU = ["JOGAR", "CONECTAR CONTROLE", "CRÉDITOS", "SAIR"]
opcao_selecionada = 0


COR_FUNDO_MENU   = (10, 5, 25)
COR_TITULO       = (220, 180, 60)
COR_TITULO_GLOW  = (255, 220, 80)
COR_BOTAO        = (200, 160, 50)
COR_BOTAO_HOVER  = (255, 215, 0)
COR_BOTAO_BG   = (30, 20, 50, 180)
COR_TEXTO_CRED   = (180, 160, 120)
COR_VELA         = (255, 200, 80)
COR_CREDITOS  = (0,0,0)


try:
    fonte_titulo  = pygame.font.SysFont("Georgia", 62, bold=True)
    fonte_subtit  = pygame.font.SysFont("Georgia", 22, italic=True)
    fonte_botao   = pygame.font.SysFont("Georgia", 28, bold=True)
    fonte_cred    = pygame.font.SysFont("Georgia", 26)
    fonte_cred_sm = pygame.font.SysFont("Georgia", 20)
    fonte_hud     = pygame.font.SysFont("Georgia", 20, bold=True)
    fonte_hud_sm  = pygame.font.SysFont("Georgia", 16)
    fonte_aviso   = pygame.font.SysFont("Georgia", 30, bold=True)
except:
    fonte_titulo  = pygame.font.Font(None, 72)
    fonte_subtit  = pygame.font.Font(None, 28)
    fonte_botao   = pygame.font.Font(None, 44)
    fonte_cred    = pygame.font.Font(None, 32)
    fonte_cred_sm = pygame.font.Font(None, 24)
    fonte_hud     = pygame.font.Font(None, 26)
    fonte_hud_sm  = pygame.font.Font(None, 20)
    fonte_aviso   = pygame.font.Font(None, 40)


caminho_imagem = "./IMG/templo.png"
try:
    fundo_menu_orig = pygame.image.load(caminho_imagem).convert()
    fundo_menu = pygame.transform.scale(fundo_menu_orig, (WIDTH, HEIGHT))
    escurece = pygame.Surface((WIDTH, HEIGHT))
    escurece.set_alpha(160)
    escurece.fill((0, 0, 0))
    fundo_menu.blit(escurece, (0, 0))
except Exception as e:
    print(f"Erro ao carregar o fundo do menu: {e}")
    fundo_menu = pygame.Surface((WIDTH, HEIGHT))
    for y in range(HEIGHT):
        t = y / HEIGHT
        r = int(10 * (1 - t) + 5 * t)
        g = int(5  * (1 - t) + 2 * t)
        b = int(40 * (1 - t) + 10 * t)
        pygame.draw.line(fundo_menu, (r, g, b), (0, y), (WIDTH, y))


def desenha_divisor(surface, y, largura=400):
    cx = WIDTH // 2
    pygame.draw.line(surface, COR_TITULO, (cx - largura // 2, y), (cx + largura // 2, y), 1)
    pygame.draw.circle(surface, COR_TITULO, (cx, y), 4)
    pygame.draw.circle(surface, COR_TITULO, (cx - largura // 2, y), 3)
    pygame.draw.circle(surface, COR_TITULO, (cx + largura // 2, y), 3)


def texto_centralizado(surface, texto, fonte, cor, y):
    surf = fonte.render(texto, True, cor)
    rect = surf.get_rect(center=(WIDTH // 2, y))
    surface.blit(surf, rect)
    return rect


def calcular_rects_menu():
    """Retângulos dos botões do menu principal (mesma ordem de OPCOES_MENU)."""
    rects = []
    for i in range(len(OPCOES_MENU)):
        rect = pygame.Rect(0, 0, 390, 54)
        rect.center = (WIDTH // 2, 270 + i * 68)
        rects.append(rect)
    return rects


def desenha_menu(surface, mouse_pos, tick):
    surface.blit(fundo_menu, (0, 0))


    sombra = fonte_titulo.render("As Sete Velas", True, (80, 60, 10))
    surface.blit(sombra, sombra.get_rect(center=(WIDTH // 2 + 3, 143)))
    texto_centralizado(surface, "As Sete Velas", fonte_titulo, COR_TITULO_GLOW, 140)

    subtit = fonte_subtit.render("A Missão DeMolay", True, (180, 160, 100))
    surface.blit(subtit, subtit.get_rect(center=(WIDTH // 2, 195)))

    desenha_divisor(surface, 230)


    rects_botoes = calcular_rects_menu()
    for i, opcao in enumerate(OPCOES_MENU):
        rect = rects_botoes[i]

        bg = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
        bg.fill(COR_BOTAO_BG)
        surface.blit(bg, rect.topleft)

        cor_borda = COR_BOTAO_HOVER if i == opcao_selecionada else COR_BOTAO
        pygame.draw.rect(surface, cor_borda, rect, 2, border_radius=4)

        label = fonte_botao.render(opcao, True, cor_borda)
        surface.blit(label, label.get_rect(center=rect.center))

    desenha_divisor(surface, 545, largura=300)

    return rects_botoes
conexao_mobile = {"url": None, "qr": None, "carregando": False, "erro": ""}


def abrir_tela_conectar():
    conexao_mobile["erro"] = ""
    if servidor_mobile is None:
        conexao_mobile["erro"] = "O arquivo servidor_mobile.py não foi encontrado."
        return
    ok, mensagem = servidor_mobile.dependencias_ok()
    if not ok:
        conexao_mobile["erro"] = mensagem
        return
    if conexao_mobile["url"] or conexao_mobile["carregando"]:
        return

    conexao_mobile["carregando"] = True

    def trabalho():
        try:
            conexao_mobile["url"] = servidor_mobile.iniciar_servidor()
        except Exception as e:
            conexao_mobile["erro"] = f"Não foi possível iniciar o servidor: {e}"
        finally:
            conexao_mobile["carregando"] = False

    threading.Thread(target=trabalho, daemon=True).start()


def desenha_conectar(surface, tick):
    surface.blit(fundo_menu, (0, 0))

    texto_centralizado(surface, "Conectar Controle", fonte_titulo, COR_TITULO_GLOW, 85)
    desenha_divisor(surface, 135, largura=500)

    url = conexao_mobile["url"]
    if url and conexao_mobile["qr"] is None and servidor_mobile is not None:
        conexao_mobile["qr"] = servidor_mobile.gerar_superficie_qrcode(url, 220)

    if conexao_mobile["erro"]:
        texto_centralizado(surface, conexao_mobile["erro"], fonte_cred_sm, (255, 120, 100), 300)
    elif conexao_mobile["carregando"] or not url:
        pontos = "." * (1 + (tick // 20) % 3)
        texto_centralizado(surface, "Preparando o servidor" + pontos, fonte_cred, COR_TEXTO_CRED, 300)
    else:
        texto_centralizado(surface, "Escaneie o QR code com a câmera do celular",
                           fonte_cred_sm, (220, 210, 190), 162)

        qr = conexao_mobile["qr"]
        if qr is not None:
            moldura = pygame.Rect(0, 0, qr.get_width() + 24, qr.get_height() + 24)
            moldura.center = (WIDTH // 2, 300)
            pygame.draw.rect(surface, (255, 255, 255), moldura, border_radius=6)
            surface.blit(qr, qr.get_rect(center=moldura.center))
            y_url = moldura.bottom + 24
        else:
            texto_centralizado(surface, "(instale 'qrcode[pil]' para ver o QR code)",
                               fonte_hud_sm, (200, 160, 120), 300)
            y_url = 340
        texto_centralizado(surface, url, fonte_cred_sm, COR_TITULO, y_url)

        if servidor_mobile.celular_esta_conectado():
            texto_centralizado(surface, "Celular conectado!", fonte_cred, (120, 220, 140), y_url + 36)
        else:
            texto_centralizado(surface, "Aguardando o celular...", fonte_cred_sm, COR_TEXTO_CRED, y_url + 36)

        dica = ("Celular e computador precisam estar na mesma rede Wi-Fi."
                if "ngrok" not in url else "Link público via ngrok: funciona em qualquer rede.")
        texto_centralizado(surface, dica, fonte_hud_sm, (150, 140, 110), y_url + 66)

    desenha_divisor(surface, HEIGHT - 80, largura=400)
    rect_voltar = pygame.Rect(0, 0, 120, 30)
    rect_voltar.center = (WIDTH // 2, HEIGHT - 50)
    label_v = fonte_botao.render("VOLTAR", True, COR_BOTAO)
    surface.blit(label_v, label_v.get_rect(center=rect_voltar.center))
    return rect_voltar


def desenha_creditos(surface, tick):
    surface.fill(COR_CREDITOS)

    texto_centralizado(surface, "Créditos", fonte_titulo, COR_TITULO, 80)
    desenha_divisor(surface, 130, largura=500)

    creditos = [
        ("Desenvolvimento", ""),
        ("Programação", "João Felipe"),
        ("Arte & Design", "Mariana Sophia"),
        ("", ""),
        ("Música & Sons", ""),
        ("Trilha Sonora", "Mariana Sophia"),
        ("", ""),
        ("", ""),
        ("Versão 1.0  •  2026", ""),
    ]

    y_base = 175
    for titulo, nome in creditos:
        if titulo == "" and nome == "":
            y_base += 12
            continue
        if nome == "":
            t = fonte_cred.render(titulo, True, COR_TITULO)
            surface.blit(t, t.get_rect(center=(WIDTH // 2, y_base + 26)))
            y_base += 52
        else:
            t_label = fonte_cred_sm.render(titulo + ":", True, (140, 120, 80))
            t_nome  = fonte_cred_sm.render(nome, True, COR_TEXTO_CRED)
            surface.blit(t_label, t_label.get_rect(right=WIDTH // 2 - 10, centery=y_base))
            surface.blit(t_nome,  t_nome.get_rect(left=WIDTH // 2 + 10,  centery=y_base))
            y_base += 34

    desenha_divisor(surface, HEIGHT - 80, largura=400)

    rect_voltar = pygame.Rect(0, 0, 120, 30)
    rect_voltar.center = (WIDTH // 2, HEIGHT - 50)

    label_v = fonte_botao.render("VOLTAR", True, COR_BOTAO)
    surface.blit(label_v, label_v.get_rect(center=rect_voltar.center))

    return rect_voltar


def desenha_hud(surface, jogador, virtude, gerenciador_fases, pontuacao):

    painel = pygame.Surface((WIDTH, 78), pygame.SRCALPHA)
    painel.fill((10, 5, 20, 170))
    surface.blit(painel, (0, 0))


    nome_fase = f"Fase {gerenciador_fases.numero_fase}/3 - {gerenciador_fases.fase.nome}"
    txt_fase = fonte_hud.render(nome_fase, True, COR_TITULO_GLOW)
    surface.blit(txt_fase, (20, 10))


    txt_pontos = fonte_hud_sm.render(f"Pontuação: {pontuacao}", True, (220, 220, 220))
    surface.blit(txt_pontos, (20, 36))


    barra_x, barra_y, barra_w, barra_h = WIDTH // 2 - 160, 14, 320, 18
    exigencia = virtude.exigencia_atual(gerenciador_fases.numero_fase)
    pygame.draw.rect(surface, (40, 30, 10), (barra_x, barra_y, barra_w, barra_h), border_radius=4)
    proporcao = virtude.pontos / virtude.VIRTUDE_MAXIMA
    cor_virtude = (220, 190, 60) if virtude.pontos >= exigencia else (200, 70, 60)
    pygame.draw.rect(surface, cor_virtude, (barra_x, barra_y, int(barra_w * proporcao), barra_h), border_radius=4)

    marcador_x = barra_x + int(barra_w * (exigencia / virtude.VIRTUDE_MAXIMA))
    pygame.draw.line(surface, (255, 255, 255), (marcador_x, barra_y - 2), (marcador_x, barra_y + barra_h + 2), 2)
    pygame.draw.rect(surface, COR_TITULO, (barra_x, barra_y, barra_w, barra_h), 1, border_radius=4)
    txt_virtude = fonte_hud_sm.render(f"Virtude: {virtude.pontos}/{virtude.VIRTUDE_MAXIMA}  (min. {exigencia})",
                                       True, (240, 230, 210))
    surface.blit(txt_virtude, txt_virtude.get_rect(center=(WIDTH // 2, barra_y + barra_h + 14)))


    velas_txt = fonte_hud_sm.render(f"Velas acesas: {virtude.velas_acesas}/7", True, COR_VELA)
    surface.blit(velas_txt, velas_txt.get_rect(right=WIDTH - 20, top=10))


    vida_jacques = fonte_hud_sm.render(f"{jogador.nome}: {jogador.vida}/{jogador.vida_maxima}", True, (220, 220, 220))
    surface.blit(vida_jacques, vida_jacques.get_rect(right=WIDTH - 20, top=36))


    inimigos_vivos = gerenciador_fases.inimigos_vivos()
    if inimigos_vivos:
        inimigo = inimigos_vivos[0]
        progresso = fonte_hud_sm.render(
            f"{inimigo.nome}: honra {int(inimigo.progresso_virtude)}/{inimigo.pontos_virtude_necessarios}",
            True, (220, 220, 220))
        surface.blit(progresso, progresso.get_rect(right=WIDTH - 20, top=56))


    if gerenciador_fases.estado == gerenciador_fases.ESTADO_VIRTUDE_INSUFICIENTE:
        aviso = fonte_hud_sm.render(gerenciador_fases.mensagem, True, (255, 120, 100))
        surface.blit(aviso, aviso.get_rect(center=(WIDTH // 2, HEIGHT - 24)))


def desenha_tela_final(surface, titulo, cor_titulo, mensagem):
    veu = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    veu.fill((0, 0, 0, 190))
    surface.blit(veu, (0, 0))

    texto_centralizado(surface, titulo, fonte_titulo, cor_titulo, HEIGHT // 2 - 60)
    texto_centralizado(surface, mensagem, fonte_cred_sm, (220, 210, 200), HEIGHT // 2)
    texto_centralizado(surface, "Pressione ENTER para voltar ao menu", fonte_hud_sm,
                        (200, 190, 180), HEIGHT // 2 + 50)


# ---------------------------------------------------------------- TUTORIAL
try:
    fonte_tut = pygame.font.SysFont("Georgia", 18)
except Exception:
    fonte_tut = pygame.font.Font(None, 24)

TUTORIAL_CONTROLES = [
    ("Mover",   "Setas esquerda/direita, ou A/D"),
    ("Pular",   "Seta para cima, ou W"),
    ("Agachar", "Seta para baixo, ou S"),
    ("Atacar",  "Barra de espaço, ou clique esquerdo do mouse"),
    ("Menu",    "ESC"),
]
TUTORIAL_EXTRAS = [
    "Controle: analógico move e agacha, A ataca, B pula, Start volta ao menu.",
    "Celular: use os botões da tela (CONECTAR CONTROLE no menu).",
]
TUTORIAL_REGRAS = [
    "Sua barra de Virtude começa em 100. Se chegar a zero, você perde.",
    "Ataque o inimigo de frente, com honra: cada golpe dá +3 de Virtude e enche a barra de honra "
    "dele. Só assim ele é derrotado (+8 de Virtude e uma vela acesa).",
    "Atacar pelas costas, quando o inimigo está de costas para você, custa 10 de Virtude e não "
    "enche a honra dele.",
    "Para avançar de fase, derrote o inimigo com a Virtude acima do mínimo, marcado pela linha "
    "branca na barra: 40, 55 e 70 nas fases 1, 2 e 3.",
    "Cada fase tem um cavaleiro diferente, sempre com a vida cheia. Se a vida acabar, é derrota.",
]


def quebrar_texto(texto, fonte, largura_max):
    linhas, atual = [], ""
    for palavra in texto.split():
        tentativa = f"{atual} {palavra}" if atual else palavra
        if atual and fonte.size(tentativa)[0] > largura_max:
            linhas.append(atual)
            atual = palavra
        else:
            atual = tentativa
    if atual:
        linhas.append(atual)
    return linhas


def rect_botao_tutorial():
    rect = pygame.Rect(0, 0, 190, 36)
    rect.center = (WIDTH // 2, HEIGHT - 50)
    return rect


def desenha_painel_tutorial(surface, rect, titulo):
    painel = pygame.Surface(rect.size, pygame.SRCALPHA)
    painel.fill(COR_BOTAO_BG)
    surface.blit(painel, rect.topleft)
    pygame.draw.rect(surface, COR_BOTAO, rect, 1, border_radius=4)
    surface.blit(fonte_botao.render(titulo, True, COR_TITULO_GLOW), (rect.x + 20, rect.y + 12))


def desenha_tutorial(surface, mouse_pos, tick):
    surface.blit(fundo_menu, (0, 0))

    texto_centralizado(surface, "Como Jogar", fonte_titulo, COR_TITULO_GLOW, 70)
    desenha_divisor(surface, 118, largura=500)

    # --- painel esquerdo: controles
    esq = pygame.Rect(50, 132, 490, 432)
    desenha_painel_tutorial(surface, esq, "Controles")
    y = esq.y + 62
    for acao, teclas in TUTORIAL_CONTROLES:
        surface.blit(fonte_hud.render(acao, True, COR_BOTAO_HOVER), (esq.x + 20, y))
        linhas = quebrar_texto(teclas, fonte_tut, esq.width - 150 - 20)
        for i, linha in enumerate(linhas):
            surface.blit(fonte_tut.render(linha, True, (225, 215, 195)), (esq.x + 150, y + 1 + i * 22))
        y += max(34, len(linhas) * 22 + 12)
    y += 8
    pygame.draw.line(surface, COR_BOTAO, (esq.x + 20, y), (esq.right - 20, y), 1)
    y += 14
    for extra in TUTORIAL_EXTRAS:
        for linha in quebrar_texto(extra, fonte_tut, esq.width - 40):
            surface.blit(fonte_tut.render(linha, True, COR_TEXTO_CRED), (esq.x + 20, y))
            y += 22
        y += 8

    # --- painel direito: virtude e honra
    dir_ = pygame.Rect(580, 132, 511, 432)
    desenha_painel_tutorial(surface, dir_, "Virtude e Honra")
    y = dir_.y + 62
    for regra in TUTORIAL_REGRAS:
        linhas = quebrar_texto(regra, fonte_tut, dir_.width - 40 - 18)
        pygame.draw.circle(surface, COR_VELA, (dir_.x + 27, y + 10), 4)
        for i, linha in enumerate(linhas):
            surface.blit(fonte_tut.render(linha, True, (225, 215, 195)), (dir_.x + 42, y + i * 22))
        y += len(linhas) * 22 + 10

    # --- botão COMEÇAR
    desenha_divisor(surface, HEIGHT - 80, largura=400)
    rect_botao = rect_botao_tutorial()
    sobre = rect_botao.collidepoint(mouse_pos)
    brilho = 0.5 + 0.5 * math.sin(tick * 0.08)
    cor = COR_BOTAO_HOVER if sobre else (
        int(COR_BOTAO[0] + 40 * brilho), int(COR_BOTAO[1] + 40 * brilho), int(COR_BOTAO[2] + 20 * brilho))
    pygame.draw.rect(surface, cor, rect_botao, 2, border_radius=4)
    label = fonte_botao.render("COMEÇAR", True, cor)
    surface.blit(label, label.get_rect(center=rect_botao.center))
    dica = fonte_hud_sm.render("ENTER, ESPAÇO ou clique em COMEÇAR     ESC volta ao menu",
                                True, (150, 140, 110))
    surface.blit(dica, dica.get_rect(center=(WIDTH // 2, HEIGHT - 18)))
    return rect_botao


LIMITES_CENA = pygame.Rect(20, 95, WIDTH - 40, HEIGHT - 130)

jogador = None
virtude = None
gerenciador_fases = None
pontuacao = 0
transicao = None  # TransicaoNarrativa ativa (None = jogo liberado)
konami = CodigoKonami()
porta_secreta = None  # animação do easter egg ativa


# Personagem jogável de cada fase: Fase 1 = templário preto e branco (Peralde),
# Fase 2 = o outro templário (Geofrey), Fase 3 = Jacques (contra o Rei).
JOGADOR_POR_FASE = {1: Peralde, 2: Geofrey, 3: Jacques}


def criar_jogador_da_fase(numero_fase):
    """Cria um personagem NOVO para a fase, já com a vida 100% cheia."""
    classe = JOGADOR_POR_FASE.get(numero_fase, Jacques)
    novo_jogador = classe(x=LIMITES_CENA.left + 60, y=LIMITES_CENA.centery)
    novo_jogador.direcao = "direita"
    return novo_jogador


def avancar_fase_e_trocar_jogador():
    """Roda quando a tela está preta: carrega a próxima fase e troca o personagem."""
    global jogador
    fase_antes = gerenciador_fases.indice_fase
    gerenciador_fases.avancar_apos_transicao()
    if gerenciador_fases.indice_fase != fase_antes:
        jogador = criar_jogador_da_fase(gerenciador_fases.numero_fase)


def reiniciar_combate():
    global jogador, virtude, gerenciador_fases, pontuacao, transicao, porta_secreta
    transicao = None
    porta_secreta = None
    konami.reiniciar()

    jogador = criar_jogador_da_fase(1)

    virtude = SistemaVirtude()
    gerenciador_fases = GerenciadorFases(WIDTH, HEIGHT)
    pontuacao = 0

    if servidor_mobile is not None:
        servidor_mobile.consumir_eventos()


def ativar_opcao_menu(indice):
    global game_state, running
    opcao = OPCOES_MENU[indice]
    if opcao == "JOGAR":
        reiniciar_combate()
        game_state = "tutorial"  # tutorial de como jogar; depois dele vem a TRANSIÇÃO 1
    elif opcao == "CONECTAR CONTROLE":
        abrir_tela_conectar()
        game_state = "conectar"
    elif opcao == "CRÉDITOS":
        game_state = "creditos"
    elif opcao == "SAIR":
        running = False


def comecar_apos_tutorial():
    """Sai do tutorial e dispara a TRANSIÇÃO 1 (texto de Jacques) antes da Fase 1."""
    global game_state
    game_state = "jogando"
    iniciar_transicao(0)


QUADRO_DE_IMPACTO = 0.55


def _aplicar_ataques_jogador(atacante, alvos):
    global pontuacao
    if not atacante.esta_vivo() or not atacante.atacando or atacante.golpe_ja_aplicado:
        return
    if atacante.fracao_animacao_ataque() < QUADRO_DE_IMPACTO:
        return

    acertou_alguem = False
    for alvo in alvos:
        if not alvo.esta_vivo():
            continue
        if atacante.rect_ataque.colliderect(alvo.rect):
            acertou_alguem = True
            resultado = virtude.registrar_golpe(atacante, alvo)
            vida_antes = alvo.vida
            alvo.golpe_virtuoso(atacante.forca, honrado=(resultado == "honrado"),
                                origem_x=atacante.rect.centerx)
            if vida_antes > 0 and not alvo.esta_vivo():
                pontuacao += alvo.pontos
                virtude.registrar_derrota_inimigo(inimigo_atacado_pelas_costas=(resultado == "pelas_costas"))

    if acertou_alguem:
        atacante.golpe_ja_aplicado = True


def _aplicar_ataques_inimigo(atacantes, alvos):
    for atacante in atacantes:
        if not atacante.esta_vivo() or not atacante.atacando or atacante.golpe_ja_aplicado:
            continue
        if atacante.fracao_animacao_ataque() < QUADRO_DE_IMPACTO:
            continue

        acertou_alguem = False
        for alvo in alvos:
            if not alvo.esta_vivo():
                continue
            if atacante.rect_ataque.colliderect(alvo.rect):
                acertou_alguem = True
                alvo.sofrer_dano(atacante.forca, origem_x=atacante.rect.centerx)

        if acertou_alguem:
            atacante.golpe_ja_aplicado = True


def iniciar_transicao(indice, ao_ficar_preto=None):
    """Cria a transição narrativa `indice` (0 a 3 em TEXTOS_TRANSICAO).

    Guarda uma cópia do último quadro desenhado para escurecer a tela sem corte seco.
    """
    global transicao
    transicao = TransicaoNarrativa(
        TEXTOS_TRANSICAO[indice],
        (WIDTH, HEIGHT),
        fundo_anterior=tela_jogo.copy(),
        desenhar_cena_nova=desenhar_combate,
        ao_ficar_preto=ao_ficar_preto,
    )


def iniciar_transicao_de_fase_se_necessario():
    """TRANSIÇÕES 2, 3 e 4: dispara quando o gerenciador acabou de concluir uma fase.

    Fase 1 concluída -> texto 2, fase 2 -> texto 3, fase 3 (vitória) -> texto 4.
    O gerenciador permanece em ESTADO_TRANSICAO até a transição chamar
    avancar_apos_transicao, então não há como disparar duas vezes nem iniciar
    a fase seguinte antes da hora.
    """
    if transicao is not None or gerenciador_fases is None:
        return
    if gerenciador_fases.estado == gerenciador_fases.ESTADO_TRANSICAO:
        iniciar_transicao(gerenciador_fases.numero_fase,
                          ao_ficar_preto=avancar_fase_e_trocar_jogador)


def atualizar_transicao(dt, eventos):
    """Enquanto há transição, o gameplay não roda: só ela recebe os eventos."""
    global transicao
    transicao.tratar_eventos(eventos)
    if servidor_mobile is not None:
        # O botão de ataque do celular avança a cena; os demais toques são descartados.
        if "atacar" in servidor_mobile.consumir_eventos():
            transicao.avancar()
    transicao.atualizar(dt)
    if not transicao.ativa:
        transicao = None


def entrar_na_sala_secreta():
    """Recomeça a Fase 2 (mesmos lutadores, posições iniciais) na sala especial."""
    global jogador
    jogador = criar_jogador_da_fase(2)
    gerenciador_fases.inimigos = gerenciador_fases.fase.criar_inimigos()
    gerenciador_fases.fundo_atual = PortaSecreta.carregar_sala((WIDTH, HEIGHT))


def verificar_konami(dt, eventos, acoes_celular, movimento_celular):
    """Só vale no início da Fase 2, antes do primeiro golpe. Devolve True se abriu a porta."""
    global porta_secreta
    if gerenciador_fases.numero_fase != 2 or gerenciador_fases.estado != gerenciador_fases.ESTADO_COMBATE:
        return False
    luta_comecou = any(p.tempo_invencivel > 0 for p in [jogador, *gerenciador_fases.inimigos])
    if not konami.atualizar(dt, eventos, acoes_celular, movimento_celular, luta_comecou):
        return False
    cena = pygame.Surface((WIDTH, HEIGHT))
    desenhar_combate(cena)
    porta_secreta = PortaSecreta((WIDTH, HEIGHT), cena, entrar_na_sala_secreta, desenhar_combate)
    return True


def atualizar_combate(dt, teclas, eventos):
    if gerenciador_fases is None:
        return

    if gerenciador_fases.estado in (gerenciador_fases.ESTADO_VITORIA, gerenciador_fases.ESTADO_DERROTA):
        if jogador:
            jogador.atualizar(dt)
        for inimigo in gerenciador_fases.inimigos:
            inimigo.atualizar(dt)
        return


    dx = 0.0
    if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
        dx -= 1
    if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
        dx += 1

    agachar_pressionado = bool(teclas[pygame.K_DOWN] or teclas[pygame.K_s])

    # Celular: soma-se ao teclado/mouse/joystick
    acoes_celular, movimento_mobile = [], {}
    if servidor_mobile is not None:
        movimento_mobile = servidor_mobile.obter_estado_movimento()
        acoes_celular = list(servidor_mobile.consumir_eventos())

    if verificar_konami(dt, eventos, acoes_celular, movimento_mobile):
        return

    if movimento_mobile:
        if movimento_mobile["esquerda"]:
            dx -= 1
        if movimento_mobile["direita"]:
            dx += 1
        if movimento_mobile["agachar"]:
            agachar_pressionado = True

    if controle1:
        try:
            eixo_x = controle1.get_axis(0)
            if abs(eixo_x) > 0.25:
                dx += eixo_x
            eixo_y = controle1.get_axis(1)
            if eixo_y > 0.5:
                agachar_pressionado = True
        except Exception:
            pass

    if jogador and jogador.esta_vivo():
        if agachar_pressionado:
            jogador.agachar(True)
        else:
            jogador.agachar(False)
            jogador.mover_horizontal(dx, dt, LIMITES_CENA)
            if dx == 0 and jogador.estado == "andando":
                jogador.estado = "parado"


    for event in eventos:
        if jogador is None or not jogador.esta_vivo():
            continue
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                jogador.atacar()
            elif event.key in (pygame.K_UP, pygame.K_w):
                jogador.pular()
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            jogador.atacar()
        elif event.type == pygame.JOYBUTTONDOWN and controle1 and event.instance_id == controle1.get_instance_id():
            if event.button == 0:
                jogador.atacar()
            elif event.button == 1:
                jogador.pular()

    for acao in acoes_celular:
        if jogador is None or not jogador.esta_vivo():
            continue
        if acao == "atacar":
            jogador.atacar()
        elif acao == "pular":
            jogador.pular()

    if jogador:
        jogador.atualizar(dt)
    for inimigo in gerenciador_fases.inimigos:
        inimigo.atualizar(dt)


    alvos_do_inimigo = [jogador] if jogador is not None else []
    for inimigo in gerenciador_fases.inimigos_vivos():
        inimigo.atualizar_ia(dt, alvos_do_inimigo, LIMITES_CENA)


    if jogador is not None:
        _aplicar_ataques_jogador(jogador, gerenciador_fases.inimigos_vivos())

    if jogador is not None:
        _aplicar_ataques_inimigo(gerenciador_fases.inimigos_vivos(), [jogador])


    if jogador and not jogador.esta_vivo():
        gerenciador_fases.estado = gerenciador_fases.ESTADO_DERROTA
        gerenciador_fases.mensagem = f"{jogador.nome} caiu em combate..."
        return


    gerenciador_fases.atualizar(dt, virtude)


def desenhar_combate(surface):
    gerenciador_fases.desenhar_fundo(surface)

    personagens = list(gerenciador_fases.inimigos) + ([jogador] if jogador else [])

    personagens.sort(key=lambda p: p.y + p.altura)
    for personagem in personagens:
        if personagem.esta_vivo() or personagem.estado == "morrendo":
            personagem.desenhar(surface)

    desenha_hud(surface, jogador, virtude, gerenciador_fases, pontuacao)

    if gerenciador_fases.estado == gerenciador_fases.ESTADO_VITORIA:
        desenha_tela_final(surface, "Vitória!", COR_VELA,
                            "As sete velas foram acesas. As virtudes de Jacques DeMolay prevaleceram.")
    elif gerenciador_fases.estado == gerenciador_fases.ESTADO_DERROTA:
        desenha_tela_final(surface, "Derrota", (200, 60, 50), gerenciador_fases.mensagem)


tick = 0

while running:
    dt = clock.tick(60) / 1000.0
    mouse_pos = pygame.mouse.get_pos()


    janela_w, janela_h = screen.get_size()
    escala_w = janela_w / WIDTH
    escala_h = janela_h / HEIGHT
    escala   = min(escala_w, escala_h)
    novo_w   = int(WIDTH  * escala)
    novo_h   = int(HEIGHT * escala)
    pos_x    = (janela_w - novo_w) // 2
    pos_y    = (janela_h - novo_h) // 2

    if escala > 0:
        mouse_interno = (
            (mouse_pos[0] - pos_x) / escala,
            (mouse_pos[1] - pos_y) / escala,
        )
    else:
        mouse_interno = (0, 0)


    eventos = pygame.event.get()
    for event in eventos:
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.VIDEORESIZE:
            screen = pygame.display.set_mode((event.w, event.h), pygame.RESIZABLE)


        if event.type == pygame.KEYDOWN:
            if game_state == "menu":
                if event.key in (pygame.K_UP, pygame.K_w):
                    opcao_selecionada = (opcao_selecionada - 1) % len(OPCOES_MENU)
                elif event.key in (pygame.K_DOWN, pygame.K_s):
                    opcao_selecionada = (opcao_selecionada + 1) % len(OPCOES_MENU)
                elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    ativar_opcao_menu(opcao_selecionada)

            elif game_state in ("creditos", "conectar"):
                if event.key == pygame.K_ESCAPE:
                    game_state = "menu"

            elif game_state == "tutorial":
                if event.key == pygame.K_ESCAPE:
                    game_state = "menu"
                elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    comecar_apos_tutorial()

            elif game_state == "jogando":
                if event.key == pygame.K_ESCAPE:
                    game_state = "menu"
                elif event.key == pygame.K_RETURN and transicao is None and gerenciador_fases is not None and \
                        gerenciador_fases.estado in (gerenciador_fases.ESTADO_VITORIA,
                                                      gerenciador_fases.ESTADO_DERROTA):
                    game_state = "menu"


        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if game_state == "menu":
                for i, rect in enumerate(calcular_rects_menu()):
                    if rect.collidepoint(mouse_interno):
                        opcao_selecionada = i
                        ativar_opcao_menu(i)
                        break

            elif game_state == "creditos":
                rect_v = desenha_creditos(tela_jogo, tick)
                if rect_v.collidepoint(mouse_interno):
                    game_state = "menu"

            elif game_state == "conectar":
                rect_v = desenha_conectar(tela_jogo, tick)
                if rect_v.collidepoint(mouse_interno):
                    game_state = "menu"

            elif game_state == "tutorial":
                if rect_botao_tutorial().collidepoint(mouse_interno):
                    comecar_apos_tutorial()


        if event.type == pygame.JOYBUTTONDOWN:
            if controle1 and event.instance_id == controle1.get_instance_id():
                if game_state == "menu":
                    if event.button == 0:
                        ativar_opcao_menu(opcao_selecionada)
                elif game_state in ("creditos", "conectar"):
                    if event.button == 1:
                        game_state = "menu"
                elif game_state == "tutorial":
                    if event.button == 0:
                        comecar_apos_tutorial()
                    elif event.button == 1:
                        game_state = "menu"
                elif game_state == "jogando":
                    if event.button == 7:
                        game_state = "menu"


            elif controle2 and event.instance_id == controle2.get_instance_id():
                if game_state == "menu":
                    if event.button == 0:
                        ativar_opcao_menu(opcao_selecionada)
                elif game_state in ("creditos", "conectar"):
                    if event.button == 1:
                        game_state = "menu"
                elif game_state == "tutorial":
                    if event.button == 0:
                        comecar_apos_tutorial()
                    elif event.button == 1:
                        game_state = "menu"
                elif game_state == "jogando":
                    if event.button == 9:
                        game_state = "menu"

        if event.type == pygame.JOYHATMOTION:
            if game_state == "menu":
                if controle1 and event.instance_id == controle1.get_instance_id():
                    if event.value == (0, 1):
                        opcao_selecionada = (opcao_selecionada - 1) % len(OPCOES_MENU)
                    elif event.value == (0, -1):
                        opcao_selecionada = (opcao_selecionada + 1) % len(OPCOES_MENU)
                elif controle2 and event.instance_id == controle2.get_instance_id():
                    if event.value == (0, 1):
                        opcao_selecionada = (opcao_selecionada - 1) % len(OPCOES_MENU)
                    elif event.value == (0, -1):
                        opcao_selecionada = (opcao_selecionada + 1) % len(OPCOES_MENU)


    if game_state == "menu":
        desenha_menu(tela_jogo, mouse_interno, tick)

    elif game_state == "creditos":
        desenha_creditos(tela_jogo, tick)

    elif game_state == "conectar":
        desenha_conectar(tela_jogo, tick)

    elif game_state == "tutorial":
        desenha_tutorial(tela_jogo, mouse_interno, tick)
        if servidor_mobile is not None and "atacar" in servidor_mobile.consumir_eventos():
            comecar_apos_tutorial()

    elif game_state == "jogando":
        if transicao is not None:
            atualizar_transicao(dt, eventos)
        elif porta_secreta is not None:
            porta_secreta.atualizar(dt)
            if servidor_mobile is not None:
                servidor_mobile.consumir_eventos()  # toques durante a animação são descartados
            if not porta_secreta.ativa:
                porta_secreta = None
        else:
            teclas = pygame.key.get_pressed()
            atualizar_combate(dt, teclas, eventos)

        if transicao is not None:
            transicao.desenhar(tela_jogo)
        elif porta_secreta is not None:
            porta_secreta.desenhar(tela_jogo)
        else:
            desenhar_combate(tela_jogo)
            iniciar_transicao_de_fase_se_necessario()


    # Música: só toca enquanto há luta (sem transição, sem menu, sem tela de vitória/derrota).
    em_luta = (game_state == "jogando" and transicao is None and gerenciador_fases is not None
               and gerenciador_fases.estado in (gerenciador_fases.ESTADO_COMBATE,
                                                gerenciador_fases.ESTADO_VIRTUDE_INSUFICIENTE))
    musica.definir(gerenciador_fases.numero_fase if em_luta else None)
    musica.atualizar(dt)

    tela_redimensionada = pygame.transform.scale(tela_jogo, (novo_w, novo_h))
    screen.fill((0, 0, 0))
    screen.blit(tela_redimensionada, (pos_x, pos_y))

    pygame.display.flip()
    tick += 1


pygame.quit()
sys.exit()
