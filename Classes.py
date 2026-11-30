import os
import math
import random
import pygame

LARGURA_FRAME = 128
ALTURA_FRAME = 128


GRAVIDADE = 1800.0
IMPULSO_PULO = 620.0
FATOR_ALTURA_AGACHADO = 0.55

DIR_BASE = os.path.dirname(os.path.abspath(__file__))

DIR_IMG = os.path.join(DIR_BASE, "IMG")

CONFIG_SPRITES = {
    "cavaleiro": {
        "arquivos": {
            "andar": "walk.png",
            "correr": "run.png",
            "pular": "jump.png",
            "machucado": "hurt.png",
            "morrer": "dead.png",
            "defender": "protect.png",
            "ataque1": "attack.1.png",
            "ataque2": "attack.2.png",
            "ataque3": "attack.3.png",
            "ataque4": "attack.4.png",
        },
    },
    "jacques": {
        "arquivos": {
            "andar": "walk.png",
            "correr": "run.png",
            "pular": "jump.png",
            "morrer": "dead.png",
            "defender": "protect.png",
            "ataque1": "attack01.png",
            "ataque2": "attack02.png",
            "ataque3": "attack03.png",
        },
        "recortes": {
            "andar":    [(11, 186), (209, 395), (410, 595), (612, 796),
                         (805, 977), (994, 1171), (1194, 1375), (1389, 1563)],
            "correr":   [(16, 199), (218, 401), (418, 595), (616, 791),
                         (812, 998), (1018, 1186), (1208, 1385), (1404, 1581)],
            "pular":    [(273, 422), (484, 612), (661, 833), (864, 1015),
                         (1048, 1193), (1206, 1359), (1385, 1551)],
            "morrer":   [(30, 194), (242, 416), (445, 622), (629, 823),
                         (832, 1008), (1027, 1269), (1302, 1582)],
            "defender": [(42, 314)],
            "ataque1":  [(10, 257), (315, 583), (599, 917), (943, 1263), (1264, 1591)],
            "ataque2":  [(14, 276), (327, 619), (677, 1175), (1236, 1585)],
            "ataque3":  [(7, 197), (239, 435), (454, 657), (672, 909),
                         (910, 1179), (1180, 1409), (1410, 1599)],
        },
        "escalas": {
            "andar": 1.0, "correr": 1.05, "pular": 1.1, "morrer": 0.95,
            "defender": 0.7, "ataque1": 0.65, "ataque2": 0.65, "ataque3": 1.0,
        },
        "substitutos": {
            "machucado": ("defender", 4),
            "ataque4": ("ataque3", 1),
        },
    },
    "templarioPretoBranco": {
        "arquivos": {
            "andar": "walk.png",
            "correr": "run.png",
            "pular": "jump.png",
            "machucado": "hurt.png",
            "morrer": "dead.png",
            "defender": "protect.png",
            "ataque1": "attack01.png",
            "ataque2": "attack02.png",
            "ataque3": "attack03.png",
            "ataque4": "attack04.png",
        },
        "recortes": {
            "andar": [(57, 179), (271, 387), (486, 600), (685, 800), (891, 1019),
                (1111, 1235), (1333, 1448), (1511, 1638), (1728, 1858)],
            "correr": [(32, 179), (244, 394), (455, 598), (662, 807), (863, 1023),
                (1073, 1238), (1295, 1450), (1511, 1664), (1718, 1866)],
            "pular": [(373, 508), (590, 715), (793, 916), (1003, 1128), (1212, 1342), (1421, 1548)],
            "machucado": [(610, 785), (859, 1023), (1119, 1310)],
            "morrer": [(328, 511), (588, 783), (828, 1047), (1077, 1339), (1358, 1616)],
            "defender": [(210, 373), (455, 671), (718, 910), (988, 1202), (1255, 1474), (1529, 1738)],
            "ataque1": [(75, 282), (314, 495), (534, 726), (818, 973),
                (1044, 1253), (1271, 1511), (1537, 1768)],
            "ataque2": [(192, 380), (449, 666), (728, 940), (977, 1224), (1277, 1516), (1561, 1736)],
            "ataque3": [(185, 351), (442, 628), (708, 958), (959, 1258), (1259, 1554), (1560, 1763)],
            "ataque4": [(165, 381), (463, 712), (733, 959), (989, 1194), (1195, 1510), (1534, 1733)],
        },
    },
    "templario": {
        "arquivos": {
            "andar": "walk.png",
            "correr": "run.png",
            "pular": "jump.png",
            "machucado": "hurt.png",
            "morrer": "dead.png",
            "defender": "protect.png",
            "ataque1": "attack01.png",
            "ataque2": "attack02.png",
            "ataque3": "attack03.png",
        },
        "recortes": {
            "andar": [(25, 169), (256, 412), (504, 628), (722, 872),
                (968, 1124), (1208, 1363), (1450, 1586), (1674, 1830)],
            "correr": [(29, 196), (267, 429), (501, 654), (721, 887),
                (979, 1150), (1225, 1388), (1459, 1626), (1705, 1868)],
            "pular": [(334, 467), (555, 697), (798, 928), (1010, 1140), (1232, 1364), (1470, 1598)],
            "machucado": [(617, 798), (866, 1054), (1117, 1312)],
            "morrer": [(486, 656), (730, 906), (969, 1189), (1222, 1459)],
            "defender": [(445, 628), (692, 867), (958, 1139), (1241, 1413)],
            "ataque1": [(161, 342), (409, 601), (634, 860), (941, 1161), (1194, 1452), (1453, 1720)],
            "ataque2": [(237, 412), (486, 663), (740, 913), (1003, 1155), (1222, 1480), (1490, 1677)],
            "ataque3": [(206, 375), (449, 647), (710, 993), (1002, 1191), (1279, 1457), (1506, 1683)],
        },
        "substitutos": {"ataque4": ("ataque3", 1)},
    },
    # Inimigo da Fase 2 (Lorde Condestavel)
    "lord": {
        "arquivos": {
            "andar": "walk.png",
            "correr": "run.png",
            "pular": "jump.png",
            "machucado": "hurt.png",
            "morrer": "dead.png",
            "defender": "protect.png",
            "ataque1": "attack01.png",
            "ataque2": "attack02.png",
            "ataque3": "attack03.png",
        },
        "recortes": {
            "andar": [(19, 188), (256, 428), (496, 670), (733, 908),
                (972, 1147), (1202, 1387), (1440, 1621), (1679, 1856)],
            "correr": [(15, 210), (260, 456), (499, 697), (737, 937),
                (975, 1174), (1213, 1412), (1454, 1653), (1694, 1888)],
            "pular": [(245, 406), (460, 658), (691, 887), (951, 1146), (1185, 1382), (1459, 1642)],
            "machucado": [(662, 839), (883, 1050), (1103, 1273)],
            "morrer": [(188, 348), (392, 591), (625, 870), (880, 1171), (1189, 1449), (1471, 1765)],
            "defender": [(190, 385), (457, 657), (737, 933), (987, 1184), (1256, 1448), (1526, 1715)],
            "ataque1": [(170, 369), (447, 641), (705, 919), (977, 1266), (1273, 1518), (1535, 1750)],
            "ataque2": [(158, 357), (445, 639), (718, 926), (981, 1233), (1257, 1528), (1529, 1749)],
            "ataque3": [(162, 355), (414, 641), (705, 990), (991, 1266), (1560, 1760)],
        },
        "substitutos": {"ataque4": ("ataque3", 1)},
    },
    # Inimigo da Fase 3 (Rei Filipe IV) - a pasta nao tem protect.png
    "rei": {
        "arquivos": {
            "andar": "walk.png",
            "correr": "run.png",
            "pular": "jump.png",
            "machucado": "hurt.png",
            "morrer": "dead.png",
            "ataque1": "attack01.png",
            "ataque2": "attack02.png",
            "ataque3": "attack03.png",
        },
        "recortes": {
            "andar": [(152, 329), (353, 525), (557, 718), (757, 920),
                (959, 1126), (1164, 1326), (1364, 1525), (1574, 1730)],
            "correr": [(160, 339), (357, 540), (565, 734), (758, 934),
                (960, 1136), (1165, 1337), (1366, 1537), (1566, 1739)],
            "pular": [(366, 524), (562, 732), (756, 927), (963, 1129), (1160, 1321), (1369, 1533)],
            "machucado": [(605, 785), (841, 1029), (1090, 1306)],
            "morrer": [(500, 691), (740, 919), (944, 1182), (1219, 1420)],
            "ataque1": [(298, 493), (576, 789), (840, 1134), (1136, 1389), (1392, 1588)],
            "ataque2": [(171, 377), (442, 659), (722, 941), (982, 1242), (1245, 1506), (1528, 1738)],
            "ataque3": [(177, 369), (456, 651), (720, 932), (986, 1222), (1258, 1493), (1527, 1717)],
        },
        "substitutos": {
            "defender": ("machucado", 1),
            "ataque4": ("ataque3", 1),
        },
    },
}


