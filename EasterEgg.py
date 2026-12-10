"""
Easter egg da Fase 2: Konami Code -> a porta secreta se abre e a luta
contra o Lorde passa a acontecer na sala especial.

Teclado:  W W S S A D A D B A   (as setas também valem no lugar de WASD)
Controle: direcional digital (D-pad) e botões B e A
Celular:  PULAR PULAR AGACHAR AGACHAR ← → ← → PULAR ATACAR
"""
import os
import pygame

DIR_IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "IMG", "easteregg")

KONAMI = ("cima", "cima", "baixo", "baixo", "esquerda", "direita",
          "esquerda", "direita", "b", "a")

# Cada tecla vale por um conjunto de símbolos (A é "esquerda" no WASD e também o A final).
TECLAS = {pygame.K_w: {"cima"}, pygame.K_s: {"baixo"}, pygame.K_a: {"esquerda", "a"},
          pygame.K_d: {"direita"}, pygame.K_b: {"b"},
          pygame.K_UP: {"cima"}, pygame.K_DOWN: {"baixo"},
          pygame.K_LEFT: {"esquerda"}, pygame.K_RIGHT: {"direita"}}
DPAD = {(0, 1): "cima", (0, -1): "baixo", (-1, 0): "esquerda", (1, 0): "direita"}
BOTOES = {0: "a", 1: "b"}

# Recortes (x, y, largura, altura) das 5 etapas da porta em entradaEasteregg.jpeg
QUADROS_PORTA = ((5, 12, 500, 476), (523, 12, 500, 476), (1052, 12, 484, 476),
                 (65, 509, 600, 505), (770, 509, 760, 505))

TEMPO_PARA_DIGITAR = 15.0   # segundos desde o início da Fase 2


class CodigoKonami:
    def __init__(self):
        self.reiniciar()

    def reiniciar(self):
        self.tempo = 0.0
        self.historico = []
        self.encerrado = False          # já usado ou janela perdida
        self._movimento_anterior = {}

    def atualizar(self, dt, eventos, acoes_celular, movimento_celular, luta_comecou):
        """Devolve True no quadro em que o código é completado."""
        if self.encerrado:
            return False
        self.tempo += dt
        if luta_comecou or self.tempo > TEMPO_PARA_DIGITAR:
            self.encerrado = True
            return False

        # Cada entrada é o conjunto de símbolos que ela pode representar.
        entradas = []
        for e in eventos:
            if e.type == pygame.KEYDOWN and e.key in TECLAS:
                entradas.append(TECLAS[e.key])
            elif e.type == pygame.JOYHATMOTION and e.value in DPAD:
                entradas.append({DPAD[e.value]})
            elif e.type == pygame.JOYBUTTONDOWN and e.button in BOTOES:
                entradas.append({BOTOES[e.button]})

        # Celular: os direcionais são "segurados", então só conta o instante do toque.
        for chave, simbolo in (("agachar", "baixo"), ("esquerda", "esquerda"), ("direita", "direita")):
            if movimento_celular.get(chave) and not self._movimento_anterior.get(chave):
                entradas.append({simbolo})
        self._movimento_anterior = dict(movimento_celular)
        for acao in acoes_celular:
            if acao == "pular":
                entradas.append({"cima", "b"})
            elif acao == "atacar":
                entradas.append({"a"})

        for entrada in entradas:
            self.historico = (self.historico + [entrada])[-len(KONAMI):]
            if len(self.historico) == len(KONAMI) and all(s in h for s, h in zip(KONAMI, self.historico)):
                self.encerrado = True
                return True
        return False


class PortaSecreta:
    """Animação: a porta se abre, a câmera entra e a sala especial aparece."""

    POR_QUADRO = 0.9   # segundos em cada etapa da porta
    ENTRAR = 1.2       # zoom pela porta, escurecendo
    CLAREAR = 1.0      # sala especial surgindo

    def __init__(self, tamanho, cena_anterior, ao_entrar, desenhar_cena_nova):
        self.largura, self.altura = tamanho
        self.ao_entrar = ao_entrar
        self.desenhar_cena_nova = desenhar_cena_nova
        self.tempo = 0.0
        self.entrou = False
        self.ativa = True
        self._veu = pygame.Surface(tamanho)

        folha = pygame.image.load(os.path.join(DIR_IMG, "entradaEasteregg.jpeg")).convert()
        self.quadros = [cena_anterior]
        for recorte in QUADROS_PORTA:
            parte = folha.subsurface(recorte)
            largura = round(parte.get_width() * self.altura / parte.get_height())
            quadro = pygame.Surface(tamanho)
            quadro.blit(pygame.transform.smoothscale(parte, (largura, self.altura)),
                        ((self.largura - largura) // 2, 0))
            self.quadros.append(quadro)

    @staticmethod
    def carregar_sala(tamanho):
        sala = pygame.image.load(os.path.join(DIR_IMG, "fundoEspecial.jpeg")).convert()
        return pygame.transform.smoothscale(sala, tamanho)

    @property
    def _fim_porta(self):
        return self.POR_QUADRO * (len(self.quadros) - 1)

    def atualizar(self, dt):
        self.tempo += min(dt, 0.05)
        if not self.entrou and self.tempo >= self._fim_porta + self.ENTRAR:
            self.entrou = True
            self.ao_entrar()
        if self.tempo >= self._fim_porta + self.ENTRAR + self.CLAREAR:
            self.ativa = False

    def _veu_preto(self, surface, opacidade):
        self._veu.set_alpha(int(255 * max(0.0, min(1.0, opacidade))))
        surface.blit(self._veu, (0, 0))

    def desenhar(self, surface):
        if self.entrou:
            self.desenhar_cena_nova(surface)
            self._veu_preto(surface, 1 - (self.tempo - self._fim_porta - self.ENTRAR) / self.CLAREAR)
        elif self.tempo < self._fim_porta:
            indice = int(self.tempo / self.POR_QUADRO)
            mistura = (self.tempo / self.POR_QUADRO) - indice
            surface.blit(self.quadros[indice], (0, 0))
            proximo = self.quadros[indice + 1]
            proximo.set_alpha(int(255 * mistura))
            surface.blit(proximo, (0, 0))
            proximo.set_alpha(None)
        else:
            t = min(1.0, (self.tempo - self._fim_porta) / self.ENTRAR)
            zoom = 1 + 0.6 * t * t
            ampliado = pygame.transform.smoothscale(
                self.quadros[-1], (int(self.largura * zoom), int(self.altura * zoom)))
            surface.blit(ampliado, ampliado.get_rect(center=(self.largura // 2, self.altura // 2)))
            self._veu_preto(surface, t)
