from assistente import *
import unittest
import torch
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ELEVAR_CARRO = os.path.join(BASE_DIR, "audios", "elevarocarro.wav")
ABAIXAR_CARRO = os.path.join(BASE_DIR, "audios", "abaixarocarro.wav")
LIGAR_COMPRESSOR = os.path.join(BASE_DIR, "audios", "ligarcompressor.wav")
DESLIGAR_COMPRESSOR = os.path.join(BASE_DIR, "audios", "desligarcompressor.wav")
GERAR_RELATORIO = os.path.join(BASE_DIR, "audios", "gerarrelatoriodemanutencao.wav")
LISTAR_MECANICOS = os.path.join(BASE_DIR, "audios", "listarmecanicos.wav")
CONSULTAR_AGENDA = os.path.join(BASE_DIR, "audios", "agendamanutencao.wav")

class TestesCarro(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.dispositivo = "cuda:0" if torch.cuda.is_available() else "cpu"

        cls.iniciado, cls.processador, cls.modelo, _, cls.palavras_de_parada, cls.acoes = iniciar(cls.dispositivo)

    def testar_01_modelo_iniciado(self):
        self.assertTrue(self.iniciado)

    def testar_02_elevar_carro(self):
        fala = carregar_fala(ELEVAR_CARRO)
        self.assertIsNotNone(fala)

        transcricao = transcrever_fala(self.dispositivo, fala, self.modelo, self.processador)
        self.assertIsNotNone(transcricao)

        comando = processar_transcricao(transcricao, self.palavras_de_parada)
        self.assertIsNotNone(comando)

        valido, acao, dispositivo_alvo = validar_comando(comando, self.acoes)
        self.assertTrue(valido)
        self.assertIsNotNone(acao)
        self.assertIsNotNone(dispositivo_alvo)

    def testar_03_abaixar_carro(self):
        fala = carregar_fala(ABAIXAR_CARRO)
        self.assertIsNotNone(fala)

        transcricao = transcrever_fala(self.dispositivo, fala, self.modelo, self.processador)
        self.assertIsNotNone(transcricao)

        comando = processar_transcricao(transcricao, self.palavras_de_parada)
        self.assertIsNotNone(comando)

        valido, acao, dispositivo_alvo = validar_comando(comando, self.acoes)
        self.assertTrue(valido)
        self.assertIsNotNone(acao)
        self.assertIsNotNone(dispositivo_alvo)

class TestesCompressor(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.dispositivo = "cuda:0" if torch.cuda.is_available() else "cpu"

        cls.iniciado, cls.processador, cls.modelo, _, cls.palavras_de_parada, cls.acoes = iniciar(cls.dispositivo)

    def testar_01_modelo_iniciado(self):
        self.assertTrue(self.iniciado)

    def testar_02_ligar_compressor(self):
        fala = carregar_fala(LIGAR_COMPRESSOR)
        self.assertIsNotNone(fala)

        transcricao = transcrever_fala(self.dispositivo, fala, self.modelo, self.processador)
        self.assertIsNotNone(transcricao)

        comando = processar_transcricao(transcricao, self.palavras_de_parada)
        self.assertIsNotNone(comando)

        valido, acao, dispositivo_alvo = validar_comando(comando, self.acoes)
        self.assertTrue(valido)
        self.assertIsNotNone(acao)
        self.assertIsNotNone(dispositivo_alvo)

    def testar_03_desligar_compressor(self):
        fala = carregar_fala(DESLIGAR_COMPRESSOR)
        self.assertIsNotNone(fala)

        transcricao = transcrever_fala(self.dispositivo, fala, self.modelo, self.processador)
        self.assertIsNotNone(transcricao)

        comando = processar_transcricao(transcricao, self.palavras_de_parada)
        self.assertIsNotNone(comando)

        valido, acao, dispositivo_alvo = validar_comando(comando, self.acoes)
        self.assertTrue(valido)
        self.assertIsNotNone(acao)
        self.assertIsNotNone(dispositivo_alvo)

class TestesRelatorio(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.dispositivo = "cuda:0" if torch.cuda.is_available() else "cpu"

        cls.iniciado, cls.processador, cls.modelo, _, cls.palavras_de_parada, cls.acoes = iniciar(cls.dispositivo)

    def testar_01_modelo_iniciado(self):
        self.assertTrue(self.iniciado)

    def testar_02_gerar_relatorio(self):
        fala = carregar_fala(GERAR_RELATORIO)
        self.assertIsNotNone(fala)

        transcricao = transcrever_fala(self.dispositivo, fala, self.modelo, self.processador)
        self.assertIsNotNone(transcricao)

        comando = processar_transcricao(transcricao, self.palavras_de_parada)
        self.assertIsNotNone(comando)

        valido, acao, dispositivo_alvo = validar_comando(comando, self.acoes)
        self.assertTrue(valido)
        self.assertIsNotNone(acao)
        self.assertIsNotNone(dispositivo_alvo)

class TestesMecanicos(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.dispositivo = "cuda:0" if torch.cuda.is_available() else "cpu"

        cls.iniciado, cls.processador, cls.modelo, _, cls.palavras_de_parada, cls.acoes = iniciar(cls.dispositivo)

    def testar_01_modelo_iniciado(self):
        self.assertTrue(self.iniciado)

    def testar_02_listar_mecanicos(self):
        fala = carregar_fala(LISTAR_MECANICOS)
        self.assertIsNotNone(fala)

        transcricao = transcrever_fala(self.dispositivo, fala, self.modelo, self.processador)
        self.assertIsNotNone(transcricao)

        comando = processar_transcricao(transcricao, self.palavras_de_parada)
        self.assertIsNotNone(comando)

        valido, acao, dispositivo_alvo = validar_comando(comando, self.acoes)
        self.assertTrue(valido)
        self.assertIsNotNone(acao)
        self.assertIsNotNone(dispositivo_alvo)

class TestesAgenda(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.dispositivo = "cuda:0" if torch.cuda.is_available() else "cpu"

        cls.iniciado, cls.processador, cls.modelo, _, cls.palavras_de_parada, cls.acoes = iniciar(cls.dispositivo)

    def testar_01_modelo_iniciado(self):
        self.assertTrue(self.iniciado)

    def testar_02_consultar_agenda(self):
        fala = carregar_fala(CONSULTAR_AGENDA)
        self.assertIsNotNone(fala)

        transcricao = transcrever_fala(self.dispositivo, fala, self.modelo, self.processador)
        self.assertIsNotNone(transcricao)

        comando = processar_transcricao(transcricao, self.palavras_de_parada)
        self.assertIsNotNone(comando)

        valido, acao, dispositivo_alvo = validar_comando(comando, self.acoes)
        self.assertTrue(valido)
        self.assertIsNotNone(acao)
        self.assertIsNotNone(dispositivo_alvo)

unittest.main()