class Quadro:
    __slots__ = ("imagem", "ancora_x", "escala")

    def __init__(self, imagem, ancora_x, escala=1.0):
        self.imagem = imagem
        self.ancora_x = ancora_x
        self.escala = escala


def _quadro_vazio():
    imagem = pygame.Surface((64, 64), pygame.SRCALPHA)
    imagem.fill((255, 0, 255, 120))
    return Quadro(imagem, 32, 1.0)


def _recortar_quadro(folha, x_ini, x_fim, escala):
    area = pygame.Rect(x_ini, 0, x_fim - x_ini + 1, folha.get_height()).clip(folha.get_rect())
    if area.width <= 0:
        return None
    recorte = folha.subsurface(area)
    caixa = recorte.get_bounding_rect(min_alpha=20)
    if caixa.width <= 0 or caixa.height <= 0:
        return None
    imagem = recorte.subsurface(caixa).copy()

    altura_faixa = max(1, int(imagem.get_height() * 0.12))
    faixa = imagem.subsurface((0, imagem.get_height() - altura_faixa,
                               imagem.get_width(), altura_faixa))
    mascara = pygame.mask.from_surface(faixa, 20)
    if mascara.count() > 0:
        ancora_x = mascara.centroid()[0]
    else:
        ancora_x = imagem.get_width() / 2
    return Quadro(imagem, ancora_x, escala)


def carregar_spritesheet(caminho, recortes=None, escala=1.0):
    try:
        folha = pygame.image.load(caminho).convert_alpha()
    except Exception as e:
        print(f"Erro ao carregar spritesheet {caminho}: {e}")
        return [_quadro_vazio()]

    if recortes is None:
        n_frames = max(1, folha.get_width() // LARGURA_FRAME)
        recortes = [(i * LARGURA_FRAME, (i + 1) * LARGURA_FRAME - 1) for i in range(n_frames)]

    quadros = []
    for x_ini, x_fim in recortes:
        quadro = _recortar_quadro(folha, x_ini, x_fim, escala)
        if quadro is not None:
            quadros.append(quadro)
    return quadros or [_quadro_vazio()]


class BibliotecaSprites:
    """Guarda (uma vez só) as animações de cada personagem, por nome de pasta."""
    _cache = {}
    _alturas = {}

    @classmethod
    def obter(cls, pasta="cavaleiro"):
        if pasta not in CONFIG_SPRITES:
            print(f"Pasta de sprites desconhecida: '{pasta}'. Usando 'cavaleiro'.")
            pasta = "cavaleiro"
        if pasta not in cls._cache:
            cls._cache[pasta] = cls._carregar(pasta)
        return cls._cache[pasta]

    @classmethod
    def altura_referencia(cls, pasta="cavaleiro"):
        """Altura (em pixels da imagem original) do personagem em pé."""
        if pasta not in CONFIG_SPRITES:
            pasta = "cavaleiro"
        cls.obter(pasta)
        return cls._alturas[pasta]

    @classmethod
    def _carregar(cls, pasta):
        config = CONFIG_SPRITES[pasta]
        diretorio = os.path.join(DIR_IMG, pasta)
        recortes = config.get("recortes", {})
        escalas = config.get("escalas", {})

        sprites = {}
        for nome, arquivo in config["arquivos"].items():
            sprites[nome] = carregar_spritesheet(os.path.join(diretorio, arquivo),
                                                 recortes.get(nome), escalas.get(nome, 1.0))

        for nome, (origem, repeticoes) in config.get("substitutos", {}).items():
            if nome not in sprites:
                sprites[nome] = list(sprites[origem]) * repeticoes

        sprites["parado"] = sprites["andar"][:1]

        cls._alturas[pasta] = max(q.imagem.get_height() * q.escala for q in sprites["andar"])
        return sprites


VELOCIDADE_ANIM = 0.09


QUADRO_DE_IMPACTO = 0.55


class Personagem:
    PASTA_SPRITES = "cavaleiro"

    def __init__(self, nome, vida, forca, poder, x, y, largura=190, altura=190, velocidade=220):
        self.nome = nome
        self.vida_maxima = vida
        self.vida = vida
        self.forca = forca
        self.poder = poder
        self.x = float(x)
        self.y = float(y)
        self.largura = largura
        self.altura = altura
        self.velocidade = velocidade


        self.direcao = "direita"


        self.estado = "parado"
        self.frame_index = 0.0
        self.sprites = BibliotecaSprites.obter(self.PASTA_SPRITES)
        self._altura_ref = BibliotecaSprites.altura_referencia(self.PASTA_SPRITES)
        self._cache_imagens = {}


        self.esta_vivo_flag = True
        self.atacando = False
        self.tipo_ataque_atual = "ataque1"
        self.cooldown_ataque = 0.0
        self.tempo_recarga_ataque = 0.6
        self.golpe_ja_aplicado = False
        self.tempo_invencivel = 0.0
        self.recuo_x = 0.0
        self.recuo_y = 0.0


        self.pontos = 0


        self.chao_y = float(y)
        self.pulando = False
        self.velocidade_vertical = 0.0
        self.agachado = False


    @property
    def rect(self):
        if self.estado == "agachado":
            altura_agachado = int(self.altura * FATOR_ALTURA_AGACHADO)
            y_agachado = self.y + (self.altura - altura_agachado)
            return pygame.Rect(int(self.x), int(y_agachado), self.largura, altura_agachado)
        return pygame.Rect(int(self.x), int(self.y), self.largura, self.altura)

    @property
    def rect_ataque(self):
        alcance = 55
        if self.direcao == "direita":
            return pygame.Rect(int(self.x + self.largura * 0.5), int(self.y + 10),
                                alcance, self.altura - 20)
        else:
            return pygame.Rect(int(self.x - alcance + self.largura * 0.5), int(self.y + 10),
                                alcance, self.altura - 20)


    def mover_horizontal(self, dx, dt, limites=None):
        if self.estado in ("atacando", "morrendo", "machucado", "agachado") or not self.esta_vivo_flag:
            return
        if dx == 0:
            return

        dx = max(-1.0, min(1.0, dx))
        self.x += dx * self.velocidade * dt

        if dx > 0.05:
            self.direcao = "direita"
        elif dx < -0.05:
            self.direcao = "esquerda"

        if self.estado != "pulando":
            self.estado = "andando"

        if limites:
            self.x = max(limites.left, min(self.x, limites.right - self.largura))

    def mover(self, direcao, dt=1 / 60, limites=None):
        if direcao == 'esquerda':
            self.mover_horizontal(-1, dt, limites)
        elif direcao == 'direita':
            self.mover_horizontal(1, dt, limites)

    def pular(self):
        if (self.estado in ("atacando", "morrendo", "machucado", "pulando", "agachado")
                or self.pulando or not self.esta_vivo_flag):
            return False
        self.estado = "pulando"
        self.pulando = True
        self.velocidade_vertical = -IMPULSO_PULO
        self.frame_index = 0.0
        return True

    def agachar(self, ativo):
        if not self.esta_vivo_flag or self.estado in ("atacando", "morrendo", "pulando"):
            if not ativo:
                self.agachado = False
            return
        self.agachado = ativo
        if ativo:
            self.estado = "agachado"
        elif self.estado == "agachado":
            self.estado = "parado"


    def pode_atacar(self):
        return (self.esta_vivo_flag and self.estado not in ("atacando", "morrendo", "machucado", "pulando")
                and not self.pulando and self.cooldown_ataque <= 0)

    def iniciar_ataque(self, tipo_ataque="ataque1"):
        if not self.pode_atacar():
            return False
        self.estado = "atacando"
        self.tipo_ataque_atual = tipo_ataque if tipo_ataque in self.sprites else "ataque1"
        self.frame_index = 0.0
        self.atacando = True
        self.golpe_ja_aplicado = False
        return True

    def sofrer_dano(self, dano, origem_x=None):
        if not self.esta_vivo_flag or self.tempo_invencivel > 0:
            return False

        self.vida -= dano
        self.tempo_invencivel = 0.5
        self.estado = "machucado"
        self.frame_index = 0.0


        if origem_x is not None:
            direcao_recuo = 1 if self.x < origem_x else -1
        else:
            direcao_recuo = -1 if self.direcao == "direita" else 1
        self.recuo_x = direcao_recuo * 180

        if self.vida <= 0:
            self.vida = 0
            self.esta_vivo_flag = False
            self.estado = "morrendo"
            self.frame_index = 0.0

        return True

    def esta_vivo(self):
        return self.esta_vivo_flag


    def _lista_frames_atual(self):
        if self.estado == "andando":
            return self.sprites["andar"]
        if self.estado == "correndo":
            return self.sprites["correr"]
        if self.estado == "atacando":
            return self.sprites[self.tipo_ataque_atual]
        if self.estado == "machucado":
            return self.sprites["machucado"]
        if self.estado == "morrendo":
            return self.sprites["morrer"]
        if self.estado == "defendendo":
            return self.sprites["defender"]
        if self.estado == "pulando":
            return self.sprites["pular"]
        if self.estado == "agachado":

            return self.sprites["defender"]
        return self.sprites["parado"]

    def atualizar(self, dt):

        if abs(self.recuo_x) > 1:
            self.x += self.recuo_x * dt
            self.recuo_x *= max(0, 1 - dt * 6)
        else:
            self.recuo_x = 0

        if self.cooldown_ataque > 0:
            self.cooldown_ataque = max(0, self.cooldown_ataque - dt)
        if self.tempo_invencivel > 0:
            self.tempo_invencivel = max(0, self.tempo_invencivel - dt)
        if self.pulando or self.y < self.chao_y - 0.01:
            self.pulando = True
            self.velocidade_vertical += GRAVIDADE * dt
            self.y += self.velocidade_vertical * dt
            if self.y >= self.chao_y:
                self.y = self.chao_y
                self.velocidade_vertical = 0.0
                self.pulando = False
                if self.estado == "pulando":
                    self.estado = "parado"

        frames = self._lista_frames_atual()
        self.frame_index += dt / VELOCIDADE_ANIM

        if self.estado == "atacando":
            if self.frame_index >= len(frames):
                self.atacando = False
                self.estado = "parado"
                self.frame_index = 0
                self.cooldown_ataque = self.tempo_recarga_ataque
        elif self.estado == "machucado":
            if self.frame_index >= len(frames):
                self.estado = "parado"
                self.frame_index = 0
        elif self.estado == "morrendo":
            if self.frame_index >= len(frames):
                self.frame_index = len(frames) - 1
        elif self.estado == "pulando":
            if self.frame_index >= len(frames):
                self.frame_index = len(frames) - 1
        elif self.estado == "agachado":
            if self.frame_index >= len(frames):
                self.frame_index = len(frames) - 1
        else:
            if self.frame_index >= len(frames):
                self.frame_index = 0

    def fracao_animacao_ataque(self):
        frames = self.sprites.get(self.tipo_ataque_atual, self.sprites["ataque1"])
        if not frames:
            return 0
        return min(1.0, self.frame_index / len(frames))


    def _imagem_do_quadro(self, quadro, fator, espelhar):
        """Imagem do quadro já no tamanho final (com cache)."""
        chave = (id(quadro), round(fator, 3), espelhar)
        imagem = self._cache_imagens.get(chave)
        if imagem is None:
            tamanho = (max(1, round(quadro.imagem.get_width() * fator)),
                       max(1, round(quadro.imagem.get_height() * fator)))
            if fator < 1:
                imagem = pygame.transform.smoothscale(quadro.imagem, tamanho)
            else:
                imagem = pygame.transform.scale(quadro.imagem, tamanho)
            if espelhar:
                imagem = pygame.transform.flip(imagem, True, False)
            self._cache_imagens[chave] = imagem
        return imagem

    def desenhar(self, surface, mostrar_barra_vida=True):
        frames = self._lista_frames_atual()
        quadro = frames[int(self.frame_index) % len(frames)]
        fator = (self.altura / self._altura_ref) * quadro.escala
        espelhar = self.direcao == "esquerda"
        imagem = self._imagem_do_quadro(quadro, fator, espelhar)

        ancora_x = quadro.ancora_x * imagem.get_width() / quadro.imagem.get_width()
        if espelhar:
            ancora_x = imagem.get_width() - ancora_x
        pos_x = int(self.x + self.largura / 2 - ancora_x)
        pos_y = int(self.y + self.altura - imagem.get_height())

        if self.tempo_invencivel > 0 and int(self.tempo_invencivel * 20) % 2 == 0:
            imagem = imagem.copy()
            imagem.set_alpha(120)

        surface.blit(imagem, (pos_x, pos_y))

        if mostrar_barra_vida and self.vida_maxima > 0:
            self._desenhar_barra_vida(surface)

    def _desenhar_barra_vida(self, surface):
        largura_barra = self.largura
        altura_barra = 6
        bx = int(self.x)
        by = int(self.y) - 12
        proporcao = max(0, self.vida / self.vida_maxima)
        pygame.draw.rect(surface, (40, 0, 0), (bx, by, largura_barra, altura_barra))
        cor = (60, 200, 60) if proporcao > 0.5 else (220, 180, 40) if proporcao > 0.25 else (200, 40, 40)
        pygame.draw.rect(surface, cor, (bx, by, int(largura_barra * proporcao), altura_barra))
        pygame.draw.rect(surface, (10, 10, 10), (bx, by, largura_barra, altura_barra), 1)


class Jogador(Personagem):
    PASTA_SPRITES = "jacques"

    def __init__(self, nome, vida, forca, poder, x, y, **kwargs):
        super().__init__(nome, vida, forca, poder, x, y, **kwargs)
        self.tempo_recarga_ataque = 0.45

    def atacar(self):
        return self.iniciar_ataque("ataque1")


class Aliado(Personagem):
    PASTA_SPRITES = "jacques"

    PADROES_POR_FASE = {
        1: {"tipo_ataque": "ataque1", "alcance": 260, "cooldown": 0.75},
        2: {"tipo_ataque": "ataque3", "alcance": 300, "cooldown": 0.55},
        3: {"tipo_ataque": "ataque4", "alcance": 340, "cooldown": 0.40},
    }

    def __init__(self, nome, vida, forca, poder, x, y, **kwargs):
        super().__init__(nome, vida, forca, poder, x, y, **kwargs)
        self.fase_atual = 1
        self.alcance_deteccao = self.PADROES_POR_FASE[1]["alcance"]
        self.tempo_recarga_ataque = self.PADROES_POR_FASE[1]["cooldown"]
        self._ponto_ancora = (self.x, self.y)

    def definir_padrao_ataque(self, fase):
        padrao = self.PADROES_POR_FASE.get(fase, self.PADROES_POR_FASE[1])
        self.fase_atual = fase
        self.alcance_deteccao = padrao["alcance"]
        self.tempo_recarga_ataque = padrao["cooldown"]

    def atualizar_ia(self, dt, inimigos, limites=None):
        if not self.esta_vivo_flag:
            return None

        vivos = [i for i in inimigos if i.esta_vivo()]
        alvo = None
        menor_dist = self.alcance_deteccao
        for inimigo in vivos:
            dist = math.hypot(inimigo.rect.centerx - self.rect.centerx,
                               inimigo.rect.centery - self.rect.centery)
            if dist < menor_dist:
                menor_dist = dist
                alvo = inimigo

        if alvo is not None:
            dx = alvo.rect.centerx - self.rect.centerx
            dy = alvo.rect.centery - self.rect.centery
            dist = math.hypot(dx, dy)

            alcance_ataque = 70
            if dist > alcance_ataque:
                self.mover_horizontal(1 if dx > 0 else -1, dt, limites)
            else:

                self.direcao = "direita" if dx >= 0 else "esquerda"
                if self.pode_atacar():
                    self.iniciar_ataque(self.tipo_ataque_do_padrao())
        else:

            ax, ay = self._ponto_ancora
            dx = ax - self.x
            if abs(dx) > 8:
                self.mover_horizontal(1 if dx > 0 else -1, dt, limites)
            else:
                if self.estado == "andando":
                    self.estado = "parado"

        return alvo

    def tipo_ataque_do_padrao(self):
        return self.PADROES_POR_FASE.get(self.fase_atual, self.PADROES_POR_FASE[1])["tipo_ataque"]

    def definir_ancora(self, x, y):
        self._ponto_ancora = (x, y)


class Inimigo(Personagem):
    PASTA_SPRITES = "cavaleiro"

    def __init__(self, nome, vida, forca, poder, x, y, pontos=10,
                 pontos_virtude_necessarios=100, tipos_ataque=None, **kwargs):
        super().__init__(nome, vida, forca, poder, x, y, **kwargs)
        self.pontos = pontos
        self.alcance_perseguicao = 420
        self.alcance_ataque = 65
        self.tempo_recarga_ataque = 1.0


        self.pontos_virtude_necessarios = pontos_virtude_necessarios
        self.progresso_virtude = 0.0
        self.tipos_ataque = tipos_ataque or ["ataque1"]

    def atualizar_ia(self, dt, alvos, limites=None):
        if not self.esta_vivo_flag:
            return None

        vivos = [a for a in alvos if a.esta_vivo()]
        if not vivos:
            if self.estado == "andando":
                self.estado = "parado"
            return None

        alvo = min(vivos, key=lambda a: math.hypot(a.rect.centerx - self.rect.centerx,
                                                     a.rect.centery - self.rect.centery))
        dx = alvo.rect.centerx - self.rect.centerx
        dy = alvo.rect.centery - self.rect.centery
        dist = math.hypot(dx, dy)

        if dist <= self.alcance_ataque:
            self.direcao = "direita" if dx >= 0 else "esquerda"
            if self.pode_atacar():
                self.iniciar_ataque(random.choice(self.tipos_ataque))
        elif dist <= self.alcance_perseguicao:
            self.mover_horizontal(1 if dx > 0 else -1, dt, limites)
        else:
            if self.estado == "andando":
                self.estado = "parado"

        return alvo

    def golpe_virtuoso(self, dano, honrado, origem_x=None):
        if not self.esta_vivo_flag or self.tempo_invencivel > 0:
            return False

        self.tempo_invencivel = 0.5
        self.estado = "machucado"
        self.frame_index = 0.0

        if origem_x is not None:
            direcao_recuo = 1 if self.x < origem_x else -1
        else:
            direcao_recuo = -1 if self.direcao == "direita" else 1
        self.recuo_x = direcao_recuo * 180

        if honrado:
            self.progresso_virtude = min(self.pontos_virtude_necessarios,
                                          self.progresso_virtude + dano)


        proporcao_restante = 1 - (self.progresso_virtude / self.pontos_virtude_necessarios)
        self.vida = max(1, round(self.vida_maxima * proporcao_restante))

        if self.progresso_virtude >= self.pontos_virtude_necessarios:
            self.vida = 0
            self.esta_vivo_flag = False
            self.estado = "morrendo"
            self.frame_index = 0.0

        return True


class Jacques(Jogador):
    def __init__(self, nome="Jacques", vida=300, forca=18, poder=14, x=0, y=0):
        super().__init__(nome, vida, forca, poder, x, y)


class Peralde(Jogador):
    """Personagem jogável da Fase 1 (templário preto e branco)."""
    PASTA_SPRITES = "templarioPretoBranco"

    def __init__(self, nome="Peralde", vida=300, forca=18, poder=14, x=0, y=0):
        super().__init__(nome, vida, forca, poder, x, y)


class Geofrey(Jogador):
    """Personagem jogável da Fase 2 (o outro templário)."""
    PASTA_SPRITES = "templario"

    def __init__(self, nome="Geofrey", vida=300, forca=18, poder=14, x=0, y=0):
        super().__init__(nome, vida, forca, poder, x, y)


class Felipe(Personagem):
    def __init__(self, nome="Felipe", vida=80, forca=9, poder=6, x=0, y=0):
        super().__init__(nome, vida, forca, poder, x, y)


class Soldado(Inimigo):
    def __init__(self, nome="Soldado Real", vida=45, forca=8, poder=4, x=0, y=0):
        super().__init__(nome, vida, forca, poder, x, y, pontos=10,
                          pontos_virtude_necessarios=70,
                          tipos_ataque=["ataque1", "ataque2"])
        self.velocidade = 170
        self.tempo_recarga_ataque = 0.9


class Lorde(Inimigo):
    PASTA_SPRITES = "lord"

    def __init__(self, nome="Lorde Condestável", vida=160, forca=16, poder=10, x=0, y=0):
        super().__init__(nome, vida, forca, poder, x, y, pontos=100, largura=205, altura=205,
                          pontos_virtude_necessarios=120,
                          tipos_ataque=["ataque1", "ataque2", "ataque3"])
        self.velocidade = 150
        self.tempo_recarga_ataque = 0.85


class ReiFilipeIV(Inimigo):
    PASTA_SPRITES = "rei"

    def __init__(self, nome="Rei Filipe IV", vida=260, forca=22, poder=16, x=0, y=0):
        super().__init__(nome, vida, forca, poder, x, y, pontos=200, largura=225, altura=225,
                          pontos_virtude_necessarios=200,
                          tipos_ataque=["ataque1", "ataque2", "ataque3", "ataque4"])
        self.velocidade = 195
        self.alcance_perseguicao = 520
        self.alcance_ataque = 75
        self.tempo_recarga_ataque = 0.35